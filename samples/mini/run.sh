#!/usr/bin/env bash
curl -fsS -H "Authorization: Bearer $API_TOKEN" "$BASE_URL/health"
