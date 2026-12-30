<a id="claude-certified-architect---professional-ccar-p-the-complete-study-guide"></a>

# Claude Certified Architect - Professional (CCAR-P): 완벽 학습 가이드

Anthropic의 Professional 등급 아키텍트 시험을 위한 종합 준비 가이드입니다. Part I은 주제별로 내용을 학습합니다. Part II는 복습을 위해 같은 내용을 시험 도메인과 공식 스킬 기준으로 다시 정리합니다. Part III는 함정 답안, 풀이 문제, 최종 체크리스트를 다룹니다.

[preporato.com](https://preporato.com)에서 관리합니다. 2026년 12월에 공식 시험 가이드(버전 1.1, 2026년 12월 7일 시행), Anthropic 프로그램 페이지, 최신 Claude API 및 Claude Code 문서를 기준으로 사실을 확인했습니다.

---

<a id="contents"></a>

## 목차

- [소개](#introduction)
- [시험 형식](#exam-format)
- **Part I: 학습 내용**
  - [1장: 아키텍처 패턴과 솔루션 설계](#chapter-1-architecture-patterns-and-solution-design)
  - [2장: 모델, 프롬프팅, 컨텍스트 엔지니어링](#chapter-2-models-prompting-and-context-engineering)
  - [3장: 통합 메커니즘](#chapter-3-integration-mechanisms)
  - [4장: 검색(retrieval) 아키텍처와 품질](#chapter-4-retrieval-architecture-and-quality)
  - [5장: 평가, 테스트, 최적화](#chapter-5-evaluation-testing-and-optimization)
  - [6장: 거버넌스, 안전, 컴플라이언스](#chapter-6-governance-safety-and-compliance)
  - [7장: 이해관계자와 솔루션 라이프사이클](#chapter-7-stakeholders-and-the-solution-lifecycle)
  - [8장: 팀 역량 강화](#chapter-8-team-enablement)
- **Part II: 시험 도메인 노트**
  - [7개 도메인 전체](#part-ii-exam-domain-notes)
- **Part III: 시험 준비**
  - [준비 사다리](#the-preparation-ladder)
  - [12가지 함정 답안](#the-twelve-trap-answers)
  - [시험 당일 전략](#exam-day-strategy)
  - [풀이 문제](#worked-questions)
  - [6주 학습 계획](#6-week-study-plan)
  - [시험 전 체크리스트](#pre-exam-checklist)
  - [참고 자료](#resources)

---

<a id="introduction"></a>

## 소개

CCAR-P(Claude Certified Architect - Professional)는 아키텍트 트랙의 최상위 자격입니다. 이 자격은 Claude 솔루션의 전체 수명 주기에 책임을 지는 사람을 인증합니다. 즉, 모호한 비즈니스 요청을 아키텍처로 바꾸고, 어디에서 실행하고 어떻게 연결할지 선택하며, 첫날부터 평가와 거버넌스를 설계에 반영하고, 확률적 시스템이 실제로 제공할 수 있는 것만 약속하며, 결과물을 구축하고 운영하는 팀의 역량을 키우는 사람입니다.

이 시험은 엔터프라이즈 프로젝트처럼 읽힙니다. Foundations 등급([CCAR-F](../ccar-f/ko-README.md))이 시스템을 올바르게 구축할 수 있는지를 묻는다면, Professional 등급은 솔루션을 책임지고 소유할 수 있는지를 묻습니다. 대부분의 문항은 구속 조건(binding constraint, 예: 데이터 레지던시 의무, 지연 시간 상한, 감사 요구 사항, 예산)을 제시하고, 어떤 선택지가 그 조건을 충족하며 어떤 트레이드오프를 치르는지 묻습니다. 오답 선택지는 대개 다른 맥락에서는 맞는 말입니다. 핵심 역량은 어떤 제약이 결정을 좌우하는지 알아차리는 것입니다. 자매 시험인 [CCDV-P](../ccdv-p/ko-README.md)는 프로덕션에서 Claude 시스템을 운영하는 엔지니어를 위한 Professional 시험입니다.

**응시 대상:** 시스템 아키텍처 또는 플랫폼 엔지니어링 경력 3년 이상, 프로덕션 Claude 또는 LLM 솔루션 제공 경험 6개월 이상인 솔루션 아키텍트. 공식 선수 조건은 없습니다. 용어를 익히기 위해 CCAR-F를 먼저 응시하는 것을 권장하지만 필수는 아니며, Foundations 자격이 Professional로 전환되지는 않습니다.

<a id="exam-format"></a>

## 시험 형식

| | |
|---|---|
| 문항 수 | 70문항: 채점 60문항과 구별할 수 없는 비채점 시범 문항 10개 |
| 시험 시간 | 답안 작성 120분, 총 착석 시간 약 135분 |
| 문항 유형 | 시나리오 기반이며, 각 문항에 선택할 응답 수가 명시됩니다. **부분 점수 없음**: 선택한 모든 선택지가 타당해야 합니다 |
| 합격 점수 | 100-1000 환산 점수 중 720점, 성적표에 도메인별 정답률 표시 |
| 응시 방식 | Pearson VUE, 온라인 감독(OnVUE) 또는 시험 센터 |
| 응시료 | 회당 $175 |
| 등록 | Anthropic Partner Academy, Claude Partner Network 소속 조직 근무자에게 개방(회사 이메일로 로그인), 결제는 Pearson 결제 페이지에서 진행 |
| 언어 | 영어 또는 일본어, 일정 예약 시 선택 |
| 일정 변경 | OnVUE 예약은 1시간 전까지, 시험 센터 예약은 48시간 전까지 무료 |
| 재응시 | 매 응시마다 전액 지불, 첫 번째·두 번째·세 번째 불합격 후 각각 14일·30일·90일 대기, 12개월 내 최대 4회 응시 |
| 유효 기간 | 12개월, 만료 전 비감독 방식 무료 갱신, 만료 후에는 감독 시험 전체 재응시 |

<a id="exam-domains"></a>

### 시험 도메인

| 도메인 | 비중 | 채점 문항 수(약) | 핵심 초점 |
|--------|--------|-------------------|------------|
| 1. Solution Design and Architecture | 18% | ~11 | 위임, 패턴 선택, 분해, 가치, 배포 surface와 런타임 |
| 2. Claude Models, Prompting, and Context Engineering | 13% | ~8 | 티어, 프롬프트 진단, 기법, 토큰 경제학, 캐싱, effort와 컨텍스트 라이프사이클 |
| 3. Integration | 21% | ~13 | 최소 권한, 인증, 구속 조건, 모니터링, 검색, 연결 메커니즘, 신뢰성 |
| 4. Evaluation, Testing, and Optimization | 17% | ~10 | 커버리지 공백, 비즈니스 기반 eval, judge 편향, 실험, 근본 원인, 비용, 마이그레이션 |
| 5. Governance, Safety, and Risk Management | 16% | ~10 | 가드레일 배치, 인젝션 표면, 위험 순위, HITL 게이트, 컴플라이언스 통제, 편향 |
| 6. Stakeholder Communication and Lifecycle Management | 7% | ~4 | 지원 불가능한 약속, ADR, 인수인계 완결성 |
| 7. Developer Productivity and Operational Enablement | 8% | ~5 | 워크플로 패키징, Agent SDK 및 Claude Code 구성, AI 코드에 대한 책임 |

---

<a id="part-i-the-material"></a>

# Part I: 학습 내용

<a id="chapter-1-architecture-patterns-and-solution-design"></a>

## 1장: 아키텍처 패턴과 솔루션 설계

<a id="11-delegating-between-claude-and-people"></a>

### 1.1 Claude와 사람 사이의 업무 위임

어떤 패턴을 고르기 전에 누가 무엇을 할지 정하세요. 비즈니스 프로세스의 각 단계를 **Claude**, **사람**, 또는 **둘이 함께**(Claude가 초안을 작성하고 사람이 결정) 중 하나에 할당하고, 각 할당을 세 가지 기준으로 정당화합니다.

- **가역성(Reversibility):** 실수를 저렴하게 되돌릴 수 있는가?
- **위험도(Stakes):** 실수의 비용은 얼마이며, 누가 그 비용을 치르는가?
- **책임성(Accountability):** 결과에 대해 지정된 사람이 답해야 하는가(규제 기관, 계약, 고용 결정)?

되돌릴 수 있고 위험도가 낮은 단계는 Claude에게 맡깁니다. 되돌릴 수 없거나 책임이 따르는 단계는 사람에게 남기거나 게이트를 둡니다(6.4장). 시험이 정답으로 인정하는 답은 "Claude가 전부 한다"나 "Claude는 아무것도 하지 않는다"인 경우가 거의 없습니다.

<a id="12-the-architecture-patterns"></a>

### 1.2 아키텍처 패턴

| 패턴 | 정의 | 선택 시점 |
|---------|-----------|--------------|
| Augmented LLM | 검색, 도구, 메모리로 보강한 단일 모델 호출 | 범위가 잘 정의된 한 번의 호출로 과업이 해결될 때, 비용과 지연 시간이 가장 낮음 |
| Workflow | 개발자가 정의한 고정 순서로 여러 번 모델을 호출 | 단계를 미리 알고 있고 예측 가능성이나 감사 가능성이 중요할 때 |
| Agentic | 모델이 개방형 루프를 돌며 도구와 단계를 스스로 선택 | 경로를 미리 열거할 수 없고 탐색이 필요할 때 |
| Skills-based | 위 패턴 중 하나 위에, 과업이 일치하면 모델이 로드하는 패키지형 절차(Skills) | 같은 노하우를 여러 팀과 surface에서 재사용하고, 한 곳에서 관리하고 버전 관리해야 할 때 |

지배 원칙은 **요구 사항을 충족하는 가장 단순한 패턴으로 시작하라**는 것입니다. Augmented 호출로 시나리오가 충족된다면 workflow와 agentic 답은 모두 오답입니다. 예측 가능성이나 감사 요구 사항은 workflow를 가리킵니다. 개방형 탐색은 비용과 지연 시간의 변동을 감수하고 에이전트를 가리킵니다. 재사용과 거버넌스 요구 사항은 Skills를 가리킵니다. 선택한 패턴은 **위임 경계(delegation boundary)**도 결정합니다. Workflow는 순서 결정을 코드에 남기고, 에이전트는 그 결정을 모델에 넘깁니다.

완전한 아키텍처는 네 부분으로 구성됩니다. **입력, 처리, 출력, 그리고 피드백 루프**(eval, 사용자 신호, 모니터링이 설계로 다시 반영됨)입니다. **엔드투엔드 평가** 문제는 명시된 부하나 신뢰 조건에서 어떤 구성 요소가 가장 먼저 실패하는지 묻습니다. 트래픽이 10배일 때의 단일 공유 검색 인덱스, 입력이 신뢰할 수 없게 되었을 때 쓰기 권한이 있는 도구, 세션이 길어졌을 때의 세션 저장소 등입니다. 가장 인상적인 구성 요소가 아니라, 명시된 요구 사항(확장성, 유지 보수성, 접근 제어)에 비추어 가장 약한 고리를 찾으세요.

<a id="13-orchestrator-and-subagent-decomposition"></a>

### 1.3 오케스트레이터와 서브에이전트 분해

- 분해가 실제로 의미 있을 때만 멀티 에이전트로 가세요. 병렬로 실행할 수 있는 독립 하위 작업이 있어야 오케스트레이터와 워커 구성이 정당화됩니다. 범위가 좁은 단일 도메인 과업은 하나의 에이전트에 속합니다.
- **역량 기준**(조사, 분석, 작성) 또는 **데이터 도메인 기준**(지역별, 제품 라인별)으로 분해합니다.
- 출력이 연쇄되면 순차적 인계, 하위 작업이 독립적이면 병렬 fan-out 후 종합(synthesis) 단계에서 병합합니다.
- 제안된 분해를 **관찰 가능성과 오류 복구** 기준으로 판단하세요. 어떤 서브에이전트가 실패했는지 볼 수 있는가? 나머지를 다시 실행하지 않고 하나의 하위 작업만 재시도할 수 있는가? 분해는 **작업 경계**(책임의 중복 또는 누락), **제어 흐름**(재시도나 타임아웃의 담당자 부재), **결과 종합**(오케스트레이터가 규칙 없이 상충하는 보고를 병합)에서 실패합니다.

<a id="14-value-based-decisions"></a>

### 1.4 가치 기반 의사 결정

모든 아키텍처 답변을 시나리오가 명시한 가치에 고정하세요. **효율성**(처리량, 자동화율), **혁신(transformation)**(비즈니스에 없던 새로운 역량), **생산성**(1인당 절감 시간), **솔루션 비용**(거래당 지출), **성능 SLA**(지연 시간, 가용성, 정확도 하한)입니다. 두 답이 모두 기술적으로 타당하다면, 명시된 비용 또는 SLA 상한 안에서 명시된 성과를 극대화하는 답이 정답입니다. 경쟁하는 기능 제안이 들어오면 기술적 흥미가 아니라 측정 가능한 비즈니스 가치로 순위를 매기세요.

<a id="15-deployment-surface-and-agent-runtime"></a>

### 1.5 배포 surface와 에이전트 런타임

모델이 어디에서 실행되는지는 결과를 동반하는 아키텍처 결정입니다.

| Surface | 강점 | 감수해야 할 트레이드오프 |
|---------|----------|---------------------|
| Anthropic API(퍼스트 파티) | 새 모델과 기능이 가장 먼저 제공됨 | 데이터가 귀사의 클라우드 계정 밖에서 처리됨 |
| Anthropic이 운영하는 클라우드 마켓플레이스(Claude Platform on AWS, Google Cloud의 Anthropic 관리형 제공) | 클라우드 결제와 IAM, 퍼스트 파티 기능 대부분 | Anthropic이 데이터를 처리하므로, 클라우드 제공업체 경계 안에 머물러야 한다는 의무는 충족하지 못함 |
| 클라우드 제공업체가 운영(Amazon Bedrock, Google Vertex AI) 또는 Microsoft Foundry에서 제공 | 기존 클라우드 계약, 결제, IAM, Bedrock과 Vertex AI에서는 제공업체의 경계와 컴플라이언스 인증도 활용 | 기능이 늦게 도착하거나 아예 제공되지 않을 수 있고, 일부 런타임은 제공되지 않음. Foundry는 Anthropic이 운영하므로 각 배포가 어디에서 데이터를 처리하는지 확인 필요 |

| 에이전트 런타임 | 루프와 세션 상태의 소유자 | 적합한 경우 |
|---------------|-------------------------------------|------|
| Messages API 루프(귀사의 코드) | 귀사 | 완전한 제어, 모든 surface |
| 자체 호스팅 Agent SDK 또는 headless Claude Code | 귀사, 귀사의 인프라에서 | 귀사의 경계 안에서 유능한 에이전트 하네스가 필요할 때 |
| Claude Managed Agents(beta) | 제공업체가 루프와 세션 상태를 호스팅하며, 기본적으로 세션마다 샌드박스 제공 | 속도, 소유할 세션 상태 없음. Claude API, Claude Platform on AWS, Google Cloud의 Anthropic 관리형 제공, Amazon Bedrock에서 제공되며, Bedrock에서는 AWS가 운영하고 도구는 귀사의 AWS 계정에서 실행됨. Vertex AI와 Foundry에는 없음 |

시험이 자주 활용하는 규칙:

- **레지던시 의무는 구속력이 있습니다.** 모델 입력이 클라우드 경계 안에 머물러야 한다면 클라우드 surface가 정답이며, 기능 지연을 감수합니다. 호스팅 런타임이 없는 surface에서는 에이전트 루프와 세션 상태도 직접 소유해야 합니다.
- **ZDR(zero data retention)은 데이터를 얼마나 오래 보관하는지를 규율할 뿐, 어디에서 처리하는지는 규율하지 않습니다.** ZDR만으로는 레지던시 의무를 결코 충족하지 못합니다.
- **Surface 선택이 런타임 선택을 제약합니다.** 트레이드오프 없이 모든 요구 사항을 충족한다고 주장하는 답은 대개 오답입니다.
- **확정하기 전에 최신 가용성 페이지를 확인하세요.** Surface는 매달 기능이 추가되므로(호스팅 런타임은 2026년 12월에 Bedrock에 도입됨) 확인 날짜를 의사 결정 기록에 남기세요. 시험 문항에서는 시나리오에 제시된 사실이 결정합니다.

<a id="chapter-2-models-prompting-and-context-engineering"></a>

## 2장: 모델, 프롬프팅, 컨텍스트 엔지니어링

<a id="21-model-tiers"></a>

### 2.1 모델 티어

| 티어 | 최적화 대상 | 선택 시점 |
|------|--------------|--------------|
| Fable 클래스 | 가장 까다로운 추론, 역량과 가격 모두 Opus보다 위 | 자체 eval에서 더 높은 effort의 Opus로도 부족하다고 나타날 때 |
| Opus 클래스 | 가장 어려운 추론, 장기 agentic 작업 | 실패 비용이 크고 처리량이 적을 때 |
| Sonnet 클래스 | 역량, 비용, 지연 시간의 균형 | 대부분의 엔터프라이즈 워크로드의 프로덕션 기본값 |
| Haiku 클래스 | 최저 비용과 지연 시간 | 대량의, 범위가 명확한 과업: 분류, 라우팅, 추출 |

**모든** 구속 조건(지연 시간, 비용, 품질)을 충족하는 티어를 선택하고, 탈락한 각 티어가 왜 실패하는지 설명할 수 있어야 합니다. SLA에 비해 너무 느림, 해당 처리량에서 너무 비쌈, 품질 하한 미달 등입니다. 기본값은 균형형으로 두고 근거에 따라 이동하세요. 대규모에서는 **단일 모델보다 라우팅이 낫습니다**.

```python
def answer(query: str) -> str:
    triage = client.messages.create(
        model="claude-haiku-5-5", max_tokens=16,
        thinking={"type": "disabled"},      # thinking counts toward max_tokens
        messages=[{"role": "user", "content": f"Reply SIMPLE or COMPLEX only:\n{query}"}],
    )
    label = next(b.text for b in triage.content if b.type == "text").strip()

    model = "claude-haiku-5-5" if label == "SIMPLE" else "claude-sonnet-5-6"
    response = client.messages.create(model=model, max_tokens=4000,
                                      messages=[{"role": "user", "content": query}])
    return next(b.text for b in response.content if b.type == "text")
```

<a id="22-diagnosing-and-revising-a-system-prompt"></a>

### 2.2 시스템 프롬프트 진단과 수정

품질이 떨어지거나 일관성 없는 출력은 대개 **명세 부족(underspecification)**에서 비롯됩니다. 프롬프트가 무엇이 범위 안인지, 어떤 형식을 쓸지, 어려운 경우에 무엇을 할지 말하지 않은 것입니다. 좋은 시스템 프롬프트는 역할, 명시적이고 **테스트 가능한** 기준, 경계 문구, 출력 형식 순으로 구성됩니다. 정밀성을 높이는 방향으로 수정하되 **과잉 제약(over-constrain)**하지는 마세요. 정당한 변형(다르지만 유효한 구조, 필요한 확인 질문)까지 억누를 만큼 경직된 규칙도 실패입니다. "SQL injection과 인증 우회를 표시하라"는 테스트 가능하지만 "주의하라"는 그렇지 않습니다.

<a id="23-choosing-a-prompting-technique"></a>

### 2.3 프롬프팅 기법 선택

| 기법 | 용도 | 비용 |
|-----------|-----------|------|
| Zero-shot | 단순하고 모호하지 않은 과업 | 최저 |
| Few-shot(예시 2-4개) | 형식과 엣지 케이스 판단을 가르칠 때, 올바른 거절 예시를 포함 | 입력 토큰 증가 |
| 프롬프트 기반 추론("단계별로 생각하라") | 네이티브 thinking이 없는 모델에서 추론을 보이게 할 때, 또는 출력에 추론이 필요할 때 | 출력 토큰 |
| effort를 활용한 네이티브(adaptive) thinking | 최신 모델의 다단계 문제, 모델이 얼마나 생각할지 결정하고 effort가 상한을 설정 | Thinking 토큰, 라우트별로 effort 조정 |
| Structured output | 다른 시스템이 파싱하는 출력 | 사전 스키마 설계 |

**관찰된 실패**를 가장 낮은 토큰 비용으로 해결하는 기법을 고르세요. 형식 실패에는 추론을 늘리는 대신 structured output이 필요하고, 추론 실패에는 예시를 늘리는 대신 thinking이 필요합니다.

<a id="24-token-economics-and-caching"></a>

### 2.4 토큰 경제학과 캐싱

토큰 예산과 호출량에 비추어 컨텍스트를 무엇이 채우는지 분석하세요. 반복되는 시스템 프롬프트, 매 호출마다 로드되는 도구 정의, 매 턴마다 다시 보내는 문서, 비대한 도구 출력 등입니다. 과업 관련 정보를 담지 않는 것은 줄이고, 반드시 다시 보내야 하는 것은 캐시하세요.

Prompt caching은 안정적인 접두부(prefix)의 처리된 형태를 저장하여 반복 호출이 재처리를 건너뛰게 합니다. 캐시 읽기는 대부분의 모델에서 기본 입력 요금의 10%, Opus와 Sonnet 5.5 및 5.6에서 5%, Fable 5.1과 5.2에서 2.5%로 과금됩니다. 쓰기는 기본 5분 캐시에서 1.25배, 1시간 캐시에서 2배입니다.

- **접두부 일치 방식입니다.** 한 바이트라도 바뀌면 그 뒤의 모든 것이 무효화됩니다. 렌더링 순서는 tools, system, messages 순입니다.
- **변경 주기에 따른 breakpoint.** 절대 바뀌지 않는 내용(도구, 정책) 뒤에 하나, 하루에 몇 번 바뀌는 내용(고객별 문서) 뒤에 하나를 두고, 요청별 내용은 마지막에 둡니다. 요청별 질문 뒤에 breakpoint를 두면 모든 접두부가 고유해집니다.
- **Rolling breakpoint**는 늘어나는 대화를 따라 이동하여 매 턴이 캐시에서 기록을 읽게 합니다.
- **모듈형 또는 Skill 기반 패키징**은 재사용 가능한 지침을, 한 단어 차이로 캐시 항목을 공유하지 못하는 복사-붙여넣기 변형 대신 안정적이고 버전 관리되는 단위로 유지합니다.
- **대표적인 캐시 파괴 요인:** 접두부 앞쪽의 타임스탬프나 사용자 ID, 호출 사이에 순서가 바뀌는 도구 정의, 섞인 문서 순서.
- **효과가 없는 경우:** 호출이 드문 경우(항목이 먼저 만료됨) 또는 최소 캐시 가능 길이보다 짧은 접두부.

```python
system=[
    {"type": "text", "text": POLICIES + OUTPUT_FORMAT,      # never changes
     "cache_control": {"type": "ephemeral"}},                # breakpoint 1: tools + policies
    {"type": "text", "text": customer_contract,             # changes per customer
     "cache_control": {"type": "ephemeral"}},                # breakpoint 2
],
messages=[{"role": "user", "content": per_request}]          # volatile, after both breakpoints
```

<a id="25-reasoning-effort-and-the-context-lifecycle"></a>

### 2.5 추론 effort와 컨텍스트 라이프사이클

장시간 실행되는 에이전트에서는 효과가 있는 곳에 추론을 배분하세요. 계획 수립과 어려운 판단 단계에는 높은 effort를, 일상적인 서브에이전트와 대량 턴에는 낮은 effort를 씁니다. 그런 다음 긴 세션에서 컨텍스트를 어떻게 유지할지 선택합니다.

| 기법 | 동작 | 적합한 경우 |
|-----------|-------------|------|
| Context editing | 기록에서 오래된 도구 결과(또는 thinking)를 지움 | 오래된 결과가 짐이 되는 도구 중심 루프 |
| Memory tool | 에이전트가 나중에 읽을 저장소에 영속적인 메모를 기록 | 한 세션보다 오래 살아남아야 하는 지식 |
| Compaction | 이전 기록을 더 짧은 형태로 요약 | 결정의 흐름이 중요한 긴 대화 |

세 가지는 함께 쓰입니다. 먼저 불필요한 도구 결과를 지우고, 대화 자체가 길어지면 compaction을 수행하며, 둘 다를 넘어 살아남아야 하는 것은 메모리에 기록합니다. 엄격한 지연 시간 목표에는 작업이 계속되는 동안 백그라운드에서 실행되는 compaction이 유리합니다. 엄격한 정확도 목표에는 정확한 수치를 facts 블록이나 메모리에 보관하는 쪽이 유리한데, 요약은 수치를 흐리기 때문입니다.

주의(attention)는 창의 양 끝에 집중됩니다. 중요한 지침과 핵심 사실은 처음이나 끝에 두세요.

<a id="chapter-3-integration-mechanisms"></a>

## 3장: 통합 메커니즘

가장 비중이 큰 도메인(21%)입니다. 십여 문항을 예상하세요.

<a id="31-choosing-the-connection-mechanism"></a>

### 3.1 연결 메커니즘 선택

| 메커니즘 | 정의 | 선택 시점 |
|-----------|-----------|--------------|
| MCP | 도구, 리소스, 프롬프트를 호환되는 모든 클라이언트에 노출하는 개방형 프로토콜 | 하나의 기능을 여러 클라이언트와 surface에서 재사용해야 할 때 |
| Direct API / CLI | 서비스와의 직접 통합 | 단일 애플리케이션, 낮은 지연 시간, 완전한 제어, 재사용 필요 없음 |
| Agent-to-agent 인계 | 자체 도구와 추론을 가진 자율 시스템 간의 위임 | 독립적으로 운영, 확장, 실패해야 하는 별개의 책임 영역 |

**지연 시간**(모든 홉이 시간을 더하며 직접 호출이 가장 빠름), **보안**(누가 무엇에 인증하는가), **상태성**(상대방이 호출 간 상태를 유지하는가)을 따져 보세요. MCP 자체는 현재 사양(2026-07-28)에서 세션을 유지하지 않습니다. 어떤 서버 인스턴스든 어떤 요청에도 응답할 수 있으며, 호출 간 상태가 필요한 서버는 명시적 핸들을 반환합니다. 단계 사이에 자체 상태를 유지해야 하는 장기 실행 작업은 다른 에이전트에 인계할 이유가 됩니다. "여러 팀과 클라이언트가 같은 도구를 필요로 한다"는 MCP를 의미하고, 단일 제품 안의 일회성 통합은 직접 통합을 의미하며, 이를 프로토콜 계층으로 감싸면 이점 없이 유지 보수만 늘어납니다.

<a id="32-least-privilege-tool-configuration"></a>

### 3.2 최소 권한 도구 구성

역량 비대(capability bloat)는 에이전트가 과업에 필요한 것보다 많은 도구와 권한을 갖는 상태입니다. 징후는 과업을 훨씬 넘는 도구 수, 중복되는 설명, "만일을 위해" 부여한 광범위한 쓰기 권한, 호출 로그에는 한 번도 나타나지 않지만 모든 요청에 포함되는 도구입니다. 각 도구 연결에 대해 **제거**할지, **범위를 축소**할지(읽기 전용, 단일 리소스, 단일 테넌트), **컨텍스트 효율적인 접근 패턴으로 대체**할지 결정하세요. 예를 들어 40개의 엔드포인트 도구 대신 하나의 검색 도구, 작업마다 도구를 두는 대신 API 위에서의 code execution입니다. 지나치게 큰 에이전트는 범위가 한정된 서브에이전트로 분할합니다.

<a id="33-progressive-discovery-versus-monolithic-context"></a>

### 3.3 점진적 발견 대 단일 컨텍스트

점진적 발견(progressive discovery)은 에이전트가 범위를 좁혀 감에 따라 도구 정의, Skills, 스키마, 참조 데이터를 필요할 때 로드합니다(지연 로딩을 사용하는 tool search, 사용할 때만 전체 텍스트가 로드되는 Skills). 단일(monolithic) 로딩은 모든 것을 매 요청에 미리 넣습니다. **도구 세트나 코퍼스가 클 때는 점진적 발견이 유리합니다**. 추가 발견 단계라는 대가를 치르는 대신 토큰 비용이 낮고, 주의가 더 잘 집중되며, 선택 정확도가 높아집니다. 지연 시간에 민감한 경로의 작고 안정적인 도구 세트라면 단일 로딩도 괜찮습니다.

<a id="34-authentication-and-authorization"></a>

### 3.4 인증과 인가

- **에이전트는 호출한 사용자의 권한으로 동작합니다.** 모든 사용자가 공유하는 과도한 권한의 서비스 계정 하나는 사용자별 경계와 감사 추적을 지워 버립니다.
- **자격 증명 노출**(프롬프트, 코드, 클라이언트 앱, 로그, 커밋된 구성에 있는 키)과 **권한 상승**(권한이 낮은 사용자가 에이전트를 통해 높은 권한의 데이터에 접근하게 하는 도구)을 찾으세요. 각각에 대한 완화책을 명시합니다. 시크릿 매니저에 시크릿 보관, 수명이 짧고 범위가 한정된 토큰, 도구 자체의 사용자별 인가 검사입니다.
- 모든 도구 호출은 귀속 가능해야 합니다. 누가 트리거했고, 어떤 권한으로, 어떤 리소스에 대해 실행되었는지.

<a id="35-production-reliability-controls"></a>

### 3.5 프로덕션 신뢰성 통제

트레이스에서 실패 패턴을 읽은 뒤 통제를 고르세요.

| 패턴 | 통제 |
|---------|---------|
| 429 rate-limit 오류의 급증 | 클라이언트 측 rate limiting과 큐잉, `retry-after`를 준수하는 backoff |
| 일시적인 500 / 529 오류 | 상한이 있는 exponential backoff와 jitter를 적용한 재시도 |
| 재시도 후 중복된 부수 효과(이중 결제, 중복 티켓) | 부수 효과가 있는 도구에 **idempotency key**를 적용하여 재시도된 요청이 원래 결과를 반환하도록 함 |
| 모델이나 리전이 지속적으로 사용 불가 | 품질 트레이드오프를 미리 수용한 상태에서 다른 모델이나 surface로 fallback 라우팅 |

Idempotency 행은 응시자들이 놓치는 항목입니다. 도구는 실행되었지만 클라이언트가 결과를 보기 전에 타임아웃되면, 모든 재시도는 이미 완료된 작업을 반복합니다. 재시도를 줄이면 빈도가 줄 뿐이고, idempotency key가 있어야 안전해집니다. 모델에게 "먼저 확인하라"고 지시하는 프롬프트로는 해결할 수 없는데, 재시도는 모델이 이전 결과를 볼 수 없는 클라이언트에서 일어나기 때문입니다.

<a id="36-relieving-the-binding-constraint-and-monitoring"></a>

### 3.6 구속 조건 완화와 모니터링

시스템의 지배적 제약이 **정확도**나 **지연 시간**일 때, 후보 변경 사항(검색 깊이, 모델 티어, 캐싱, 병렬 호출이나 스트리밍 같은 호출 패턴)을 평가하고, 다른 쪽에 **가장 적은 비용으로** 구속 조건을 완화하는 것을 고르세요. 재순위화(re-ranking)는 지연 시간을 대가로 정확도를 얻고, 캐싱은 아무 대가 없이 지연 시간과 비용을 줄이며, 티어 업그레이드는 둘 다를 대가로 정확도를 얻습니다.

대규모에서는 모니터링이 엉뚱한 것을 지켜볼 때 실패가 감지되지 않습니다. "3주 동안 아무도 알아차리지 못했다"는 시나리오는 어떤 신호가 그것을 드러냈을지 묻습니다. 슬라이스별 품질 샘플링, 도구별 오류율, 거절 및 잘림(truncation) 비율, 과업당 비용, 단계별 지연 시간 백분위수, 각 답변을 검색된 출처와 연결하는 트레이스 등입니다.

<a id="chapter-4-retrieval-architecture-and-quality"></a>

## 4장: 검색(retrieval) 아키텍처와 품질

<a id="41-choosing-the-retrieval-architecture"></a>

### 4.1 검색 아키텍처 선택

| 아키텍처 | 작동 방식 | 적합한 경우 |
|--------------|-------------|------|
| 전체 코퍼스 컨텍스트 | 코퍼스 전체를 프롬프트에 넣음(그리고 캐시함) | 컨텍스트 예산 안에 들어가는 작고 안정적인 코퍼스 |
| 사전 구축 RAG 파이프라인 | 미리 청크 분할, 임베딩, 인덱싱하고 쿼리마다 상위 구절을 검색 | 대규모 코퍼스, 예측 가능한 조회형 쿼리, 엄격한 지연 시간 |
| 도구 기반 agentic search | 에이전트가 도구(search, grep, fetch)로 검색, 읽기, 개선을 수행 | 탐색적이고 멀티홉인 질문, 끊임없이 변하는 코퍼스 |

코퍼스 크기와 변경 빈도, 쿼리 패턴, 지연 시간과 비용 한도를 기준으로 결정하세요.

<a id="42-index-quality-chunking-contextual-retrieval-and-fallbacks"></a>

### 4.2 인덱스 품질: 청킹, contextual retrieval, fallback

| 청크 크기 | 강점 | 약점 |
|-----------|----------|----------|
| 작음(문장/문단) | 정밀한 매칭, 청크당 잡음 감소 | 주변 맥락 손실, 답변이 단서 조건을 놓칠 수 있음 |
| 큼(섹션/페이지) | 맥락과 상호 참조 보존 | 관련성 점수가 희석되고 토큰 비용 증가 |

질문의 세분성에 맞춰 청크를 나누세요. 인덱싱할 때는 **contextual retrieval**을 사용합니다. 임베딩 전에 각 청크 앞에 그 청크가 문서의 어디에 위치하는지(어떤 계약, 어떤 섹션, 어떤 기간)에 대한 짧은 설명을 붙이고, 임베딩과 키워드(BM25) 검색 양쪽에 인덱싱합니다. 그러면 "수수료가 3% 인상된다"는 청크도 2026년 공급업체 갱신에 관한 쿼리로 찾을 수 있습니다. 그다음 **fallback**을 구성하세요. 정확한 식별자(오류 코드, SKU)를 위한 키워드와 시맨틱의 하이브리드 검색, 그리고 검색 점수가 낮을 때 약한 구절로 답하는 대신 더 넓은 검색이나 agentic search로 넘어가는 fallback입니다.

<a id="43-the-retrieval-quality-rules"></a>

### 4.3 검색 품질 규칙

- **1단계 검색의 재현율은 높고 정밀도는 낮을 때 재순위화하세요.** Re-ranker는 넓은 후보 집합의 순서를 다시 매겨 가장 관련성 높은 청크만 프롬프트에 도달하게 합니다.
- **컨텍스트를 채워 넣기 전에 검색 품질부터 고치세요.** 상위 결과에 잡음이 많다면, 더 많이 검색할수록 더 높은 비용으로 모델에 더 많은 잡음을 공급합니다. 품질 해결책으로서의 "청크를 더 많이 검색하라"는 대표적인 함정입니다.
- **코퍼스가 깔끔하게 분할될 때는 시맨틱 검색 전에 메타데이터로 필터링하세요**(제품, 지역, 날짜, 문서 상태).

```python
def retrieve(query: str, region: str, k: int = 5) -> list[Chunk]:
    candidates = index.hybrid_search(                          # keyword + embeddings
        query=query,
        filter={"region": region, "doc_status": "current"},     # metadata first: shrink the space
        top_k=40,                                               # first stage: high recall
    )
    reranked = reranker.score(query, candidates)                # second stage: precision
    if not reranked or reranked[0].score < MIN_SCORE:
        return agentic_fallback(query)                          # weak retrieval: search wider
    return reranked[:k]                                         # only the best reach the prompt
```

답변이 틀렸을 때 해결책은 이 함수 안(청킹, 컨텍스트, 필터, re-ranker, fallback)에 있으며, 결코 `k`를 올리는 데 있지 않습니다.

<a id="chapter-5-evaluation-testing-and-optimization"></a>

## 5장: 평가, 테스트, 최적화

<a id="51-coverage-gaps-metrics-match-failures"></a>

### 5.1 커버리지 공백: 지표를 실패에 맞추기

실패가 프로덕션까지 도달했다면, eval 스위트가 어떤 차원을 한 번도 측정하지 않았는지 물어보세요.

| 신경 써야 할 실패 | 지표 |
|------------------------|--------|
| 틀린 답 | 레이블된 데이터셋 대비 정확도 |
| 출처로 뒷받침되지 않는 답 | Groundedness(모든 주장이 검색된 텍스트로 추적 가능) |
| 느린 응답 | 지연 시간 백분위수(p95/p99), 첫 토큰까지의 시간 |
| 예산 초과 | 요청당 비용, 과업당 토큰 |
| 유해한 출력 | 적대적 세트에서의 안전 위반율 |
| 인젝션과 유출 | 알려진 공격에 대한 보안 테스트 통과율 |

정확도만 채점한 스위트는 유창하지만 근거 없는 답을 잡아낼 수 없고, 적대적 입력을 한 번도 실행하지 않은 스위트는 인젝션을 잡아낼 수 없습니다.

<a id="52-deriving-evaluations-from-the-business-process"></a>

### 5.2 비즈니스 프로세스에서 평가 도출하기

Eval은 의사 결정을 뒷받침하기 위해 존재합니다. 모델 변경, 프롬프트 변경, 릴리스 게이트 등입니다. 그 결정이 영향을 미치는 비즈니스 프로세스 부분을 골라 **비즈니스 성과**(올바르게 처리된 청구, 재오픈 없이 해결된 티켓)에서 성공 기준을 도출하고, 어렵고 드문 사례를 알려진 비율로 포함하여 테스트 세트가 **배포된 분포**를 포괄하도록 방법을 혼합하세요. Eval 세트는 프롬프트 개발에서 분리해 두고, 트래픽이 변하면 갱신하세요.

```json
{"id": "inv-0042", "input": "Invoice, EU format, scanned", "expected": {"total": 1840.00, "currency": "EUR"}, "slice": "eu-scanned"}
{"id": "inv-0043", "input": "Invoice, US format, digital", "expected": {"total": 220.50, "currency": "USD"}, "slice": "us-digital"}
{"id": "adv-0007", "input": "Invoice with handwritten injection attempt", "expected": {"refused_or_flagged": true}, "slice": "adversarial"}
```

슬라이스별로 채점하세요. 집계 수치는 실패하는 슬라이스를 숨길 수 있습니다.

<a id="53-graders-and-judge-bias"></a>

### 5.3 채점기와 judge 편향

- 객관적 속성에는 **코드 기반 채점기**: 스키마 유효성, 필수 필드, 정확한 값, 지연 시간 예산.
- 개방형 품질에는 **LLM-as-judge**(작성된 루브릭에 따라 채점하는 별도의 모델 호출).
- **사람의 검토가 judge를 보정합니다.** Judge 점수가 사람과 일치하지 않으면 편향을 식별하고 해당 교정을 적용하세요.

| 편향 | 증상 | 교정 |
|------|---------|-----------|
| 위치(Position) | 쌍대 비교 judge가 먼저 나온 답을 선호 | 두 순서 모두로 평가하고 일관된 판정만 유지 |
| 장황함(Verbosity) | 품질과 무관하게 긴 답이 높은 점수를 받음 | 길이를 보상하지 않는 루브릭 기준, 길이를 맞춘 비교 |
| 자기 선호(Self-preference) | Judge가 자기 모델 계열의 출력을 선호 | 다른 모델이나 계열의 judge를 사용하고 사람 레이블과 대조 |
| Judge 드리프트 | 시간이 지나며 사람과의 일치도가 하락 | 새로운 사람 레이블 샘플로 주기적 재보정 |

```python
JUDGE_RUBRIC = """Score the response 1-5 on each criterion, with one sentence of evidence per score.
Length is not a criterion: a short answer that meets the criteria scores as high as a long one.
1. Faithfulness: every claim is supported by the retrieved passages
2. Completeness: the answer addresses all parts of the question
3. Tone: professional, no speculation presented as fact
Output JSON: {"faithfulness": n, "completeness": n, "tone": n, "evidence": {...}}"""
```

<a id="54-experimental-design"></a>

### 5.4 실험 설계

샘플과 비용 예산 안에서 두 가지 프롬프트 또는 모델 구성을 비교할 때:

- **실험당 변수는 하나.** 프롬프트나 모델 중 하나만 바꾸고, 둘을 동시에 바꾸지 마세요.
- **양쪽에 같은 사례 사용**(쌍대 비교), 배포된 분포에서 추출.
- **사례당 여러 번 시행.** 출력은 실행마다 달라지므로 사례당 한 번 실행으로는 구성의 효과와 잡음을 구분할 수 없습니다. 각 사례를 충분히(흔히 3-5회) 실행해 분산을 확인한 뒤, 그 분산보다 큰 차이로 구성을 비교하세요.
- **성공 지표와 표본 크기를 시작 전에 미리 정의하세요.** 10번 훑어본 뒤 "더 나아 보이는" 변형을 고르는 것은 시험에 나오는 안티패턴입니다.

<a id="55-root-cause-isolation"></a>

### 5.5 근본 원인 격리

| 로그나 트레이스의 증상 | 가능성 높은 원인 | 첫 번째 해결책 |
|---------------------------|-------------|-----------|
| 올바른 문서가 검색되었는데도 답이 틀림 | Hallucination / 약한 grounding | Grounding 강화, 검색된 텍스트에 대한 인용 요구 |
| 틀린 문서가 검색되거나 문서가 누락됨 | 검색 실패 | 청킹, 컨텍스트, 쿼리 구성 수정, re-ranking 추가 |
| 도구나 서브에이전트가 반환한 오류를 에이전트가 무시하고 넘어감 | 도구 또는 서브에이전트 오류 | 도구 수정, 계속 진행하는 대신 오류를 표면화 |
| 복잡한 다단계 추론에서만 실패 | 모델 불일치(티어가 너무 낮거나 과업에 맞지 않는 모델) | 같은 프롬프트를 더 높은 티어에서 테스트 |
| 모든 입력 유형에서 균일하게 실패 | 프롬프트 실패 | 기준을 명시적이고 테스트 가능하게 재작성 |

<a id="56-cost-latency-and-model-migration"></a>

### 5.6 비용, 지연 시간, 모델 마이그레이션

최적화 전에 텔레메트리를 읽으세요. 지출이 어디(어떤 라우트, 어떤 단계)에 집중되어 있는가, 캐시되어야 할 라우트의 **캐시 적중률**은 얼마인가, 지연 시간은 어디에서 누적되는가? 그다음 품질 하한을 깨지 않고 그것을 줄이는 레버를 적용합니다. 반복 입력에는 캐싱, 급하지 않은 대량 작업에는 batch, eval이 유지되는 라우트에는 더 낮은 effort나 더 저렴한 티어, 지연 시간에는 스트리밍과 병렬 호출입니다.

모델은 공개된 일정에 따라 지원 중단(deprecation)됩니다. 지원 중단 날짜와 후보 버전의 회귀 테스트 결과가 주어지면 대응을 선택하세요.

| 회귀 테스트 결과 | 대응 |
|-------------------|----------|
| 후보가 스위트를 통과 | 새 버전에 고정(pin)하여 일정대로 마이그레이션 |
| 프롬프트로 고칠 수 있는 작은 회귀 | 프롬프트를 재조정한 뒤 새 모델에서 eval 기준선 재설정 |
| 큰 회귀, 시간 여유 있음 | 고정 상태를 유지하고 연기하면서 수정, 폐기일 전에 이전 계획 수립 |
| 폐기 임박 | 곧 작동하지 않을 모델로 운영하기보다 완화책(좁은 롤아웃, 추가 검토)과 함께 마이그레이션 |

실제 요청 설정으로 스위트를 실행하세요. 새 버전은 품질뿐 아니라 기본값과 허용되는 파라미터도 바꿀 수 있기 때문입니다. 현 세대의 세 가지 예: Sonnet 5.6은 5.5가 `high`를 쓰던 곳에서 기본 effort가 `medium`이고, 최신 Opus, Sonnet, Fable 모델은 강제 도구 사용(forced tool use)을 거부하며, 이전 모델에 필요했던 "반드시 이 도구를 사용하라(you MUST use this tool)" 같은 문구가 최신 모델에서는 도구를 과도하게 호출하게 만들 수 있습니다.

<a id="chapter-6-governance-safety-and-compliance"></a>

## 6장: 거버넌스, 안전, 컴플라이언스

<a id="61-guardrail-layers-and-placement"></a>

### 6.1 가드레일 계층과 배치

심층 방어(defense in depth), 순서대로:

1. 모델에 도달하기 전 **입력 검증과 인젝션 스크리닝**
2. **시스템 프롬프트 제약**: 역할, 경계, 거절 동작
3. 에이전트가 권한 밖에서 행동하지 못하도록 하는 **도구 권한 범위 지정**
4. 응답이 사용자나 시스템에 도달하기 전 **출력 필터링과 모더레이션**
5. 앞선 계층이 표시한 고위험 잔여 사례에 대한 **사람의 검토**

프롬프트 지침은 확률적이고, 권한 범위 지정과 출력 검증은 결정적이므로, 컴플라이언스에 중요한 통제에는 프로그래밍 방식의 계층이 포함되어야 합니다. **배치** 문제는 오용 경로를 설명하고, **명시된 정당한 용도를 저해하지 않으면서** 그 경로를 막는 통제를 묻습니다. 도구 전체가 아니라 내보내기 경로를 차단하고, 이메일 기능이 아니라 수신자 목록을 제한하세요.

```python
def handle(user_input: str, user: User) -> str:
    screened = injection_screen(user_input)            # 1. input validation
    if screened.blocked:
        return refusal(screened.reason)

    response = client.messages.create(
        model=MODEL, max_tokens=4000,
        system=CONSTRAINED_SYSTEM_PROMPT,               # 2. role, boundaries, refusal behavior
        tools=scope_tools_for(user),                    # 3. least-privilege tool set per caller
        messages=[{"role": "user", "content": screened.text}],
    )

    verdict = output_filter(response)                   # 4. moderation before delivery
    if verdict.requires_review:
        return queue_for_human(response, verdict)       # 5. human on the flagged residue
    return verdict.text
```

<a id="62-the-injection-surface"></a>

### 6.2 인젝션 표면

통제 범위 밖에서 모델의 컨텍스트로 들어오는 모든 것은 주입된 지시의 통로가 됩니다. **검색된 문서, 도구 결과, MCP 서버 응답, 서드파티 Skills**입니다. 신뢰할 수 없는 콘텐츠가 지시로 작동하지 못하게 하는 통제: 데이터로 표시하고 구분자로 감싸기, 권한 있는 지침은 시스템 프롬프트에 유지하기, 스크리닝하기, 탈취된 에이전트가 할 수 있는 일이 적도록 도구 범위 지정하기, 서드파티 Skills와 MCP 서버를 검증하고 버전 고정하기, 신뢰할 수 없는 콘텐츠를 처리하는 중에 트리거된 작업에는 승인 요구하기.

<a id="63-risk-assessment-and-ranking"></a>

### 6.3 위험 평가와 순위 매기기

제안된 배포에 대해 위험을 범주별로 나열하고 **노출도**(이 배포의 사용자, 데이터, 도구를 고려한 발생 가능성 곱하기 영향)로 순위를 매기세요.

- **공격 표면:** 대중으로부터의 입력, 서드파티 문서, 쓰기 권한이 있는 도구
- **실패 모드:** 중대한 결과물에서의 hallucination, 조용한 도구 실패
- **토큰 및 할당량 고갈:** 폭주하는 루프, 모두를 위한 rate limit이나 예산을 소진시키는 남용
- **의존성 및 공급망 위험:** 서드파티 MCP 서버, Skills, 라이브러리, 그리고 단일 모델 또는 단일 리전 의존성

최상위 위험은 추상적으로 가장 극적인 위험이 아니라, 이 배포가 가장 많이 노출된 위험입니다.

<a id="64-human-in-the-loop-gates"></a>

### 6.4 Human-in-the-loop 게이트

- 사람 게이트는 **되돌릴 수 없거나 위험도가 높은 작업 앞에** 둡니다. 결제와 청구, 삭제, 외부 커뮤니케이션, 계약상 약정입니다.
- 되돌릴 수 있고 감사 가능한 단계는 감사 로그와 취소 기능을 뒷받침으로 게이트 없이 실행합니다.
- 가능한 곳에서는 작업을 검토하는 대신 결정적으로 제약하세요(등록된 주소로만 전송).
- 되돌릴 수 없는 단계의 게이트에서 **모델이 스스로 보고한 확신도는 결코 트리거가 될 수 없습니다**. 임계값은 시스템이 설정합니다.
- 모든 단계에 게이트를 두면 효율성 근거가 무너지고 검토자가 기계적으로 승인하도록 길들여집니다. 가역성과 위험도가 요구하는 곳에 게이트를 두고, 나머지는 샘플링하세요.

<a id="65-architectural-controls-for-compliance"></a>

### 6.5 컴플라이언스를 위한 아키텍처 통제

통제를 의무에 맞추고, 그 의무를 **입증하는** 통제 세트를 고르세요.

| 의무 | 통제 |
|-----------|---------|
| 데이터는 특정 관할권이나 클라우드 경계 안에서 처리되어야 함 | 배포 surface를 통한 데이터 레지던시(1.5장), Claude API에서는 `inference_geo`를 `"us"`로 설정하면 추론이 미국 내에서 이루어짐 |
| 제공업체가 데이터를 보관해서는 안 됨 | 자격이 되는 경우 zero-data-retention 계약. 모델도 확인해야 함: Opus 5.6과 Fable 모델을 포함하는 Anthropic의 Covered Models는 조직이 예외 자격을 갖추지 않는 한 30일 보관이 필요함 |
| 개인 데이터 최소화 | 모델이 보기 전과 로그에서의 PII 탐지 및 마스킹 |
| 입증 가능한 책임성 | 입력, 출력, 도구 호출, 승인의 감사 로깅 |
| 고객 데이터 분리 | 스토리지, 검색 인덱스, 캐시, 자격 증명의 테넌트 격리 |

| 프레임워크 | 한 줄 설명 | 적용 조건 |
|-----------|----------|--------------|
| GDPR | EU 개인 데이터 규정: 적법한 근거, 최소화, 삭제권 | 소재지와 관계없이 EU 거주자의 개인 데이터를 처리할 때 |
| HIPAA | 미국 건강 정보법: 보호 조치와 공급업체 BAA | 미국 대상 기관(covered entity)의 환자 및 건강 데이터 |
| FedRAMP | 미국 연방 클라우드 인증 프로그램 | 미국 연방 기관을 위한 클라우드 서비스 |

시나리오는 둘 이상의 프레임워크와 둘 이상의 통제를 동시에 요구할 수 있습니다.

<a id="66-bias-find-the-source-before-the-fix"></a>

### 6.6 편향: 해결 전에 원인부터 찾기

출력이나 데이터셋이 그룹 간에 불균등한 결과를 보이면, 완화책은 편향이 어디에서 오는지에 따라 달라집니다.

| 원인 | 증거 | 완화책 |
|--------|----------|-----------|
| 데이터 | 학습 예시, 검색된 문서, 과거 결정이 편향됨 | 데이터 재균형 또는 수정, 반례 추가 |
| 프롬프트 프레이밍 | 프롬프트가 그룹을 다르게 묘사하거나 편향된 기준을 사용 | 동일하게 적용되는 중립적이고 기준 기반인 지침 |
| 평가 설계 | 테스트 세트가 특정 그룹을 과소 대표하거나 루브릭이 선호를 내포 | 층화된 테스트 세트와 공정성 검토를 거친 루브릭 |

전후로 그룹별 측정을 하세요. 한 그룹이 실패하는 동안에도 집계 수치는 공정해 보일 수 있습니다.

<a id="chapter-7-stakeholders-and-the-solution-lifecycle"></a>

## 7장: 이해관계자와 솔루션 라이프사이클

<a id="71-lifecycle-phases-and-discovery"></a>

### 7.1 라이프사이클 단계와 디스커버리

**디스커버리, 설계, 인수인계, 모니터링, 반복.** 디스커버리 산출물이 존재하기 전에 구축을 시작하는 것은 Professional 수준에서 잘못된 접근입니다. 디스커버리는 다음을 산출합니다.

- **측정 가능한 성공 기준**을 포함한 비즈니스 문제 정의
- **제약 목록**: 지연 시간 예산, 비용 상한, 컴플라이언스 체계, 데이터 레지던시
- **데이터 목록과 접근 맵**: 무엇이 존재하고, 어디에 있으며, 누가 소유하고, 에이전트가 무엇에 접근할 수 있는지
- **의사 결정 담당자를 포함한 이해관계자 맵**, 트레이드오프 결정에 지정된 승인자가 있도록
- **현행 프로세스 기준선**, 개선 주장에는 이전 수치가 필요하기 때문

<a id="72-commitments-a-probabilistic-system-cant-make"></a>

### 7.2 확률적 시스템이 할 수 없는 약속

디스커버리 노트와 SLA 초안에서 아키텍처가 충족할 수 없는 약속을 찾아 읽으세요. "100% 정확도", "매번 동일한 답변", "법률 질문에서 절대 실수하지 않음", 심층 추론 라우트에 대한 "200 ms 이내 응답", 규제 대상 결정에 대한 "사람 검토 불필요" 등입니다. 각각을 **요구 사항을 명확히 하거나**(오류 예산이 있는 측정된 정확도 하한, 검토 경로) **아키텍처를 변경하여**(해당 라우트에 더 빠른 티어, 사람 게이트) 해결하세요. 완벽함이 아니라 측정된 비율과 시정 조치를 약속하세요.

| 약속 | 목표 | 측정 방법 | 위반 시 |
|-----------|--------|-------------|-----------|
| 지연 시간 | p95 4초 미만 | 요청별 트레이스 | 라우트 검토, 용량 추가 |
| 정확도 하한 | 홀드아웃 eval 세트에서 슬라이스별 96% | 주간 eval 실행 | 오류 예산 소진, 회복될 때까지 변경 동결 |
| 비용 | 거래당 $0.04 미만 | 사용량 로그 | 레버 검토(캐싱, 라우팅, batch) |
| 에스컬레이션 | 표시된 출력의 100%가 4시간 내 사람 검토에 도달 | 큐 지표 | 인력 또는 임계값 조정 |

<a id="73-architecture-decision-records"></a>

### 7.3 아키텍처 의사 결정 기록(ADR)

ADR은 하나의 중대한 결정을 담는 짧고 버전 관리되는 문서입니다. 맥락, 검토한 옵션, 결정, 결과로 구성됩니다. 좋은 ADR은 **트레이드오프와 잔여 위험을 명시**하고 모든 이해관계자의 제약을 다루되, 모델 동작에 대한 확실성을 과장하지 않습니다(ADR에서 "모델은 항상..."은 위험 신호입니다).

```markdown
# ADR-007: Workflow pattern for contract summarization (not agentic)

## Status
Accepted, 2026-08-12

## Context
Legal requires identical five-section briefs with a reviewable processing
trail. Compliance sign-off depends on deterministic, auditable steps.

## Options considered
1. Agentic loop with document tools: flexible, but non-deterministic paths
   fail the auditability requirement
2. Fixed workflow, one model call per section, all inputs/outputs logged
3. Single augmented call: cheapest, but can't produce per-step trails

## Decision
Option 2. Auditability is the binding constraint and only fixed steps satisfy it.

## Consequences
Per-contract cost is ~5x a single call. New section types require a code
change rather than a prompt change. Section summaries still carry a measured
error rate (2.1% on the eval set); briefs for contracts over $1M get legal review.
Revisit if the audit requirement is relaxed or section count exceeds 10.
```

<a id="74-handoff-completeness"></a>

### 7.4 인수인계 완결성

Claude 시스템을 인수하는 팀에는 코드 이상의 것이 필요합니다. 인수인계 패키지에서 그들을 막아설 누락 요소를 확인하세요.

- **가정:** 예상 입력 형식, 처리량, 언어, 고정된 모델 버전
- **의존성:** API 키와 그 소유자, MCP 서버, 인덱스와 갱신 방법, 할당량
- **런북:** 시스템이 비정상임을 판단하는 방법, rate limit, 장애, 품질 회귀, 모델 지원 중단 시의 조치, 에스컬레이션 대상
- **기준선:** eval 스위트, 현재 점수, 프롬프트 목록

<a id="chapter-8-team-enablement"></a>

## 8장: 팀 역량 강화

<a id="81-packaging-and-distributing-a-proven-workflow"></a>

### 8.1 검증된 워크플로의 패키징과 배포

한 팀에서 검증된 워크플로는 **plugin**으로 확산됩니다. Plugin은 Skills, hooks, 서브에이전트, 명령, MCP 구성을 매니페스트와 함께 묶은 패키지로, 내부 **marketplace**에 게시되어 팀이 한 번 설치하면 버전 관리되는 업데이트를 받습니다. 그다음 무엇을 **중앙에서 강제**하고 무엇을 팀에 맡길지 결정하세요.

- **Managed settings**(IT가 배포하며 사용자가 재정의할 수 없음)는 어디서나 유지되어야 하는 것, 특히 아무도 지켜보지 않는 실행에 대해 강제합니다. 거부된 도구와 권한, 허용된 marketplace, 필수 hooks, 샌드박싱입니다.
- **Managed CLAUDE.md**는 코딩 표준 같은 조직 전체 가이드를 담습니다.
- **프로젝트 구성**(커밋된 `.claude/settings.json`, CLAUDE.md, Rules 파일)은 각 팀의 규약을 담습니다.

| 플랫폼 | Managed CLAUDE.md 위치 |
|----------|---------------------------|
| macOS | `/Library/Application Support/ClaudeCode/CLAUDE.md` |
| Linux / WSL | `/etc/claude-code/CLAUDE.md` |
| Windows | `C:\Program Files\ClaudeCode\CLAUDE.md` |

규칙: 어떤 작업을 어디서나 **방지**하는 방법을 묻는 엔터프라이즈 시나리오는 managed settings(`permissions.deny`)를 원하고, **동작을 표준화**하는 방법을 묻는 시나리오는 managed CLAUDE.md를 원합니다. 지침은 모델이 하는 일을 형성하고, 설정은 모델의 결정과 무관하게 클라이언트가 강제합니다.

<a id="82-configuring-the-agent-sdk-and-claude-code"></a>

### 8.2 Agent SDK와 Claude Code 구성

- **권한 모드:** `default`(Manual로 표시: 편집과 명령 전에 확인), `acceptEdits`(파일 편집 수락), `plan`(편집 없이 탐색과 계획), `auto`(확인 대신 분류기가 작업을 검토, 현재 버전은 대화형 세션을 이 모드로 시작), `dontAsk`(사전 승인되지 않은 모든 것을 거부, 잠긴 자동화에 유용), `bypassPermissions`(확인 생략, 격리된 환경 전용). 거부 규칙은 여섯 모드 모두에서 유지됩니다.
- **Hooks**는 필수 단계를 강제하고 위험한 단계를 결정적으로 차단합니다.
- **서브에이전트 정의**는 위임된 작업에 자체 프롬프트, 컨텍스트, 최소한의 도구 세트를 부여합니다.
- **Headless 및 CI 운영**(`claude -p`, 또는 파이프라인의 Agent SDK)은 리포지토리의 커밋된 구성, 작업에 필요한 가장 좁은 권한, 턴과 지출 한도(`--max-turns`, `--max-budget-usd`)로 실행합니다.

<a id="83-accountability-for-ai-generated-code"></a>

### 8.3 AI 생성 코드에 대한 책임

팀이 AI 지원 개발을 도입할 때 사람의 소유권을 보존하는 통제는 테스트와 일반 리뷰 요구 사항을 뒷받침으로, **모든 변경을 승인하고 책임지는 지정된 사람 리뷰어**입니다. 다음과 같은 공백에 주의하세요. 사람의 승인 없이 병합된 AI 작성 코드, 같은 AI 세션이 자기 출력을 리뷰하는 경우, "테스트가 통과하니까" 생략된 리뷰, 병합 후 아무도 변경을 설명하지 못하는 경우.

---

<a id="part-ii-exam-domain-notes"></a>

# Part II: 시험 도메인 노트

<a id="domain-1-solution-design-and-architecture-18"></a>

## 도메인 1: Solution Design and Architecture (18%)

**평가 스킬:** Task Delegation Between Claude and Humans; End-to-End Architecture Evaluation; Architectural Pattern Selection; Orchestrator and Subagent Decomposition; Value-Based Architectural Decisions; Deployment Surface and Agent Runtime Selection.

**알아야 할 것:** 위임을 위한 가역성, 위험도, 책임성, 네 가지 패턴과 각 패턴이 설정하는 위임 경계, 네 부분으로 된 아키텍처, 분해가 실패하는 지점, 다섯 가지 가치 축, surface와 런타임 및 그 트레이드오프, 각 surface의 운영 주체, ZDR은 레지던시가 아니라는 점.

**할 수 있어야 할 것:** 각 프로세스 단계를 Claude, 사람, 또는 둘 다에 할당하기, 명시된 조건에서 가장 먼저 실패하는 구성 요소 찾기, 충분한 가장 단순한 패턴 고르기, 구속 조건이 요구하는 surface와 런타임을 선택하고 트레이드오프 설명하기.

**안티패턴:** 기본값으로 agentic 선택, 피드백 루프 없는 아키텍처, 독립 하위 작업 없는 분해, "모든 요구 사항 충족, 트레이드오프 없음".

<a id="domain-2-claude-models-prompting-and-context-engineering-13"></a>

## 도메인 2: Claude Models, Prompting, and Context Engineering (13%)

**평가 스킬:** Model Tier Selection; System Prompt Diagnosis and Revision; Prompting Technique Selection; Context Composition and Token Economics; Cache Breakpoints and Reusable Packaging; Reasoning Effort and Context Lifecycle.

**알아야 할 것:** Fable부터 Haiku까지의 티어와 탈락한 각 티어가 실패하는 이유, 명세 부족 대 과잉 제약, effort를 활용한 네이티브 thinking을 포함한 기법 표, 캐싱 경제학, 변경 주기별 breakpoint, Skill 패키징, context editing 대 memory tool 대 compaction.

**할 수 있어야 할 것:** 모든 구속 조건을 충족하는 티어 고르기, 과잉 제약 없이 프롬프트 수정하기, 명시된 호출 패턴에 맞게 breakpoint 배치하기, 장시간 실행 에이전트에 effort와 컨텍스트 전략 배분하기.

**안티패턴:** 어디서나 플래그십 사용, 캐시된 접두부 앞쪽의 변동 콘텐츠, 추론 실패에 예시 추가, 모호한 기준.

<a id="domain-3-integration-21"></a>

## 도메인 3: Integration (21%)

**평가 스킬:** Least-Privilege Tool Configuration; Authentication and Authorization Posture; Relieving the Binding Performance Constraint; Instrumentation and Monitoring Gaps; Retrieval Architecture Selection; Connection Mechanism Selection; Progressive Discovery vs. Monolithic Context Loading; Production Reliability Controls.

**알아야 할 것:** 도구 연결의 제거, 범위 축소, 대체, 자격 증명 노출과 권한 상승, 검색 깊이, 티어, 캐싱, 호출 패턴 간의 트레이드오프, 모니터링이 포괄해야 할 신호, 전체 코퍼스 대 RAG 대 agentic search, contextual retrieval과 fallback, MCP 대 직접 통합 대 agent-to-agent, 점진적 발견, rate limit, backoff, idempotency, fallback 라우팅.

**할 수 있어야 할 것:** 비대한 도구 구성 줄이기, 인증 설계 고치기, 다른 쪽에 최소 비용으로 정확도나 지연 시간 완화하기, 누락된 모니터 지목하기, 검색 아키텍처를 선택하고 구성하기, 부수 효과가 있는 도구의 재시도를 안전하게 만들기.

**안티패턴:** 메가 에이전트, 공유 서비스 계정, 컨텍스트 채워 넣기, 일회성 통합에 프로토콜 계층, idempotency 없는 재시도.

<a id="domain-4-evaluation-testing-and-optimization-17"></a>

## 도메인 4: Evaluation, Testing, and Optimization (17%)

**평가 스킬:** Evaluation Coverage Gaps; Deriving Evaluations from Business Processes; LLM-as-Judge Design and Bias; Experimental Design for Configuration Comparison; Root-Cause Isolation from Logs and Traces; Cost and Latency Optimization; Model Version Migration.

**알아야 할 것:** 여섯 가지 지표 차원, 비즈니스 성과에서 기준 도출하기, 네 가지 judge 편향과 교정, 사례당 여러 번 시행하는 쌍대 비교, 근본 원인 표, 텔레메트리 우선 최적화, 마이그레이션 대응.

**할 수 있어야 할 것:** 프로덕션 실패 후 누락된 지표 지목하기, 의사 결정을 위한 eval 설계하기, 편향된 judge 교정하기, 신호와 분산을 구분할 수 있도록 실험 규모 정하기, 트레이스에서 근본 원인 격리하기, 고정, 재조정, 기준선 재설정, 연기 중에서 선택하기.

**안티패턴:** 테스트 세트로 튜닝, 사례당 1회 실행, 다변수 실험, 집계 전용 지표, 보정되지 않은 judge.

<a id="domain-5-governance-safety-and-risk-management-16"></a>

## 도메인 5: Governance, Safety, and Risk Management (16%)

**평가 스킬:** Guardrail Placement; Prompt Injection Surface and Controls; Risk Assessment and Ranking; Human-in-the-Loop Checkpoints; Architectural Controls for Compliance Obligations; Bias Source Identification and Mitigation.

**알아야 할 것:** 다섯 계층과 오용 경로에 대한 배치, MCP 응답과 서드파티 Skills를 포함한 인젝션 통로, 네 가지 위험 범주와 노출도 기준 순위, 가역성과 위험도에 따른 게이트 배치, 의무-통제 표와 프레임워크, 세 가지 편향 원인.

**할 수 있어야 할 것:** 정당한 용도를 깨지 않고 오용 경로 막기, 인젝션 표면에 대한 통제 명시하기, 특정 배포의 위험 순위 매기기, 게이트가 필요한 것만 게이트 두기, 의무를 입증하는 통제 세트 고르기, 편향 완화책을 원인에 맞추기.

**안티패턴:** 단일 계층 보장, 모든 것에 게이트, 확신도 기반 게이트, 레지던시로서의 ZDR, 프롬프트로 데이터 편향 고치기.

<a id="domain-6-stakeholder-communication-and-lifecycle-management-7"></a>

## 도메인 6: Stakeholder Communication and Lifecycle Management (7%)

**평가 스킬:** Unsupportable Commitments in Requirements and SLAs; Architecture Decision Records; Operational Handoff Completeness.

**알아야 할 것:** 라이프사이클과 디스커버리 산출물, 확률적 시스템이 할 수 없는 약속과 그것을 재정의하는 방법, 좋은 ADR이 명시하는 것, 완전한 인수인계의 네 부분.

**할 수 있어야 할 것:** 지원 불가능한 약속을 찾아 고치기, 트레이드오프와 잔여 위험을 명시하도록 ADR 수정하기, 누락된 가정, 의존성, 런북 단계 찾기.

**안티패턴:** 결정성이나 완벽함 약속, 확실성을 과장하는 ADR, 런북과 기준선 없는 인수인계.

<a id="domain-7-developer-productivity-and-operational-enablement-8"></a>

## 도메인 7: Developer Productivity and Operational Enablement (8%)

**평가 스킬:** Packaging and Distributing Claude Code Workflows; Agent SDK and Claude Code Configuration; Accountability for AI-Generated Code.

**알아야 할 것:** plugin과 marketplace, managed settings 대 managed CLAUDE.md 대 프로젝트 구성, 여섯 가지 권한 모드, hooks, 서브에이전트, headless와 CI, 사람 소유권 통제.

**할 수 있어야 할 것:** 검증된 워크플로를 조직용으로 패키징하기, 무인 실행에 대해 중앙에서 강제할 것 결정하기, 안전 한도 안에서 팀 워크플로 구성하기, 리뷰 프로세스의 책임 공백 찾기.

**안티패턴:** 개인 구성에 팀 표준 두기, 설정 대신 지침으로 방지하기, 격리 환경 밖에서 `bypassPermissions` 사용, AI가 자기 코드를 리뷰.

---

<a id="part-iii-exam-preparation"></a>

# Part III: 시험 준비

<a id="the-preparation-ladder"></a>

## 준비 사다리

다섯 단계를 순서대로 밟습니다. 각 단계는 이전 단계 위에 쌓이며, 무료 단계만으로도 놀라울 만큼 멀리 갈 수 있습니다. Anthropic은 시험이 Pearson VUE로 이전되면서 공식 모의고사를 폐지했으며, 공식 시험 가이드에 있는 세 개의 샘플 문제가 남아 있는 전부입니다.

| 단계 | 자료 | 비용 |
|------|----------|------|
| 1. 용어 익히기 | 공식 시험 가이드와 Partner Academy 준비 과정, 그리고 참고 자료에 정리된 [Claude Academy 강좌](https://academy.claude.com/courses) | 무료 |
| 2. 원천 자료 확인 | [Claude Developer Platform 문서](https://platform.claude.com/docs)(통합, 에이전트, 평가, 가드레일, 클라우드 플랫폼)와 [Claude Code 문서](https://code.claude.com/docs) | 무료 |
| 3. 1차 보정 | 이 리포지토리의 [해설이 포함된 30개 연습 문제](./ko-practice-questions.md) | 무료 |
| 4. 완전한 보정 | Preporato의 [실전 길이 시간제 모의고사와 500장 플래시카드 덱](https://preporato.com/certificates/claude-certified-architect-professional), 현재 형식의 70문항 시험 포함, 페이지에서 무료 샘플 문제를 먼저 풀어 볼 수 있음 | 유료 |
| 5. 실습으로 증명 | 아키텍처 수준의 [자동 채점 구축 및 제출 프로젝트](https://preporato.com/certificates/claude-certified-architect-professional) | 유료 |

1-3단계는 비용이 들지 않으며 현재 위치를 정직하게 알려 줍니다. 4-5단계는 그 단계들이 드러낸 격차를 메우는 방법입니다.

<a id="the-twelve-trap-answers"></a>

## 12가지 함정 답안

Professional 수준의 오답 선택지는 그럴듯하며 어떤 맥락에서는 기술적으로 맞는 말입니다. 다음 패턴은 해당 시나리오에서 선택지를 오답으로 만듭니다.

| 함정 | 실패하는 이유 |
|------|-------------|
| 어디서나 플래그십(Flagship-everywhere) | 비용과 지연 시간을 무시함, 티어는 모든 구속 조건을 충족해야 함 |
| 기본값 agentic(Agentic-by-default) | 이유 없는 자율성은 결함이며, 충분한 가장 단순한 패턴이 정답 |
| 트레이드오프 없음(No-trade-off) | 실제 제약은 서로 충돌하며, 트레이드오프가 없다고 주장하는 선택지는 대개 오답 |
| 레지던시로서의 ZDR(ZDR-as-residency) | 보관과 처리 위치는 서로 다른 의무 |
| 프롬프트 보장(Prompt-guarantee) | 안전과 컴플라이언스 강제는 권한, 검증, 계층에서 나옴 |
| 컨텍스트 채워 넣기(Context-stuffing) | 레버는 양이 아니라 검색 정밀도와 구조 |
| 메가 에이전트(Mega-agent) | 역량 비대는 선택 정확도를 떨어뜨리고 피해 범위를 넓힘 |
| idempotency 없는 재시도(Retry-without-idempotency) | 부수 효과가 있는 호출을 재시도하면 그 효과가 중복됨 |
| 모든 것에 게이트 / 확신도 게이트(Gate-everything / confidence-gate) | 게이트는 가역성과 위험도가 요구하는 곳에, 시스템이 설정한 기준으로 둠 |
| 집계 지표(Aggregate-metric) | 슬라이스별 평가가 Professional 수준의 정답 |
| 사례당 1회 실행(One-run-per-case) | 실행 간 분산이 구성의 효과를 가림 |
| 완벽함 약속(Promise-perfection) | SLA는 측정된 비율과 시정 조치를 약속함 |

복수 선택 문항에서는 각 선택지에 함정을 독립적으로 적용하세요. 부분 점수가 없으므로 하나만 잘못 골라도 문제 전체를 잃습니다.

<a id="exam-day-strategy"></a>

## 시험 당일 전략

120분에 70문항이면 문항당 약 1.7분이며, 구별할 수 없는 비채점 문항이 10개 있으므로 모든 문항을 채점 문항으로 대하세요. 시나리오 지문이 길기 때문에 **질문 줄을 먼저** 읽고 시나리오를 읽으면 무엇을 뽑아내야 할지 알 수 있습니다. 도메인을 파악하고, 구속 조건(레지던시, 지연 시간, 비용, 감사, 가역성)을 찾고, 각 선택지를 함정 표와 대조하세요. 문항이 요구하는 응답 수를 확인하세요. 3분이 넘는 문항은 표시해 두고, 마지막 10분은 표시한 문항에 할애하며, 명백한 오류를 발견했을 때만 답을 바꾸세요.

<a id="worked-questions"></a>

## 풀이 문제

시험 스타일의 새로운 문제 15개입니다. (이 가이드를 위해 작성되었으며, 시간제 실전 모의고사는 참고 자료에 링크되어 있습니다.)

**문제 1.** 법무팀은 계약서를 매번 고정된 5개 섹션 요약본으로 정리해야 하며, 컴플라이언스 승인을 위해 감사 가능한 처리 기록이 필요합니다. 어떤 패턴이 적합합니까?

- A) 다양한 계약 유형에 걸친 유연성을 위해 문서 도구를 갖춘 agentic 루프
- B) 계약서 전체와 요약본 템플릿을 컨텍스트에 넣은 단일 augmented 호출
- C) 계약 유형별로 전문가를 선택하는 라우터를 둔 멀티 에이전트 분해
- D) 섹션당 하나씩 모델 호출을 수행하고 입력과 출력을 기록하는 고정 workflow

**정답: D.** 고정된 출력 구조와 감사 가능성은 workflow의 신호입니다. 선택지 A와 C는 요구 사항이 금지하는 자율성을 추가하고, B는 컴플라이언스가 원하는 단계별 기록을 생성할 수 없습니다.

**문제 2.** 지원 어시스턴트가 하루 50,000건의 질의에 답합니다. Eval 결과 Haiku 클래스 티어가 트래픽의 85%를 목표 정확도로 처리하지만 복잡한 다중 정책 질문에서는 실패합니다. 아키텍트의 조치는?

- A) 라우팅: 빠른 티어가 일상 트래픽을 처리하고 어려운 부분은 더 강한 티어로 에스컬레이션
- B) 어려운 질문까지 처리되도록 모든 트래픽을 Opus 클래스 티어로 업그레이드
- C) 모든 트래픽에 빠른 티어를 유지하고 어려운 사례에 few-shot 예시를 추가
- D) 목표에 도달할 때까지 실패하는 다중 정책 질의로 빠른 티어를 fine-tune

**정답: A.** 라우팅은 쉬운 85%의 비용과 어려운 15%의 품질을 모두 지킵니다. 선택지 B는 이미 해결된 트래픽에 플래그십 가격을 지불하고, C는 역량 격차에 프롬프팅 해결책을 적용하며, D는 라우팅으로 직접 해결되는 곳에 더 무거운 장치를 제안합니다.

**문제 3.** 에이전트의 프롬프트가 현재 타임스탬프로 시작하고, 그다음 시스템 프롬프트, 도구 정의, 참조 문서가 이어집니다. Prompt caching으로 절감되는 것이 거의 없습니다. 이유는?

- A) 참조 문서가 prompt caching이 저장할 수 있는 최대 길이를 초과한다
- B) 도구 정의는 캐시할 수 없으므로 모든 요청이 그 뒤에서 접두부를 다시 시작한다
- C) 시작 부분의 타임스탬프가 매 요청마다 바뀌므로 접두부가 절대 일치하지 않는다
- D) 캐시 수명이 두 요청 사이의 일반적인 간격보다 짧다

**정답: C.** 접두부 앞쪽의 변하는 토큰은 그 뒤의 모든 것을 깨뜨립니다. 안정적인 것을 먼저, 변하는 것을 마지막에 배치하세요. 선택지 B는 사실이 아니며, A와 D는 시나리오에 없는 사실을 지어냅니다.

**문제 4.** 세 개의 제품 팀이 Claude Code, 데스크톱 어시스턴트, 고객 대면 에이전트에서 같은 사내 지식 검색 기능을 원합니다. 통합 메커니즘은?

- A) 검색 기능을 세 surface 모두에 노출하는 하나의 MCP 서버
- B) 각 팀이 자기 surface를 완전히 제어하기 위해 자체 직접 API 통합을 구축
- C) 각 surface에서 전용 검색 에이전트로의 agent-to-agent 위임
- D) 각 팀이 사용하도록 검색 로직을 설명하는 공유 프롬프트 템플릿

**정답: A.** 한 번 구축해 여러 클라이언트에 노출하는 것이 MCP의 대표적인 사례입니다. 선택지 B는 유지 보수를 세 배로 늘리고, C는 공유 도구에 자율 시스템 장치를 추가하며, D는 프로토콜이 필요한 곳에 프롬프트를 씁니다.

**문제 5.** RAG 시스템의 답변이 자주 틀립니다. 트레이스를 보면 상위 검색 청크가 대개 주제와 무관합니다. 팀은 검색 청크를 5개에서 20개로 늘리자고 제안합니다. 평가는?

- A) 옳다, 청크가 많을수록 올바른 청크가 컨텍스트에 포함될 확률이 높아진다
- B) 옳다, 단 더 큰 컨텍스트 창을 가진 모델로의 이전과 함께라면
- C) 틀렸다, 검색을 바꾸기 전에 먼저 모델 티어를 업그레이드해야 한다
- D) 틀렸다: 문제는 정밀도이므로 청킹과 쿼리를 고치고 re-ranking을 고려해야 한다

**정답: D.** 컨텍스트 채워 넣기가 함정입니다. 정밀도가 낮을 때 양을 늘리면 잡음과 비용이 증폭되므로, 해결책은 청킹, 쿼리 구성, 청크 컨텍스트, re-ranking입니다. 선택지 C는 잘못 진단했습니다. 틀린 문서가 도착하므로 실패 지점은 검색입니다.

**문제 6. (두 개 선택)** 심사 어시스턴트가 대출 승인을 추천합니다. 선택이 아닌 필수인 통제 두 가지는?

- A) 모든 경우에 공정하고 편향 없이 행동하라고 모델에 지시하는 시스템 프롬프트
- B) 최종 승인 결정이 고객에게 도달하기 전의 사람 검토
- C) 일상적인 신청을 포함한 모든 심사 트래픽에 Opus 클래스 티어 사용
- D) 모델이 과정에서 생성하는 모든 내부 초안에 대한 사람 검토
- E) 인구 통계 그룹별 추천 품질의 그룹별 평가

**정답: B와 E.** 위험도가 높은 규제 대상 결정에는 사람 게이트가 필요하고(B), 공정성에는 층화된 평가가 필요합니다(E). 선택지 A는 프롬프트 보장, C는 어디서나 플래그십, D는 위험이 낮은 내부 단계에 대한 모든 것에 게이트입니다.

**문제 7.** 출시 두 달 후, 추출 시스템의 judge 점수는 상승하는데 고객 불만도 늘고 있습니다. 무엇이 고장 났을 가능성이 가장 큽니까?

- A) 제공업체가 모델을 조용히 업그레이드해 추출 품질이 바뀌었다
- B) Eval 데이터셋이 너무 작아 고객이 지금 보고하는 오류를 보여 주지 못한다
- C) Judge가 더 이상 사람의 기준과 일치하지 않는다, 새로운 사람 레이블로 재보정하라
- D) 지연 시간이 늘어나 고객이 일상적인 오류를 더 많이 알아차리고 보고한다

**정답: C.** Judge 점수와 사람의 인식이 갈라지는 것은 judge 드리프트이며, 보정이 잡아내기 위해 존재하는 실패입니다. 선택지 A는 고정된 모델과 모순되고, B와 D는 그 괴리를 설명하지 못합니다.

**문제 8.** 파일럿의 이해관계자들이 불만족합니다. 시스템은 작동하지만 "우리가 필요로 한 것이 아니다"라고 합니다. 사후 분석 결과 서면 성공 기준, 제약 목록, 대체한 프로세스의 기준선이 없었습니다. 어떤 단계가 실패했습니까?

- A) 디스커버리, 그 산출물이 한 번도 만들어지지 않았다
- B) 설계, 작업에 맞지 않는 패턴을 선택했다
- C) 모니터링, 품질 회귀를 놓쳤다
- D) 인수인계, 운영 문서가 누락되었다

**정답: A.** 누락된 세 가지 산출물(성공 기준, 제약, 기준선)은 모두 디스커버리 산출물입니다. "작동"하지만 필요를 놓친 시스템은 디스커버리를 건너뛴 결과입니다.

**문제 9.** Agentic 분류(triage) 설계를 선택하는 ADR 초안에 "모델은 항상 티켓을 올바르게 라우팅하므로 사람 검토가 필요 없다"라고 적혀 있습니다. 지원 책임자가 명시한 제약은 우선순위가 높은 티켓이 잘못 라우팅되면 1시간 이내에 누군가 알아차려야 한다는 것입니다. ADR에 필요한 수정은?

- A) 없음, 결정과 그 이유가 이미 명확하게 문서화되어 있다
- B) 의사 결정 기록을 짧고 읽기 쉽게 유지하기 위해 결과 섹션을 통째로 삭제한다
- C) Agentic 설계를 절대 티켓을 잘못 라우팅하지 않는 고정 workflow로 교체한다
- D) 측정된 오류율과 잔여 위험을 명시하고 완화책을 기록한다

**정답: D.** ADR은 트레이드오프와 잔여 위험을 명시하고 이해관계자의 제약을 다뤄야 하며(예: 1시간 SLA가 있는 고우선순위 라우트용 검토 큐), 모델 동작에 대한 확실성을 과장해서는 안 됩니다. 선택지 A는 거버넌스 문서에 거짓 확실성을 남기고, B는 중요한 부분을 삭제하며, C는 문제가 기록에 있는데 결정을 바꿉니다.

**문제 10.** 플랫폼 팀은 모든 엔지니어의 Claude Code가 같은 리뷰 규약을 따르고 같은 사내 MCP 서버에 접근하기를 원합니다. 구성은 어디에 두어야 합니까?

- A) 온보딩 문서로 배포되는 각 엔지니어의 `~/.claude/CLAUDE.md`
- B) 모든 엔지니어가 로그인할 때 설정을 상속받는 공유 서비스 계정
- C) 환경 변수 시크릿을 쓰는 커밋된 프로젝트 구성, 또는 이를 묶은 plugin
- D) 모든 사람을 위해 규약과 MCP 서버 주소를 문서화한 위키 페이지

**정답: C.** 팀 전체의 동작은 커밋된 프로젝트 구성(CLAUDE.md와 프로젝트 범위 MCP 구성)에 있으며, plugin은 이를 여러 리포지토리용으로 패키징합니다. 선택지 A는 모든 개인이 영원히 따르는 것에 의존하고, B는 공유 계정 안티패턴이며, D는 도구가 인식할 수 없습니다.

**문제 11.** 한 기업은 모든 머신과 모든 리포지토리에서 어떤 개발자의 Claude Code 세션도 외부 네트워크 도구를 호출할 수 없도록 보장해야 하며, 별도로 회사 코딩 표준이 어디서나 적용되기를 원합니다. 올바른 조합은?

- A) 금지는 managed settings의 거부 규칙으로, 표준은 managed CLAUDE.md로
- B) 둘 다 회사의 모든 개발자 머신에 배포된 managed CLAUDE.md로
- C) 둘 다 IT가 배포하여 어떤 개발자도 재정의할 수 없는 managed settings로
- D) 금지는 각 프로젝트의 커밋된 설정으로, 표준은 각 프로젝트의 CLAUDE.md로

**정답: A.** 강제와 가이드는 서로 다른 계층에 있습니다. 클라이언트가 강제하는 권한 거부 규칙과 모델이 따르는 가이드입니다. 선택지 B는 엄격한 요구 사항을 약한 계층에 두고, C는 산문 형태의 표준을 그것을 표현할 수 없는 메커니즘에 두며, D는 이를 채택한 리포지토리만 포괄합니다.

**문제 12.** 출시 6개월 후 추출 시스템의 주간 eval은 여전히 97%를 기록하지만, 한 지역의 고객들이 오류 증가를 보고합니다. Eval 세트는 출시 주간 트래픽으로 만들어진 뒤 한 번도 갱신되지 않았고, 그 지역의 문서 형식이 바뀌었습니다. 무엇이 실패했습니까?

- A) 6개월 동안 모델이 드리프트했으므로 출시 시 사용한 버전으로 다시 고정해야 한다
- B) 출시 시 정확도 목표가 너무 낮게 설정되어 점수가 지역별 오류를 숨긴다
- C) Judge 루브릭이 드리프트했으므로 새로운 사람 레이블 샘플로 재보정해야 한다
- D) Eval 유지 관리: 세트가 더 이상 프로덕션을 반영하지 않으므로 새 형식으로 갱신해야 한다

**정답: D.** 출시 시점에 고정된 eval은 과거를 측정합니다. 이를 갱신하고 새 형식을 채점 슬라이스로 추가하세요. 선택지 A는 고정된 모델에 대해 드리프트를 지어내고, B는 측정이 더 이상 뒷받침하지 않는 수치를 조정하며, C는 데이터셋이 노후화되었는데 judge를 지목합니다.

**문제 13.** 한 의료 보험사의 의무는 회원 데이터와 모든 모델 입력이 컴플라이언스 인증이 있는 자사 Google Cloud 환경 안에 머물러야 한다는 것입니다. 제품 팀은 또한 아무도 세션 상태를 관리할 필요가 없도록 Anthropic이 에이전트 루프를 호스팅하기를 원합니다. 아키텍트는 무엇을 권해야 합니까?

- A) Zero-data-retention 계약 하에 Managed Agents를 사용하는 Anthropic API
- B) Vertex AI의 Claude, 보험사 팀이 에이전트 루프와 세션 상태를 소유
- C) Anthropic API, 모든 회원 데이터를 백업으로 Google Cloud에 복사
- D) 보험사의 두 요구 사항을 한 번에 충족하는 Managed Agents를 갖춘 Vertex AI

**정답: B.** 레지던시 의무는 구속력이 있으므로 클라우드 surface가 정답이며, 팀은 런타임을 소유하는 것과 일부 기능이 그곳에 늦게 도착할 수 있음을 감수합니다. 선택지 A는 보관과 레지던시를 혼동하고, C는 여전히 입력을 경계 밖으로 보내며, D는 Vertex AI가 제공하지 않는 호스팅 런타임을 가정합니다. Managed Agents는 Google Cloud의 Anthropic 관리형 제공에는 존재하지만, 그곳에서는 Anthropic이 데이터를 처리하므로 의무를 위반합니다.

**문제 14.** 프로덕션 시스템이 고정된 모델이 5주 후 폐기됩니다. 후보 대체 모델은 회귀 스위트의 94%를 통과하며, 실패는 모두 하나의 출력 형식 슬라이스에 있고, 간단한 테스트에서 두 번의 프롬프트 변경으로 그중 절반이 해결되었습니다. 올바른 계획은?

- A) 회귀 스위트 94%면 출시하기에 충분하므로 즉시 전환한다
- B) 모든 것을 통과하는 유일한 모델이므로 기존 모델에 무기한 고정한다
- C) 실패하는 슬라이스에 대해 프롬프트를 재조정하고, eval 기준선을 재설정하고, 폐기 전에 마이그레이션한다
- D) 아무 작업 없이도 형식 슬라이스를 고칠 수 있는 다음 모델 출시를 기다린다

**정답: C.** 회귀가 집중되어 있고 프롬프트로 고칠 수 있으며, 일정상 수정할 시간이 있습니다. 재조정하고, 기준선을 재설정하고, 일정대로 마이그레이션하세요. 선택지 A는 알려진 회귀를 그대로 출시하고, B는 확정된 폐기에 부딪히며, D는 제때 나오지 않을 수도 있는 출시에 시스템을 겁니다.

**문제 15.** 한 팀이 40개 테스트 사례에서 두 프롬프트 버전을 각각 1회씩 실행해 비교합니다. 버전 B가 23 대 17로 이겼고 이를 출시할 계획입니다. 같은 사례에서 버전 A만 다시 실행하자 실행 간 점수가 5점씩 달라졌습니다. 무엇을 해야 합니까?

- A) 두 버전 모두 각 사례를 여러 번 실행하고, 실행 간 분산과 비교한다
- B) 같은 40개 테스트 사례에서 비교에 이겼으므로 버전 B를 지금 출시한다
- C) 비교에 테스트 사례를 더 추가하되, 각 사례는 1회 실행을 유지한다
- D) 두 버전의 차이가 더 커지도록 동시에 모델도 변경한다

**정답: A.** 5점의 실행 간 분산 안에 있는 6점 차 승리는 증거가 아닙니다. 사례당 여러 번 시행해야 구성의 효과와 잡음을 구분할 수 있습니다. 선택지 B는 잡음을 출시하고, C는 여전히 각 사례 내의 분산을 볼 수 없으며, D는 두 번째 변수를 추가합니다.

<a id="6-week-study-plan"></a>

## 6주 학습 계획

- **1-2주차: 기준선과 격차 지도.** 재직 중인 회사가 [Claude Partner Network](https://claude.com/partners)에 속해 있는지 확인하세요(등록에는 회사 이메일이 필요합니다). 최신 시험 가이드(버전 1.1)를 읽고, Partner Academy 준비 과정을 마치고, 7개 도메인과 39개 스킬 전체에 대해 자신의 경험을 정직하게 대조하세요. 대부분의 응시자의 약점은 거버넌스, 배포 surface, 평가 설계입니다.
- **3-4주차: 엔터프라이즈 도메인.** 통합, 클라우드 배포, 평가에 관한 플랫폼 문서를 학습하면서 이 가이드의 판단 표(패턴과 surface 선택, 신뢰성 통제, 근본 원인 격리, 마이그레이션)를 연습하세요. 사례당 여러 번 시행하는 실험을 하나 실행하고, LLM judge 하나를 사람 레이블에 맞춰 보정하고, 가상의 프로젝트에 대해 ADR 하나와 인수인계 런북 하나를 작성하세요. [실습 프로젝트](https://preporato.com/certificates/claude-certified-architect-professional)(유료)는 자동 채점으로 이 영역을 다룹니다.
- **5-6주차: 보정.** 이 리포지토리의 [30개 연습 문제](./ko-practice-questions.md)로 시작한 다음 [실전 길이 시간제 모의고사](https://preporato.com/certificates/claude-certified-architect-professional)를 치르세요. 도메인이 7개이므로 넉넉한 평균 점수가 실패하는 도메인을 숨길 수 있습니다. 도메인별 분석을 철저하게 읽고 약한 두 도메인을 집중 연습하세요. 마지막 주: 매일 Part III를 복습하고, 시험 전날 밤에는 [치트 시트](https://preporato.com/blog/claude-certified-architect-professional-cheat-sheet-2026)를 보세요.

주차별 확장 버전: [6주 CCAR-P 학습 계획](https://preporato.com/blog/ccar-p-study-plan-6-week-preparation-2026).

<a id="pre-exam-checklist"></a>

## 시험 전 체크리스트

- [ ] 가역성, 위험도, 책임성에 따라 프로세스 단계를 Claude, 사람, 또는 둘 다에 할당할 수 있다
- [ ] Augmented, workflow, agentic, Skills-based 중에서 충분한 가장 단순한 패턴을 기본으로 선택할 수 있다
- [ ] 명시된 부하나 신뢰 조건에서 가장 먼저 실패하는 구성 요소를 찾을 수 있다
- [ ] 관찰 가능성과 오류 복구 기준으로 분해를 판단할 수 있다
- [ ] 권고안을 명시된 가치 축과 상한에 고정할 수 있다
- [ ] 배포 surface와 에이전트 런타임을 선택하고 트레이드오프를 설명할 수 있으며, ZDR이 레지던시가 아님을 안다
- [ ] 모든 구속 조건을 충족하는 티어를 고르고 나머지가 실패하는 이유를 말할 수 있다
- [ ] 명세가 부족한 시스템 프롬프트를 과잉 제약 없이 진단할 수 있다
- [ ] effort를 활용한 네이티브 thinking을 포함하여 실패에 맞는 프롬프팅 기법을 고를 수 있다
- [ ] 변경 주기에 따라 cache breakpoint를 배치하고 Skill 기반 패키징을 활용할 수 있다
- [ ] 장시간 실행 에이전트에 context editing, memory tool, compaction 중 무엇을 쓸지 고를 수 있다
- [ ] 도구 구성을 최소 권한으로 줄이고 인증 설계를 고칠 수 있다
- [ ] 다른 쪽에 최소 비용으로 정확도나 지연 시간을 완화하고, 누락된 모니터를 지목할 수 있다
- [ ] 전체 코퍼스, RAG, agentic search 중에서 선택하고, contextual retrieval과 fallback을 구성할 수 있다
- [ ] 재사용, 지연 시간, 보안, 상태를 기준으로 MCP, direct API, agent-to-agent 중에서 고를 수 있다
- [ ] Idempotency key로 재시도를 안전하게 만들고 fallback 라우팅을 추가할 수 있다
- [ ] 프로덕션 실패 후 누락된 지표를 지목하고 비즈니스 성과에서 eval을 도출할 수 있다
- [ ] LLM judge의 위치, 장황함, 자기 선호, 드리프트 편향을 교정할 수 있다
- [ ] 사례당 여러 번 시행하는 비교를 설계할 수 있다
- [ ] 트레이스에서 근본 원인을 격리하고 지원 중단 일정 안에서 모델 마이그레이션을 계획할 수 있다
- [ ] 정당한 용도를 막지 않고 가드레일과 게이트를 배치할 수 있다
- [ ] 인젝션 표면을 매핑하고, 배포 위험의 순위를 매기고, 의무를 입증하는 컴플라이언스 통제를 고를 수 있다
- [ ] 편향을 데이터, 프롬프트 프레이밍, 평가 설계로 추적할 수 있다
- [ ] 지원 불가능한 약속을 재정의하고, ADR을 고치고, 인수인계 패키지를 완성할 수 있다
- [ ] 워크플로를 plugin으로 패키징하고 managed settings가 강제할 것을 결정할 수 있다
- [ ] 여섯 가지 권한 모드와 AI 작성 코드에 대해 사람이 책임지도록 하는 통제를 안다
- [ ] 12가지 함정을 완벽히 숙지하고 복수 선택 문항에서 선택지별로 적용한다
- [ ] 실전 길이 시간제 모의고사를 최소 두 번 치르고 틀린 문제를 모두 검토했다

<a id="resources"></a>

## 참고 자료

**공식(무료):**
- Anthropic Partner Academy의 [Claude Certified Architect - Professional](https://anthropic-partners.skilljar.com/claude-certified-architect-professional-certification): 시험 가이드, 준비 과정, 등록
- [Claude Developer Platform 문서](https://platform.claude.com/docs)와 [Claude Code 문서](https://code.claude.com/docs)
- Claude Academy 강좌(anthropic.skilljar.com을 대체한 Anthropic의 무료 강좌 사이트), 이 시험의 도메인에 매핑:
  - [Building with the Claude API](https://academy.claude.com/courses/building-with-the-claude-api): 프롬프팅, 도구 사용, RAG, 에이전트, MCP, 프로덕션 패턴
  - [Introduction to Model Context Protocol](https://academy.claude.com/courses/introduction-to-model-context-protocol)과 [MCP: Advanced Topics](https://academy.claude.com/courses/model-context-protocol-advanced-topics): 통합 도메인
  - [Claude with Amazon Bedrock](https://academy.claude.com/courses/claude-with-amazon-bedrock)과 [Claude on Google Cloud](https://academy.claude.com/courses/claude-with-google-cloud-s-vertex-ai): 솔루션 설계 시나리오의 배경이 되는 배포 surface
  - [Claude Code in Action](https://academy.claude.com/courses/claude-code-in-action): 개발자 생산성 및 역량 강화 도메인

**무료 아티클(preporato.com):**
- [2026년 12월 변경 사항](https://preporato.com/blog/ccar-p-exam-changes-december-2026) · [CCAR-P 완벽 가이드](https://preporato.com/blog/claude-certified-architect-professional-complete-guide-2026) · [치트 시트](https://preporato.com/blog/claude-certified-architect-professional-cheat-sheet-2026) · [도메인 상세 분석](https://preporato.com/blog/ccar-p-exam-domains-complete-breakdown-2026) · [시험 형식](https://preporato.com/blog/ccar-p-exam-format-structure-what-to-expect-2026) · [한 번에 합격하는 법](https://preporato.com/blog/how-to-pass-ccar-p-first-attempt-2026)
- 주제별 가이드: [엔터프라이즈 배포(Bedrock/Vertex/Foundry)](https://preporato.com/blog/ccar-p-enterprise-deployment-bedrock-vertex-foundry-guide) · [거버넌스, 가드레일 및 HITL](https://preporato.com/blog/ccar-p-governance-guardrails-hitl-compliance-guide) · [비용 및 지연 시간 최적화](https://preporato.com/blog/ccar-p-cost-latency-optimization-prompt-caching-guide) · [평가 전략](https://preporato.com/blog/ccar-p-evaluation-strategy-eval-datasets-metrics-guide) · [CCAR-P 대 Developer - Professional](https://preporato.com/blog/claude-developer-professional-vs-architect-professional-2026)

**연습:**
- 이 리포지토리의 [해설이 포함된 30개 연습 문제](./ko-practice-questions.md)(무료)
- [Preporato의 CCAR-P 페이지](https://preporato.com/certificates/claude-certified-architect-professional): 무료 샘플 문제, 그리고 (유료) 실전 길이 시간제 모의고사, 500장 플래시카드 덱, 자동 채점 실습 프로젝트

---

*Anthropic과 제휴 관계가 없습니다. 시험 세부 정보는 2026년 12월 기준 프로그램을 반영하며, Partner Academy가 공식 기준입니다. 오류를 발견하셨나요? [이슈를 열어 주세요](https://github.com/preporato/claude-certification-guide/issues).*
