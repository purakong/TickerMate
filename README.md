# 📊 TickerMate - 주식 데이터 관리 API

yfinance와 MySQL을 활용한 전문적인 주식 데이터 관리 시스템입니다.

## 🎯 프로젝트 개요

TickerMate는 다음 기술 스택을 사용하여 구축된 주식 데이터 관리 API입니다:

- **FastAPI**: 고성능 웹 API 프레임워크
- **yfinance**: 실시간 주식 데이터 수집
- **MySQL**: 관계형 데이터베이스
- **SQLAlchemy**: ORM (객체 관계 매핑)
- **Pydantic**: 데이터 검증 및 직렬화

## 🏗️ 프로젝트 구조

```
TickerMate/
├── main.py                    # FastAPI 메인 애플리케이션
├── requirements.txt           # Python 패키지 의존성
├── start_server.sh           # 서버 실행 스크립트
├── .env                      # 환경 변수 설정
├── MySQL_Stock_Learning_Notebook.ipynb  # MySQL 학습 자료
└── app/
    ├── __init__.py
    ├── database.py           # 데이터베이스 연결 설정
    ├── models/               # 데이터 모델
    │   ├── __init__.py
    │   ├── stock.py         # Pydantic 모델
    │   └── database.py      # SQLAlchemy 모델
    ├── services/            # 비즈니스 로직
    │   ├── __init__.py
    │   └── stock_service.py # 주식 데이터 서비스
    └── routers/             # API 라우터
        ├── __init__.py
        └── stock_router.py  # 주식 API 엔드포인트
```

## 🚀 빠른 시작

### 1. 환경 설정

```bash
# 가상환경 활성화 (이미 설정됨)
source .venv/bin/activate

# 패키지 설치 (이미 설치됨)
pip install -r requirements.txt
```

### 2. MySQL 설정

`.env` 파일에서 MySQL 연결 정보를 수정하세요:

```env
DATABASE_URL=mysql+pymysql://사용자명:비밀번호@localhost:3306/tickermate_db
MYSQL_HOST=localhost
MYSQL_PORT=3306
MYSQL_USER=your_username
MYSQL_PASSWORD=your_password
MYSQL_DATABASE=tickermate_db
```

### 3. 서버 실행

```bash
# 스크립트 사용
./start_server.sh

# 또는 직접 실행
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

## 📚 API 엔드포인트

### 기본 엔드포인트

- `GET /` - 루트 페이지
- `GET /health` - 헬스 체크

### 주식 관리 API (`/api/v1` prefix)

#### 주식 정보 관리
- `GET /api/v1/stocks` - 주식 목록 조회 (필터링, 페이징 지원)
- `GET /api/v1/stocks/{stock_id}` - 특정 주식 조회
- `GET /api/v1/stocks/symbol/{symbol}` - 심볼로 주식 조회
- `POST /api/v1/stocks` - 새 주식 등록
- `PUT /api/v1/stocks/{stock_id}` - 주식 정보 업데이트
- `DELETE /api/v1/stocks/{stock_id}` - 주식 삭제

#### 주식 가격 데이터
- `GET /api/v1/stocks/{stock_id}/prices` - 주식 가격 히스토리 조회
- `GET /api/v1/stocks/{stock_id}/latest-price` - 최신 가격 조회

#### yfinance 데이터 수집
- `POST /api/v1/stocks/fetch/{symbol}` - yfinance로 주식 데이터 수집 및 저장
- `GET /api/v1/stocks/info/{symbol}` - yfinance로 주식 정보 조회 (저장 안함)

#### 통계 및 메타데이터
- `GET /api/v1/markets` - 거래소 목록
- `GET /api/v1/sectors` - 섹터 목록
- `GET /api/v1/summary` - 시장 요약 정보

#### 개발용 엔드포인트
- `POST /api/v1/dev/sample-data` - 샘플 데이터 생성

## 📖 API 문서

서버 실행 후 다음 URL에서 자동 생성된 API 문서를 확인할 수 있습니다:

- **Swagger UI**: <http://localhost:8000/docs>
- **ReDoc**: <http://localhost:8000/redoc>

## 🔧 사용 예시

### 1. 주식 데이터 수집

```bash
# Apple 주식 데이터 수집 (1개월)
curl -X POST "http://localhost:8000/api/v1/stocks/fetch/AAPL?period=1mo&interval=1d"

# Tesla 주식 정보 조회 (저장하지 않음)
curl "http://localhost:8000/api/v1/stocks/info/TSLA"
```

### 2. 주식 목록 조회

```bash
# 전체 주식 목록
curl "http://localhost:8000/api/v1/stocks"

# 기술주만 필터링
curl "http://localhost:8000/api/v1/stocks?sector=Technology"

# 페이징 (5개씩, 2페이지)
curl "http://localhost:8000/api/v1/stocks?skip=5&limit=5"
```

### 3. 가격 데이터 조회

```bash
# 특정 주식의 가격 히스토리
curl "http://localhost:8000/api/v1/stocks/1/prices"

# 날짜 범위 지정
curl "http://localhost:8000/api/v1/stocks/1/prices?start_date=2024-01-01&end_date=2024-12-31"
```

## 🎓 MySQL 학습 자료

프로젝트에는 MySQL 초보자를 위한 종합적인 학습 노트북이 포함되어 있습니다:

**`MySQL_Stock_Learning_Notebook.ipynb`**

### 학습 내용:
1. **MySQL 기초 이론** - 데이터베이스 개념, 관계형 DB
2. **실습 환경 구성** - Python-MySQL 연동
3. **데이터베이스 설계** - 스키마 설계, 테이블 생성
4. **yfinance 연동** - 실시간 주식 데이터 수집
5. **데이터 분석** - SQL 쿼리, 시각화
6. **성능 최적화** - 인덱싱, 쿼리 최적화

## 🌟 주요 특징

### 1. **실시간 데이터 수집**
- yfinance API를 통한 실시간 주식 데이터
- 자동 심볼 인식 및 시장 분류
- 중복 데이터 방지

### 2. **확장 가능한 아키텍처**
- 모듈화된 설계 (Model-Service-Router)
- SQLAlchemy ORM 사용
- 타입 힌트 완전 지원

### 3. **완전한 CRUD 기능**
- 주식 정보 관리
- 가격 데이터 히스토리
- 필터링 및 검색

### 4. **자동 문서화**
- FastAPI 자동 API 문서 생성
- Swagger UI 및 ReDoc 지원

### 5. **교육적 가치**
- MySQL 학습 노트북 제공
- 실무 중심의 코드 구조
- 단계별 학습 가이드

## 🔮 확장 계획

이 기본 구조를 바탕으로 다음과 같은 기능들을 추가할 수 있습니다:

1. **고급 분석 기능**
   - 기술적 지표 계산
   - 주식 필터링 알고리즘
   - 포트폴리오 분석

2. **사용자 관리**
   - JWT 인증
   - 사용자별 포트폴리오
   - 권한 관리

3. **실시간 기능**
   - WebSocket 실시간 가격 업데이트
   - 알림 시스템
   - 대시보드

4. **데이터 확장**
   - 더 많은 데이터 소스 연동
   - 뉴스 데이터
   - 경제 지표

## 🤝 기여하기

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 라이선스

이 프로젝트는 MIT 라이선스 하에 배포됩니다.

---

💡 **시작하기**: MySQL 학습 노트북부터 시작하여 단계적으로 학습하면서 실제 주식 데이터로 실습해보세요!
폴더에 Pydantic 모델 추가