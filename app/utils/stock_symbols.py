"""
미국 주식 심볼 관리 유틸리티
"""
import yfinance as yf
import pandas as pd
from typing import List, Dict, Optional
import requests
from io import StringIO

class USStockSymbols:
    """미국 주식 심볼 관리 클래스"""
    
    # S&P 500 주요 종목들 (예시로 일부 포함)
    SP500_SYMBOLS = [
        # 기술주
        "AAPL", "MSFT", "GOOGL", "GOOG", "AMZN", "TSLA", "META", "NVDA", "NFLX", "ADBE",
        "CRM", "ORCL", "AMD", "INTC", "CSCO", "AVGO", "QCOM", "TXN", "IBM", "INTU",
        
        # 금융주
        "JPM", "BAC", "WFC", "GS", "MS", "C", "USB", "PNC", "TFC", "COF",
        "AXP", "BLK", "SCHW", "CB", "MMC", "AON", "SPGI", "ICE", "CME", "MCO",
        
        # 의료/바이오
        "JNJ", "PFE", "UNH", "ABBV", "MRK", "TMO", "ABT", "DHR", "BMY", "AMGN",
        "GILD", "MDT", "CI", "CVS", "ANTM", "HUM", "CNC", "MOH", "ELV", "DVA",
        
        # 소비재
        "AMZN", "HD", "MCD", "DIS", "NKE", "SBUX", "TGT", "LOW", "TJX", "BBY",
        "COST", "WMT", "PG", "KO", "PEP", "WBA", "CVX", "XOM", "CL", "KMB",
        
        # 산업재
        "BA", "CAT", "DE", "GE", "HON", "LMT", "MMM", "RTX", "UPS", "FDX",
        "EMR", "ETN", "ITW", "PH", "ROK", "DOV", "IEX", "XYL", "WAB", "CMI",
        
        # 유틸리티/에너지
        "NEE", "DUK", "SO", "AEP", "EXC", "XEL", "WEC", "ES", "AWK", "CMS",
        "CVX", "XOM", "COP", "EOG", "SLB", "PSX", "VLO", "MPC", "HES", "DVN",
        
        # 통신/미디어
        "VZ", "T", "TMUS", "CHTR", "CMCSA", "DIS", "NFLX", "META", "GOOGL", "GOOG",
        
        # 부동산
        "AMT", "PLD", "CCI", "EQIX", "SPG", "O", "WELL", "DLR", "PSA", "EXR",
        
        # 소재/기초재료
        "LIN", "APD", "ECL", "SHW", "FCX", "NEM", "FMC", "CF", "IFF", "ALB"
    ]
    
    # NASDAQ 100 추가 종목들
    NASDAQ_100_ADDITIONAL = [
        "ABNB", "ADSK", "AEP", "ALGN", "AMAT", "ANSS", "ASML", "ATVI", "BIIB", "BKNG",
        "CDNS", "CERN", "CHTR", "CPRT", "CRWD", "CTAS", "CTSH", "DDOG", "DLTR", "DOCU",
        "DXCM", "EA", "EBAY", "EXC", "FAST", "FISV", "FTNT", "GILD", "IDXX", "ILMN",
        "INCY", "ISRG", "JD", "KDP", "KHC", "KLAC", "LRCX", "LULU", "MAR", "MCHP",
        "MDLZ", "MELI", "MNST", "MRNA", "MRVL", "MTCH", "MU", "NTES", "NXPI", "ODFL",
        "OKTA", "ORLY", "PAYX", "PCAR", "PDD", "PTON", "PYPL", "REGN", "ROST", "SGEN",
        "SIRI", "SNPS", "SPLK", "SWKS", "TEAM", "TSM", "TTWO", "VRSK", "VRSN", "WDAY",
        "WBA", "XEL", "XLNX", "ZM", "ZS"
    ]
    
    @classmethod
    def get_sp500_symbols(cls) -> List[str]:
        """S&P 500 심볼 목록 반환"""
        return list(set(cls.SP500_SYMBOLS))  # 중복 제거
    
    @classmethod
    def get_nasdaq100_symbols(cls) -> List[str]:
        """NASDAQ 100 심볼 목록 반환 (S&P 500과 중복 제거)"""
        sp500_set = set(cls.SP500_SYMBOLS)
        nasdaq_additional = [symbol for symbol in cls.NASDAQ_100_ADDITIONAL 
                           if symbol not in sp500_set]
        return nasdaq_additional
    
    @classmethod
    def get_all_major_symbols(cls) -> List[str]:
        """주요 미국 주식 심볼 전체 목록 반환"""
        all_symbols = list(set(cls.SP500_SYMBOLS + cls.NASDAQ_100_ADDITIONAL))
        return sorted(all_symbols)
    
    @classmethod
    def fetch_sp500_from_wikipedia(cls) -> Optional[List[str]]:
        """
        Wikipedia에서 S&P 500 구성 종목을 실시간으로 가져오기
        주의: 이 방법은 네트워크 연결과 Wikipedia 구조에 의존적
        """
        try:
            url = "https://en.wikipedia.org/wiki/List_of_S%26P_500_companies"
            tables = pd.read_html(url)
            
            # 첫 번째 테이블이 S&P 500 구성 종목 테이블
            sp500_table = tables[0]
            symbols = sp500_table['Symbol'].tolist()
            
            # 심볼 정리 (점이 포함된 경우 처리)
            cleaned_symbols = []
            for symbol in symbols:
                if isinstance(symbol, str):
                    # 일부 심볼에서 점을 대시로 변경 (예: BRK.B -> BRK-B)
                    symbol = symbol.replace('.', '-')
                    cleaned_symbols.append(symbol)
            
            return cleaned_symbols
            
        except Exception as e:
            print(f"Wikipedia에서 S&P 500 목록 가져오기 실패: {e}")
            return None
    
    @classmethod
    def get_symbols_by_category(cls, category: str = "all") -> List[str]:
        """
        카테고리별 심볼 목록 반환
        
        Args:
            category: "sp500", "nasdaq100", "all", "tech", "finance" 등
        """
        if category.lower() == "sp500":
            return cls.get_sp500_symbols()
        elif category.lower() == "nasdaq100":
            return cls.get_nasdaq100_symbols()
        elif category.lower() == "all":
            return cls.get_all_major_symbols()
        elif category.lower() == "tech":
            tech_symbols = [
                "AAPL", "MSFT", "GOOGL", "GOOG", "AMZN", "TSLA", "META", "NVDA", 
                "NFLX", "ADBE", "CRM", "ORCL", "AMD", "INTC", "CSCO", "AVGO"
            ]
            return tech_symbols
        elif category.lower() == "finance":
            finance_symbols = [
                "JPM", "BAC", "WFC", "GS", "MS", "C", "USB", "PNC", "TFC", "COF",
                "AXP", "BLK", "SCHW", "CB", "MMC"
            ]
            return finance_symbols
        else:
            return cls.get_all_major_symbols()
    
    @classmethod
    def validate_symbols(cls, symbols: List[str]) -> Dict[str, bool]:
        """
        심볼들이 유효한지 yfinance로 검증
        
        Returns:
            Dict[symbol, is_valid]: 각 심볼의 유효성 여부
        """
        validation_results = {}
        
        for symbol in symbols:
            try:
                ticker = yf.Ticker(symbol)
                info = ticker.info
                
                # 기본 정보가 있으면 유효한 심볼로 간주
                is_valid = (
                    info and 
                    'symbol' in info and 
                    ('longName' in info or 'shortName' in info)
                )
                validation_results[symbol] = is_valid
                
            except Exception:
                validation_results[symbol] = False
        
        return validation_results

# 상수로 내보내기
SP500_SYMBOLS = USStockSymbols.get_sp500_symbols()
NASDAQ100_SYMBOLS = USStockSymbols.get_nasdaq100_symbols()
ALL_MAJOR_US_SYMBOLS = USStockSymbols.get_all_major_symbols()
