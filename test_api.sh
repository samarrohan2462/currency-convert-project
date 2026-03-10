#!/bin/bash

# -------------------------------
# Django FinTech Demo API Test
# -------------------------------

BASE_URL="http://127.0.0.1:8080/api"

# Replace with your actual email/password
EMAIL="samarrohan2462@gmail.com"
PASSWORD="Pakistan"

echo "1️⃣ Getting JWT tokens..."
TOKEN_RESPONSE=$(curl -s -X POST $BASE_URL/token/ \
-H "Content-Type: application/json" \
-d "{\"email\":\"$EMAIL\",\"password\":\"$PASSWORD\"}")

ACCESS_TOKEN=$(echo $TOKEN_RESPONSE | python3 -c "import sys, json; print(json.load(sys.stdin)['access'])")
REFRESH_TOKEN=$(echo $TOKEN_RESPONSE | python3 -c "import sys, json; print(json.load(sys.stdin)['refresh'])")

echo "Access Token: $ACCESS_TOKEN"
echo "Refresh Token: $REFRESH_TOKEN"
echo

# -------------------------------
# 2️⃣ Test Currency Convert Endpoint
# -------------------------------
FROM_CURRENCY="USD"
TO_CURRENCY="EUR"
AMOUNT=100

echo "2️⃣ Converting $AMOUNT $FROM_CURRENCY to $TO_CURRENCY..."
curl -s -X POST $BASE_URL/convert/ \
-H "Authorization: Bearer $ACCESS_TOKEN" \
-H "Content-Type: application/json" \
-d "{\"from_currency\":\"$FROM_CURRENCY\",\"to_currency\":\"$TO_CURRENCY\",\"amount\":$AMOUNT}" | python3 -m json.tool

echo
# -------------------------------
# 3️⃣ Test Exchange History Endpoint
# -------------------------------
echo "3️⃣ Getting Exchange History..."
curl -s -X GET $BASE_URL/history/ \
-H "Authorization: Bearer $ACCESS_TOKEN" | python3 -m json.tool

echo
# -------------------------------
# 4️⃣ Refresh Access Token
# -------------------------------
echo "4️⃣ Refreshing Access Token..."
NEW_ACCESS=$(curl -s -X POST $BASE_URL/token/refresh/ \
-H "Content-Type: application/json" \
-d "{\"refresh\":\"$REFRESH_TOKEN\"}" | python3 -c "import sys, json; print(json.load(sys.stdin)['access'])")

echo "New Access Token: $NEW_ACCESS"
echo
echo "✅ API Test Completed!"