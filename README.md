# Advice Agent - AI 기반 지출 분석 및 조언 생성 서비스

> Google ADK(Agent Development Kit)를 활용한 Multi-Agent 지출 분석 오케스트레이션 서비스

[![Python](https://img.shields.io/badge/Python-3.12+-blue.svg)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.121+-green.svg)](https://fastapi.tiangolo.com/)
[![Docker](https://img.shields.io/badge/Docker-Ready-blue.svg)](https://www.docker.com/)

## 📋 프로젝트 개요

**Advice Agent**는 사용자의 지출 데이터를 분석하여 개인화된 금융 조언을 제공하는 AI 마이크로서비스입니다. Google의 **Agent Development Kit(ADK)를** 활용하여 여러 에이전트가 협력하는 Multi-Agent 아키텍처로 구현되었으며, 메인 백엔드 애플리케이션에서 HTTP API를 통해 호출됩니다.

### 🎯 핵심 기능

- **월간 지출 요약**: 전월 대비 지출 증감 분석 및 전반적인 재정 상태 평가
- **지출 습관 인사이트**: 사용자의 지출 패턴 분석 및 개선 방향 제시
- **카테고리별 맞춤 조언**: 예산 대비 실제 지출 분석 및 카테고리별 상태 태그 부여
- **자동 검증 및 재시도**: LoopAgent를 통한 출력 검증 및 자동 재시도 메커니즘

## 🏗️ 시스템 아키텍처

### Multi-Agent 구조

```
ExpenseAnalyzerCoordinator (Main Agent)
├── MonthlySummaryAgent        # 월간 지출 요약 분석
├── HabitInsightAgent          # 지출 습관 인사이트
└── CategoryAdvisorLoopAgent   # 카테고리별 조언 (검증 포함)
    ├── CategoryAdvisorAgent   # 카테고리 조언 생성
    └── CategoryValidatorAgent # 출력 검증 및 재시도 로직
```

각 Sub-Agent는 독립적인 역할을 수행하며, 메인 Coordinator가 호출하여 최종 조언 리스트를 생성합니다.

### 기술 스택

| Category | Technology |
|----------|-----------|
| **Framework** | FastAPI, Google ADK 1.11+ |
| **AI/LLM** | OpenAI GPT-4-mini (via LiteLLM) |
| **Language** | Python 3.12+ |
| **Database** | SQLite (세션 관리) |

## 🚀 빠른 시작

### 사전 요구사항

- Python 3.12+
- UV (권장) 또는 pip
- OpenAI API Key

### 로컬 실행

```bash
# 1. 저장소 클론
git clone <repository-url>
cd advice-agent

# 2. 환경 변수 설정
echo "OPENAI_API_KEY=your_api_key" > .env

# 3. 의존성 설치 및 서버 실행
uv sync
uv run fastapi run main.py
```

## API

### POST `/generate-advice`

사용자의 지출 데이터를 받아 AI 기반 조언을 생성합니다.

**Request Body:**

```json
{
  "thisMonthTotalExpense": 4989190,
  "thisMonthBudgets": [
    {
      "categoryName": "식비",
      "totalExpense": 305000,
      "budget": 350000
    },
    {
      "categoryName": "외식/배달",
      "totalExpense": 974000,
      "budget": 600000
    }
  ],
  "monthlyExpenseTotals": [
    {"month": 11, "totalExpense": 3491490},
    {"month": 12, "totalExpense": 4989190}
  ],
  "thisMonthExpenses": [
    {
      "name": "브런치",
      "amount": 31000,
      "postedAt": "2025-12-28T15:00:00.000Z",
      "accountName": "현대카드",
      "categoryName": "외식/배달"
    }
  ]
}
```

**Response:**

```json
{
  "advices": [
    {
      "type": "SUMMARY_REPORT",
      "adviceText": "이번 달 지출이 전월 대비 43% 증가했습니다...",
      "tag": null,
      "categoryName": null
    },
    {
      "type": "CATEGORY_TIPS",
      "adviceText": "외식/배달 카테고리에서 예산을 초과했습니다...",
      "tag": "OVERRUN",
      "categoryName": "외식/배달"
    }
  ]
}
```

### 조언 타입 및 태그

**AdviceType:**
- `SUMMARY_REPORT`: 전체 지출 요약
- `HABIT_INSIGHT`: 지출 습관 분석
- `CATEGORY_TIPS`: 카테고리별 맞춤 조언

## 🧩 프로젝트 구조

```
advice-agent/
├── advice_agent/
│   ├── agent.py              # Main Coordinator Agent
│   ├── models.py             # Pydantic 스키마 정의
│   ├── prompt.py             # Coordinator 프롬프트
│   └── sub_agents/
│       ├── monthly_summary/  # 월간 요약 에이전트
│       ├── habit_insight/    # 습관 인사이트 에이전트
│       ├── category_advisor/ # 카테고리 조언 에이전트
│       └── category_advisor_loop/ # 검증 및 재시도 로직
├── runner.py                 # Agent 실행 로직
├── main.py                   # FastAPI 애플리케이션
├── Dockerfile                # Docker 이미지 정의
├── pyproject.toml            
└── README.md                 
```

## 💡 메인 프로젝트와의 통합

이 서비스는 메인 백엔드 애플리케이션에서 다음과 같은 흐름으로 사용됩니다:

1. 백엔드가 사용자의 지출 데이터를 수집
2. `/generate-advice` 엔드포인트로 HTTP POST 요청
3. AI 에이전트들이 협력하여 조언 생성
4. 생성된 조언을 백엔드 데이터베이스에 저장
5. 클라이언트에게 개인화된 금융 조언 제공
