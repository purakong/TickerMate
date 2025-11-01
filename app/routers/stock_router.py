from fastapi import APIRouter, Depends, HTTPException, Query, BackgroundTasks
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import date as Date, datetime

router = APIRouter()
# === yfinance 데이터 수집 ===

@router.post("/stocks/fetch/{symbol}", summary="yfinance로 주식 데이터 수집")
async def fetch_stock_data(
    symbol: str,
    period: str = Query("1mo", description="기간 (1d, 5d, 1mo, 3mo, 6mo, 1y, 2y, 5y, 10y, ytd, max)"),
    interval: str = Query("1d", description="간격 (1m, 2m, 5m, 15m, 30m, 60m, 90m, 1h, 1d, 5d, 1wk, 1mo, 3mo)"),
):
    """yfinance를 사용해 주식 데이터를 수집하고 DB에 저장합니다."""