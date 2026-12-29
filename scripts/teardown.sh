#!/usr/bin/env bash
set -euo pipefail

# Cấu hình tài nguyên AWS cần dọn dẹp
REGION="us-east-1"
FUNCTION_NAME="image-resizer-function"
ORIGIN_BUCKET="img-resize-origin-24110326"
CACHE_BUCKET="img-resize-cache-24110326"
DASHBOARD_NAME="image-resizer-dashboard"
ALARM_NAME="image-resizer-errors-alarm"
API_ID="4d30q0mpvg"

echo "CẢNH BÁO: Sắp xóa toàn bộ tài nguyên của project aws-serverless-image-resizer tại $REGION!"
read -r -p "Gõ YES để xác nhận xóa: " CONFIRM
if [[ "$CONFIRM" != "YES" ]]; then
  echo "Đã hủy thao tác dọn dẹp."
  exit 0
fi

echo ""
echo "=== [1/5] Xóa CloudWatch Alarm & Dashboard ==="
aws cloudwatch delete-alarms --region "$REGION" --alarm-names "$ALARM_NAME" || true
aws cloudwatch delete-dashboards --region "$REGION" --dashboard-names "$DASHBOARD_NAME" || true

echo "=== [2/5] Xóa API Gateway ($API_ID) ==="
aws apigatewayv2 delete-api --region "$REGION" --api-id "$API_ID" || true

echo "=== [3/5] Xóa hàm Lambda ($FUNCTION_NAME) ==="
aws lambda delete-function --region "$REGION" --function-name "$FUNCTION_NAME" || true

echo "=== [4/5] Làm rỗng và xóa S3 Cache Bucket ($CACHE_BUCKET) ==="
aws s3 rm "s3://$CACHE_BUCKET" --recursive || true
aws s3api delete-bucket --region "$REGION" --bucket "$CACHE_BUCKET" || true

echo "=== [5/5] Làm rỗng và xóa S3 Origin Bucket ($ORIGIN_BUCKET) ==="
aws s3 rm "s3://$ORIGIN_BUCKET" --recursive || true
aws s3api delete-bucket --region "$REGION" --bucket "$ORIGIN_BUCKET" || true

echo ""
echo "=== HOÀN TẤT QUY TRÌNH DỌN DẸP TÀI NGUYÊN ==="