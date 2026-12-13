import io
import os
import json
import urllib.parse
import boto3
from botocore.exceptions import ClientError
from PIL import Image

s3 = boto3.client("s3")
ORIGIN_BUCKET = os.environ.get("ORIGIN_BUCKET","img-resize-origin-24110326")
CACHE_BUCKET = os.environ.get("CACHE_BUCKET","img-resize-cache-24110326")
CACHE_REGION = os.environ.get("AWS_REGION", "us-east-1")
ALLOWED_SIZES = {"100x100": (100, 100),"300x300": (300, 300),"600x400": (600, 400),"1024x768": (1024, 768),}


def build_response(status_code, body_dict,extra_headers=None):
    headers = {"Content-Type": "application/json; charset=utf-8","Access-Control-Allow-Origin": "*",}
    if extra_headers:
        headers.update(extra_headers)
    return {
        "statusCode":status_code,
        "headers":headers,
        "body": json.dumps(body_dict, ensure_ascii=False),
    }
def lambda_handler(event, context):
    path_params =event.get("pathParameters") or {}
    size_str =(path_params.get("size") or "").strip().lower()
    raw_key= path_params.get("key") or ""
    image_key = urllib.parse.unquote_plus(raw_key).lstrip("/")
    print(f"[REQUEST] size={size_str}, key={image_key}")
    # KỊCH BẢN 1: Kiểm tra Size Whitelist -> 400 Bad Request
    if size_str not in ALLOWED_SIZES:
        print(f"[400 BAD_REQUEST] Size '{size_str}' is not in whitelist {list(ALLOWED_SIZES.keys())}")
        return build_response(
            400,
            {
                "error": "Bad Request",
                "message": f"kích thước '{size_str}' không hợp lệ,chỉ hỗ trợ: {list(ALLOWED_SIZES.keys())}",
            },
        )

    if not image_key:
        return build_response(400, {"error": "Bad Request", "message": "thiếu tên file ảnh."})

    cache_key = f"{size_str}/{image_key}"
    cache_public_url = f"https://{CACHE_BUCKET}.s3.{CACHE_REGION}.amazonaws.com/{urllib.parse.quote(cache_key)}"

    # KỊCH BẢN 4: Kiểm tra Cache Hit trên S3 Cache Bucket (HeadObject)
    try:
        s3.head_object(Bucket=CACHE_BUCKET, Key=cache_key)
        print(f"[CACHE_HIT] Found '{cache_key}' in {CACHE_BUCKET}. Redirecting (302)...")
        return {
            "statusCode": 302,
            "headers": {
                "Location": cache_public_url,
                "X-Cache": "HIT",
                "Cache-Control": "public, max-age=86400",
            },
            "body": "",
        }
    except ClientError as e:
        error_code = e.response["Error"]["Code"]
        if error_code not in ("404", "NoSuchKey", "NotFound"):
            print(f"[ERROR] Unexpected S3 head_object error: {e}")
            return build_response(500,{"error":"Internal Server Error", "details": str(e)})

    # KỊCH BẢN 2 & 3: Cache Miss -> Đọc ảnh gốc từ S3 Origin Bucket
    print(f"[CACHE_MISS] '{cache_key}' not in cache. Fetching '{image_key}' from {ORIGIN_BUCKET}...")
    try:
        origin_obj =s3.get_object(Bucket=ORIGIN_BUCKET, Key=image_key)
        origin_bytes = origin_obj["Body"].read()
    except ClientError as e:
        error_code=e.response["Error"]["Code"]
        if error_code in ("NoSuchKey", "404"):
            print(f"[404 NOT_FOUND] Origin image '{image_key}' does not exist in {ORIGIN_BUCKET}.")
            return build_response(
                404,
                {
                    "error": "Not Found",
                    "message": f"Không tìm thấy ảnh gốc '{image_key}' trong kho lưu trữ.",
                },
            )
        print(f"[ERROR]S3 get_object failed: {e}")
        return build_response(500, {"error": "Internal Server Error", "details": str(e)})

    # Xử lý Resize bằng Pillow 
    target_w, target_h = ALLOWED_SIZES[size_str]
    with Image.open(io.BytesIO(origin_bytes)) as img:
        img_format = (img.format or "JPEG").upper()
        if img_format== "JPG":
            img_format ="JPEG"
        # Giữ tỷ lệ khung hình trong khung (target_w, target_h)
        img.thumbnail((target_w, target_h), Image.Resampling.LANCZOS)
        output_buffer = io.BytesIO()
        if img_format == "PNG":
            img.save(output_buffer, format="PNG", optimize=True)
            content_type = "image/png"
        else:
            if img.mode in ("RGBA", "P"):
                img = img.convert("RGB")
            img.save(output_buffer, format="JPEG", quality=85, optimize=True)
            content_type = "image/jpeg"
        resized_bytes = output_buffer.getvalue()
    # Lưu ảnh đã resize lên S3 Cache Bucket
    s3.put_object(
        Bucket=CACHE_BUCKET,
        Key=cache_key,
        Body=resized_bytes,
        ContentType=content_type,
        CacheControl="public, max-age=86400",
    )
    print(
        f"[CACHE_MISS_STORED] Resized '{image_key}' ({len(origin_bytes)} bytes -> {len(resized_bytes)} bytes) "
        f"saved to '{cache_key}'. Redirecting (302)..."
    )
    return {
        "statusCode": 302,
        "headers": {
            "Location": cache_public_url,
            "X-Cache": "MISS",
            "Cache-Control": "public, max-age=86400",
        },
        "body": "",
    }
