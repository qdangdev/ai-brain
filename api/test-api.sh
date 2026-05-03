#!/bin/bash

# Knowledge Graph API Test Script
# This script tests all API endpoints

BASE_URL="http://localhost:3001"

echo "=========================================="
echo "Knowledge Graph API - Endpoint Tests"
echo "=========================================="
echo ""

# Test 1: Health Check
echo "1. Testing Health Check..."
echo "   GET $BASE_URL/health"
curl -s "$BASE_URL/health"
echo -e "\n"

# Test 2: Get all nodes
echo "2. Testing Get All Nodes..."
echo "   GET $BASE_URL/nodes"
curl -s "$BASE_URL/nodes" | head -c 200
echo "... (truncated)"
echo -e "\n"

# Test 3: Get nodes by type (framework)
echo "3. Testing Get Frameworks..."
echo "   GET $BASE_URL/nodes?type=framework"
curl -s "$BASE_URL/nodes?type=framework" | head -c 200
echo "... (truncated)"
echo -e "\n"

# Test 4: Get nodes by type (concept)
echo "4. Testing Get Concepts..."
echo "   GET $BASE_URL/nodes?type=concept"
curl -s "$BASE_URL/nodes?type=concept" | head -c 200
echo "... (truncated)"
echo -e "\n"

# Test 5: Search by keyword
echo "5. Testing Keyword Search (thinking)..."
echo "   GET $BASE_URL/nodes?keyword=thinking"
curl -s "$BASE_URL/nodes?keyword=thinking" | head -c 200
echo "... (truncated)"
echo -e "\n"

# Test 6: Combined filters
echo "6. Testing Combined Filters..."
echo "   GET $BASE_URL/nodes?type=framework&keyword=decision"
curl -s "$BASE_URL/nodes?type=framework&keyword=decision" | head -c 200
echo "... (truncated)"
echo -e "\n"

# Test 7: Get full graph
echo "7. Testing Get Full Graph..."
echo "   GET $BASE_URL/graph"
curl -s "$BASE_URL/graph" | head -c 200
echo "... (truncated)"
echo -e "\n"

echo "=========================================="
echo "All tests completed!"
echo "=========================================="

# Made with Bob
