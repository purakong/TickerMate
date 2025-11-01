#!/bin/bash

# TickerMate 백엔드 서버 실행 스크립트

echo "🚀 TickerMate 백엔드 서버를 시작합니다..."

# 가상환경 활성화 및 uvicorn으로 서버 실행
/home/purakong/workspace/TickerMate/.venv/bin/uvicorn main:app --host 0.0.0.0 --port 8000 --reload

echo "✅ 서버가 http://localhost:8000 에서 실행 중입니다"
echo "📚 API 문서는 http://localhost:8000/docs 에서 확인할 수 있습니다"
