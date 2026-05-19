#!/bin/bash
# Script to test all API endpoints with curl commands
# Make sure the Flask server is running on http://localhost:5000

echo "=========================================="
echo "Testing Todo API Endpoints"
echo "=========================================="
echo ""

# Colors for output
GREEN='\033[0;32m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

BASE_URL="http://localhost:5000"

echo -e "${BLUE}1. Health Check${NC}"
echo "GET $BASE_URL/api/health"
curl -s -X GET "$BASE_URL/api/health" | python3 -m json.tool
echo ""
echo ""

echo -e "${BLUE}2. Get All Todos (Empty)${NC}"
echo "GET $BASE_URL/api/todos"
curl -s -X GET "$BASE_URL/api/todos" | python3 -m json.tool
echo ""
echo ""

echo -e "${BLUE}3. Create First Todo${NC}"
echo "POST $BASE_URL/api/todos"
TODO1=$(curl -s -X POST "$BASE_URL/api/todos" \
  -H "Content-Type: application/json" \
  -d '{"title":"Buy groceries","description":"Milk, eggs, bread"}')
echo "$TODO1" | python3 -m json.tool
TODO1_ID=$(echo "$TODO1" | python3 -c "import sys, json; print(json.load(sys.stdin)['data']['id'])")
echo ""
echo ""

echo -e "${BLUE}4. Create Second Todo${NC}"
echo "POST $BASE_URL/api/todos"
TODO2=$(curl -s -X POST "$BASE_URL/api/todos" \
  -H "Content-Type: application/json" \
  -d '{"title":"Finish project","description":"Complete the Flask backend"}')
echo "$TODO2" | python3 -m json.tool
TODO2_ID=$(echo "$TODO2" | python3 -c "import sys, json; print(json.load(sys.stdin)['data']['id'])")
echo ""
echo ""

echo -e "${BLUE}5. Get All Todos (With Data)${NC}"
echo "GET $BASE_URL/api/todos"
curl -s -X GET "$BASE_URL/api/todos" | python3 -m json.tool
echo ""
echo ""

echo -e "${BLUE}6. Get Single Todo${NC}"
echo "GET $BASE_URL/api/todos/$TODO1_ID"
curl -s -X GET "$BASE_URL/api/todos/$TODO1_ID" | python3 -m json.tool
echo ""
echo ""

echo -e "${BLUE}7. Update Todo (Mark as Completed)${NC}"
echo "PUT $BASE_URL/api/todos/$TODO1_ID"
curl -s -X PUT "$BASE_URL/api/todos/$TODO1_ID" \
  -H "Content-Type: application/json" \
  -d '{"completed":true}' | python3 -m json.tool
echo ""
echo ""

echo -e "${BLUE}8. Update Todo (Change Title and Description)${NC}"
echo "PUT $BASE_URL/api/todos/$TODO2_ID"
curl -s -X PUT "$BASE_URL/api/todos/$TODO2_ID" \
  -H "Content-Type: application/json" \
  -d '{"title":"Updated Project","description":"Backend is almost done!"}' | python3 -m json.tool
echo ""
echo ""

echo -e "${BLUE}9. Get All Todos (After Updates)${NC}"
echo "GET $BASE_URL/api/todos"
curl -s -X GET "$BASE_URL/api/todos" | python3 -m json.tool
echo ""
echo ""

echo -e "${BLUE}10. Delete Todo${NC}"
echo "DELETE $BASE_URL/api/todos/$TODO1_ID"
curl -s -X DELETE "$BASE_URL/api/todos/$TODO1_ID" | python3 -m json.tool
echo ""
echo ""

echo -e "${BLUE}11. Get All Todos (After Deletion)${NC}"
echo "GET $BASE_URL/api/todos"
curl -s -X GET "$BASE_URL/api/todos" | python3 -m json.tool
echo ""
echo ""

echo -e "${BLUE}12. Try to Get Deleted Todo (Should Fail)${NC}"
echo "GET $BASE_URL/api/todos/$TODO1_ID"
curl -s -X GET "$BASE_URL/api/todos/$TODO1_ID" | python3 -m json.tool
echo ""
echo ""

echo -e "${GREEN}=========================================="
echo "All endpoint tests completed!"
echo "==========================================${NC}"

# Made with Bob
