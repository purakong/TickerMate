from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import stock_router
from app.database import create_tables, test_connection

# FastAPI 앱 인스턴스 생성
app = FastAPI(
    title="TickerMate API",
    description="TickerMate 백엔드 API 서비스 - 주식 데이터 관리 (yfinance + MySQL)",
    version="2.0.0"
)

# CORS 미들웨어 설정
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 프로덕션에서는 구체적인 도메인 지정
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 라우터 등록
app.include_router(stock_router.router, prefix="/api/v1", tags=["stocks"])

@app.on_event("startup")
async def startup_event():
    pass

@app.get("/")
async def root():
    """루트 엔드포인트"""
    return {
        "message": "TickerMate API 서버에 오신 것을 환영합니다!",
        "description": "yfinance를 활용한 주식 데이터 관리 API",
        "version": "2.0.0",
        "docs": "/docs",
        "features": [
            "yfinance를 통한 실시간 주식 데이터 수집",
            "MySQL 데이터베이스 연동",
            "주식 정보 및 가격 데이터 CRUD",
            "시장별/섹터별 필터링",
            "가격 히스토리 조회"
        ]
    }

@app.get("/health")
async def health_check():
    """헬스 체크 엔드포인트"""
    db_status = "connected" if test_connection() else "disconnected"
    return {
        "status": "healthy",
        "message": "서버가 정상적으로 실행중입니다.",
        "database": db_status,
        "version": "2.0.0"
    }
