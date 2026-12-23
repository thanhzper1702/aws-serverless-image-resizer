#!/usr/bin/env bash
set -euo pipefail

# Cấu hình tài nguyên AWS
REGION="us-east-1"
FUNCTION_NAME="image-resizer-function"
ORIGIN_BUCKET="img-resize-origin-24110326"
CACHE_BUCKET="img-resize-cache-24110326"
API_BASE="https://4d30q0mpvg.execute-api.us-east-1.amazonaws.com/default/img"
SRC_DIR="src"
ZIP_FILE="lambda_package.zip"

echo "=== [1/4] Đóng gói mã nguồn Lambda ==="
rm -f "$ZIP_FILE"
(cd "$SRC_DIR" && zip -r "../$ZIP_FILE" lambda_function.py)

echo "=== [2/4] Cập nhật mã nguồn hàm Lambda: $FUNCTION_NAME ==="
aws lambda update-function-code \
  --region "$REGION" \
  --function-name "$FUNCTION_NAME" \
  --zip-file "fileb://$ZIP_FILE" \
  --query '{FunctionName:FunctionName, LastModified:LastModified, CodeSize:CodeSize}' \
  --output table

aws lambda wait function-updated --region "$REGION" --function-name "$FUNCTION_NAME"

echo "=== [3/4] Đảm bảo biến môi trường & cấu hình tối ưu ==="
aws lambda update-function-configuration \
  --region "$REGION" \
  --function-name "$FUNCTION_NAME" \
  --memory-size 512 \
  --timeout 15 \
  --environment "Variables={ORIGIN_BUCKET=$ORIGIN_BUCKET,CACHE_BUCKET=$CACHE_BUCKET}" \
  --query '{Memory:MemorySize, Timeout:Timeout, State:State}' \
  --output table

aws lambda wait function-updated --region "$REGION" --function-name "$FUNCTION_NAME"

echo "=== [4/4] Kiểm thử hồi quy nhanh (Smoke Tests) ==="
echo -n "  [Test 400 Whitelist] "
curl -s -o /dev/null -w "HTTP %{http_code}\n" "$API_BASE/999x999/anh1.jpg"

echo -n "  [Test 404 NotFound]  "
curl -s -o /dev/null -w "HTTP %{http_code}\n" "$API_BASE/300x300/khongtontai.jpg"

echo -n "  [Test 302 Cache HIT] "
curl -s -o /dev/null -w "HTTP %{http_code} | X-Cache: %header{x-cache}\n" "$API_BASE/300x300/anhlon.jpg"

rm -f "$ZIP_FILE"
echo "=== HOÀN TẤT TRIỂN KHAI & KIỂM THỬ ==="
