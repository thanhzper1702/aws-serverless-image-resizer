import urllib.request
import urllib.error
import subprocess
import time
import statistics
import math

BASE_URL = "https://4d30q0mpvg.execute-api.us-east-1.amazonaws.com/default/img"
CACHE_BUCKET = "img-resize-cache-24110326"
KEY = "anhlon.jpg"
SIZES = ["300x300", "600x400", "1024x768"]
HIT_RUNS = 5

def request_url(path):
    url = f"{BASE_URL}/{path}"
    req = urllib.request.Request(url, method="GET")
    opener = urllib.request.build_opener(NoRedirectHandler())
    t0 = time.perf_counter()
    try:
        resp = opener.open(req, timeout=20)
        elapsed = (time.perf_counter() - t0) * 1000
        return resp.status, resp.headers.get("x-cache", "N/A"), elapsed
    except urllib.error.HTTPError as e:
        elapsed = (time.perf_counter() - t0) * 1000
        return e.code, e.headers.get("x-cache", "N/A"), elapsed

class NoRedirectHandler(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None

def percentile(data, p):
    s = sorted(data)
    k = math.ceil((p / 100.0) * len(s)) - 1
    return s[max(0, min(k, len(s) - 1))]

print("=== [1/2] KIỂM THỬ LỖI & EDGE CASES ===")
error_cases = [
    ("Whitelist 999x999", "999x999/anhlon.jpg", 400),
    ("Sai định dạng size", "abcxdef/anhlon.jpg", 400),
    ("Ảnh không tồn tại", "300x300/khongtontai.jpg", 404),
]
for label, path, expected in error_cases:
    code, xcache, ms = request_url(path)
    status = "PASS" if code == expected else "FAIL"
    print(f"  [{status}] {label:20s} -> HTTP {code} (kỳ vọng {expected}) | {ms:.1f} ms")

print("\n=== [2/2] THỐNG KÊ ĐỘ TRỄ CACHE MISS vs. CACHE HIT ===")
all_miss = []
all_hit = []

for size in SIZES:
    subprocess.run(
        ["aws", "s3", "rm", f"s3://{CACHE_BUCKET}/{size}/{KEY}", "--quiet"],
        check=False,
    )
    code_m, xcache_m, ms_m = request_url(f"{size}/{KEY}")
    all_miss.append(ms_m)

    hits = []
    for _ in range(HIT_RUNS):
        code_h, xcache_h, ms_h = request_url(f"{size}/{KEY}")
        hits.append(ms_h)
        all_hit.append(ms_h)

    avg_h = statistics.mean(hits)
    ratio = ms_m / avg_h if avg_h > 0 else 0
    print(f"\n> Kích thước: {size} ({KEY})")
    print(f"  MISS: HTTP {code_m} | X-Cache: {xcache_m} | {ms_m:.1f} ms")
    print(f"  HIT ({HIT_RUNS} lần): avg={avg_h:.1f} ms | min={min(hits):.1f} ms | max={max(hits):.1f} ms | p95={percentile(hits, 95):.1f} ms")
    print(f"  Tốc độ HIT nhanh hơn MISS: ~{ratio:.1f}x")

print("\n=== TỔNG HỢP TOÀN BỘ ===")
avg_miss_all = statistics.mean(all_miss)
avg_hit_all = statistics.mean(all_hit)
print(f"  Cache MISS (n={len(all_miss)}): avg={avg_miss_all:.1f} ms | min={min(all_miss):.1f} ms | max={max(all_miss):.1f} ms")
print(f"  Cache HIT  (n={len(all_hit)}): avg={avg_hit_all:.1f} ms | min={min(all_hit):.1f} ms | max={max(all_hit):.1f} ms | p95={percentile(all_hit, 95):.1f} ms")
print(f"  Trung bình HIT nhanh hơn MISS: ~{avg_miss_all / avg_hit_all:.1f}x")
EOF
