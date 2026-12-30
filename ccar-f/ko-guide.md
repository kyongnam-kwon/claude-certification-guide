<a id="claude-certified-architect---foundations-ccar-f-the-complete-study-guide"></a>

# Claude Certified Architect - Foundations (CCAR-F): 완벽 학습 가이드

Anthropic의 CCAR-F 시험을 위한 종합 준비 가이드입니다. Part I은 시험이 다루는 기술을 주제별로 정리해 설명합니다. Part II는 같은 내용을 복습용으로 시험 도메인별로 다시 정리합니다. Part III는 시험 전략, 풀이가 포함된 예제 문제, 시험 직전 체크리스트를 다룹니다.

[preporato.com](https://preporato.com)에서 관리합니다. 2026년 12월에 공식 시험 가이드(버전 1.2, 2026년 12월), Anthropic의 프로그램 페이지, 최신 Claude API 및 Claude Code 문서와 대조하여 사실 관계를 확인했습니다.

---

<a id="contents"></a>

## 목차

- [소개](#introduction)
- [시험 형식](#exam-format)
- [6가지 프로덕션 시나리오](#the-six-production-scenarios)
- **Part I: 기술**
  - [1장: Claude API와 agentic loop](#chapter-1-the-claude-api-and-the-agentic-loop)
  - [2장: 도구와 tool_use](#chapter-2-tools-and-tool_use)
  - [3장: 멀티 에이전트 오케스트레이션](#chapter-3-multi-agent-orchestration)
  - [4장: Model Context Protocol (MCP)](#chapter-4-model-context-protocol-mcp)
  - [5장: Claude Code](#chapter-5-claude-code)
  - [6장: 프롬프트 엔지니어링과 구조화된 출력](#chapter-6-prompt-engineering-and-structured-output)
  - [7장: 프로덕션 환경의 컨텍스트 관리](#chapter-7-context-management-in-production)
  - [8장: 신뢰성, 에스컬레이션, 복구](#chapter-8-reliability-escalation-and-recovery)
- **Part II: 시험 도메인 노트**
  - [도메인 1: Agentic Architecture & Orchestration (27%)](#domain-1-agentic-architecture--orchestration-27)
  - [도메인 2: Tool Design & MCP Integration (18%)](#domain-2-tool-design--mcp-integration-18)
  - [도메인 3: Claude Code Configuration & Workflows (20%)](#domain-3-claude-code-configuration--workflows-20)
  - [도메인 4: Prompt Engineering & Structured Output (20%)](#domain-4-prompt-engineering--structured-output-20)
  - [도메인 5: Context Management & Reliability (15%)](#domain-5-context-management--reliability-15)
- **Part III: 시험 준비**
  - [준비 사다리](#the-preparation-ladder)
  - [황금률과 다섯 가지 멘탈 모델](#the-golden-rule-and-five-mental-models)
  - [일곱 가지 안티패턴](#the-seven-anti-patterns)
  - [핵심 구분](#critical-distinctions)
  - [시험 당일 전략](#exam-day-strategy)
  - [풀이 예제 문제](#worked-questions)
  - [30일 학습 계획](#30-day-study-plan)
  - [시험 직전 체크리스트](#pre-exam-checklist)
  - [참고 자료](#resources)

---

<a id="introduction"></a>

## 소개

CCAR-F(Claude Certified Architect - Foundations)는 프로덕션급 Claude 시스템을 처음부터 끝까지 구축하는 사람들을 위한 Anthropic의 자격증입니다. 다루는 범위는 agentic 아키텍처, 멀티 에이전트 오케스트레이션, 신뢰성을 위한 프롬프트 및 컨텍스트 엔지니어링, 그리고 에이전트가 의존하는 도구와 MCP 서버입니다. 2026년 3월 12일 프로그램의 첫 시험으로 출시되었으며, 현재는 다섯 개 자격증으로 구성된 프로그램에 속해 있습니다(전체 비교는 [저장소 루트](../ko-README.md) 참고). Anthropic의 현행 시험 가이드(버전 1.2, 2026년 12월)는 시험 코드를 **CCAR-F**로 표기하지만, 이 가이드도 CCAR-F를 사용합니다. 예전 자료에서는 CCA-F로 부릅니다.

버전 1.2는 버전 1.1의 도메인, 비중, 문항 수, 합격 점수를 그대로 유지합니다. 모든 문항을 객관식으로 명시하고, 세 가지 과제에 내용을 추가했습니다: Claude Code의 강제 설정(Section 5.4), 파이프라인 실행을 위한 제한, system prompt 플래그와 `REVIEW.md`(Section 5.8), 그리고 sliding window와 도구 정의의 컨텍스트 비용(Section 7.2)입니다.

이 시험은 프로덕션 판단력을 기준으로 출제됩니다. 문제는 로그, 장애, 제약 조건이 있는 실제 운영 중인 시스템을 묘사하고, 유능한 아키텍트라면 무엇을 할지 묻습니다. 정의 암기는 필요하지만 결코 충분하지 않습니다. 시험은 그럴듯한 두 가지 접근 방식 중 하나를 고르게 하는 문제를 반복해서 내며, 그 차이는 언제나 이 가이드가 명시적으로 가르치는 엔지니어링 원칙에 있습니다.

**응시 대상:** 개별 API 호출 수준을 넘어 이제 그 호출들이 동작하는 시스템을 설계하는 엔지니어와 테크 리드. Anthropic은 응시 전에 Claude 또는 에이전트 시스템을 직접 구축해 본 실무 경험을 권장합니다.

<a id="exam-format"></a>

## 시험 형식

| | |
|---|---|
| 시험 코드 | 공식 가이드(버전 1.2)상 CCAR-F, 예전 이름은 CCA-F |
| 문항 수 | 60 |
| 시험 시간 | 답안 작성 120분, 총 착석 시간 약 135분 |
| 합격 점수 | 100-1000 환산 점수 중 720, 성적표에 도메인별 정답률 표시 |
| 문제 유형 | 시나리오 기반 객관식 |
| 구성 | 시나리오 기반: 아래 6개 시나리오 중 4개가 응시마다 무작위로 선택됨 |
| 응시 방식 | Pearson VUE, 테스트 센터 또는 온라인 감독. 시험 중 Claude, 문서, 브라우저 사용 불가 |
| 응시료 | 회당 $125 |
| 등록 | Anthropic Partner Academy, Claude Partner Network 소속 조직 재직자에게 개방(회사 이메일로 로그인), 결제는 Pearson 결제 화면에서 진행 |
| 일정 변경 | OnVUE 예약은 1시간 전까지, 테스트 센터 예약은 48시간 전까지 무료 |
| 언어 | 영어 또는 일본어 |
| 재응시 | 매 응시마다 전액 부과, 첫 번째, 두 번째, 세 번째 불합격 후 각각 14일, 30일, 90일 대기, 12개월 내 최대 4회 |
| 유효 기간 | 12개월, 만료 전에는 무료 비감독 갱신 평가, 만료 후에는 정가의 감독 시험 |
| 파트너 등급 | Claude Partner Network 등급 자격 요건에 반영 |

<a id="exam-domains"></a>

### 시험 도메인

| 도메인 | 비중 | ~문항 수 |
|--------|--------|-----------|
| 1. Agentic Architecture & Orchestration | 27% | ~16 |
| 2. Tool Design & MCP Integration | 18% | ~11 |
| 3. Claude Code Configuration & Workflows | 20% | ~12 |
| 4. Prompt Engineering & Structured Output | 20% | ~12 |
| 5. Context Management & Reliability | 15% | ~9 |

<a id="the-six-production-scenarios"></a>

## 6가지 프로덕션 시나리오

이 시험은 시나리오 기반입니다. 각 시나리오는 하나의 프로덕션 상황을 설정하고 일련의 문제의 틀을 제공합니다. 매 응시마다 아래 6개 시나리오 중 4개가 무작위로 출제되므로 6개 모두 준비해야 합니다. 이름과 주요 도메인은 공식 시험 가이드(버전 1.2)에서 가져왔으며, "예상" 항목은 각 시나리오의 문제가 어디로 향하는 경향이 있는지에 대한 이 가이드의 해석입니다.

1. **Customer Support Resolution Agent.** 커스텀 MCP 도구(`get_customer`, `lookup_order`, `process_refund`, `escalate_to_human`)를 통해 반품, 결제 분쟁, 계정 문제를 처리하는 Agent SDK 에이전트로, 80% 이상의 첫 접촉 해결률을 목표로 합니다. *주요 도메인:* agentic 아키텍처, 도구 설계와 MCP, 컨텍스트 관리와 신뢰성. *예상:* 에스컬레이션 규칙(모호함은 에스컬레이션하되 감정만으로는 하지 않음), 환불 전 프로그래밍 방식의 게이트, 구조화된 도구 오류, 구조화된 handoff.
2. **Code Generation with Claude Code.** 커스텀 slash command와 CLAUDE.md 설정을 사용하여 코드 생성, 리팩터링, 디버깅, 문서화에 Claude Code를 활용하는 팀. *주요 도메인:* Claude Code 설정과 워크플로, 컨텍스트 관리. *예상:* CLAUDE.md 계층 구조, 경로 범위 규칙, Skills와 command, Plan Mode 대 직접 실행, `--resume`과 `fork_session`.
3. **Multi-Agent Research System.** 웹 검색, 문서 분석, 결과 종합, 인용이 포함된 보고서 작성을 subagent에게 위임하는 coordinator. *주요 도메인:* agentic 아키텍처, 도구 설계와 MCP, 컨텍스트 관리. *예상:* hub-and-spoke 규칙, 명시적 컨텍스트 전달, 병렬 `Task` 호출, 부분 실패 처리, 출처 추적(provenance)과 상충하는 출처.
4. **Developer Productivity with Claude.** 내장 도구(Read, Write, Bash, Grep, Glob)와 MCP 서버를 사용해 낯선 코드베이스를 탐색하고, 레거시 시스템을 설명하고, 보일러플레이트를 생성하고, 잡무를 자동화하는 Agent SDK 도구. *주요 도메인:* 도구 설계와 MCP, Claude Code 설정, agentic 아키텍처. *예상:* 내장 도구 선택, 점진적 조사, MCP scope와 secret, 도구 범위 제한.
5. **Claude Code for Continuous Integration.** CI/CD 파이프라인에서 코드 리뷰를 수행하고, 테스트를 생성하고, pull request에 코멘트를 다는 Claude Code로, 피드백은 실행 가능하고 false positive가 적어야 합니다. *주요 도메인:* Claude Code 설정, 프롬프트 엔지니어링과 구조화된 출력. *예상:* `-p`와 출력 플래그, hook, 명시적 리뷰 기준, 독립적인 리뷰 세션, 파이프라인 작업의 batch 대 실시간 처리.
6. **Structured Data Extraction.** 비정형 문서에서 데이터를 추출하고, JSON 스키마로 검증하여, 다운스트림 시스템에 전달하는 시스템. *주요 도메인:* 프롬프트 엔지니어링과 구조화된 출력, 컨텍스트 관리와 신뢰성. *예상:* nullable 및 "unclear" 값을 포함한 스키마 설계, 스키마와 `tool_choice`를 사용한 `tool_use`, 검증-재시도 루프, Batch API, 층화 샘플링.

---

<a id="part-i-technology"></a>

# Part I: 기술

<a id="chapter-1-the-claude-api-and-the-agentic-loop"></a>

## 1장: Claude API와 agentic loop

<a id="11-requests-roles-and-statelessness"></a>

### 1.1 요청, 역할, 무상태성

Claude API 호출은 `user`와 `assistant` 턴으로 이루어진 `messages` 배열, 선택적인 `system` 프롬프트, 그리고 설정값(model, `max_tokens`, `tools`)을 전송합니다. 모든 시험 문제의 바탕에 깔린 가장 중요한 사실은 **API가 무상태(stateless)라는 것**입니다. Claude는 호출 사이에 아무것도 기억하지 않습니다. 여러분이 보내는 대화 기록이 곧 메모리입니다. 모든 요청은 이전의 모든 도구 결과를 포함해 모델에 필요한 전체 기록을 담아야 합니다.

<a id="12-stop_reason-controls-everything"></a>

### 1.2 stop_reason이 모든 것을 제어한다

각 응답에는 Claude의 의도를 코드에 알려주는 `stop_reason`이 포함됩니다:

- `"end_turn"`: Claude가 작업이 완료되었다고 판단합니다. 루프를 종료합니다.
- `"tool_use"`: Claude가 도구 실행을 원합니다. 실행하고, 결과를 추가하고, 루프를 계속합니다.
- `"max_tokens"`: 응답이 출력 제한으로 잘렸습니다. 명시적으로 처리해야 하며, 잘린 응답을 완료로 취급하면 결과가 조용히 손상됩니다.

알아 둘 만한 값이 몇 가지 더 있습니다: `"refusal"`(Claude가 거절함), `"stop_sequence"`(지정한 stop sequence 중 하나에 도달함), `"pause_turn"`(web search 같은 서버 측 도구 루프가 일시 중지됨, 응답을 그대로 다시 보내 Claude가 이어서 진행하게 함), `"model_context_window_exceeded"`(응답이 context window를 가득 채움), `"schema_enforcement_failed"`(최신 모델에서 드물게 발생: 출력이 스키마와 일치하지 않으므로 폐기하고 그 안의 도구 호출은 실행하지 않음). 알 수 없는 값을 모두 완료로 취급하지 말고 명시적으로 분기하십시오.

표준 agentic loop:

```python
while True:
    response = client.messages.create(
        model="claude-sonnet-5-6",
        max_tokens=4096,
        messages=messages,
        tools=tools,
    )
    if response.stop_reason == "end_turn":
        break  # task complete
    if response.stop_reason == "tool_use":
        tool_result = execute_tool(response.content)
        messages.append({"role": "assistant", "content": response.content})
        messages.append({"role": "user", "content": tool_result})
```

**안티패턴(출제 빈도 매우 높음):** 계속할지 여부를 Claude의 자연어 출력을 파싱해서 결정하는 것("응답에 'I'm done'이 포함되어 있는지 확인"). 자연어 파싱은 취약합니다. `stop_reason`이 계약입니다. 마찬가지로 임의의 반복 상한(`max_loops = 10`)은 안전망일 뿐 결코 주된 종료 메커니즘이 아닙니다. 주된 메커니즘은 `stop_reason`을 통한 의미적 완료입니다.

<a id="13-token-budgets"></a>

### 1.3 토큰 예산

장시간 실행되는 루프에는 모델 외부에서 강제하는 예산이 필요합니다:

- 각 응답의 `usage` 필드에서 누적 입력 및 출력 토큰을 추적합니다. 기록은 반복마다 늘어나므로 뒤로 갈수록 호출 비용이 커진다는 점에 유의하십시오.
- 예산의 ~80%에 도달하면 다음 한두 번의 반복 안에 마무리하라는 지시를 주입합니다(소프트 경고).
- 100%에 도달하면 프로그래밍 방식으로 루프를 중단합니다(하드 스톱). Claude가 스스로 종료하리라고 절대 기대하지 마십시오.

```python
MAX_TOKENS = 100_000
total = 0
while True:
    response = client.messages.create(...)
    total += response.usage.input_tokens + response.usage.output_tokens
    if total > MAX_TOKENS:
        break  # hard stop, enforced outside the model
    if total > MAX_TOKENS * 0.8:
        messages.append({"role": "user",
                         "content": "TOKEN BUDGET WARNING: summarize findings and conclude."})
```

<a id="14-handling-truncation-and-refusal"></a>

### 1.4 잘림과 거절 처리

두 가지 `stop_reason` 값은 순진한 응답 처리 방식을 무너뜨리며, 둘 다 시험 시나리오에 등장합니다. `"max_tokens"`는 응답이 출력 상한에서 잘렸다는 뜻이며, 이를 완전한 답으로 취급하면 다운스트림 처리가 조용히 손상됩니다. refusal은 Claude가 요청을 거절했다는 뜻이며, 첫 번째 content 블록을 무조건 읽는 코드는 크래시가 나거나 잘못 처리합니다.

```python
response = client.messages.create(
    model="claude-sonnet-5-6",
    max_tokens=2048,
    messages=messages,
)

match response.stop_reason:
    case "end_turn":
        # complete answer; find the text block (a thinking block can come first)
        result = next(b.text for b in response.content if b.type == "text")
    case "max_tokens":
        # Truncated: never parse as complete. Retry with a higher cap,
        # stream, or split the task.
        handle_truncation(response)
    case "tool_use":
        run_tool_loop(response)                     # continue the loop
    case "refusal":
        handle_refusal(response)                    # a decline, not an answer
    case _:
        log_and_escalate(response)                  # anything new
```

**안티패턴:** `stop_reason` 확인 없이 `text = response.content[0].text`를 사용하는 것. 모든 데모에서는 동작하지만, 프로덕션에서 출력이 처음으로 상한에 걸리거나, 요청이 거절되거나, thinking이 다른 블록을 앞에 두는 순간 실패합니다.

<a id="15-model-selection"></a>

### 1.5 모델 선택

등급별로 추론하고, 프로덕션 답안은 중간 등급을 기준으로 삼으십시오:

| 모델 | 등급 | 선택하는 경우 |
|-------|------|--------------|
| Claude Haiku | 가장 빠르고 저렴함 | 단순하고 대량이며 지연 시간에 민감한 작업(분류, 라우팅) |
| Claude Sonnet | 속도와 지능의 균형 | 기본 프로덕션 주력 모델, 표준 워크로드에 대한 안전한 시험 답 |
| Claude Opus | 가장 뛰어난 성능 | 비용보다 성능이 중요한 가장 어려운 추론과 장기 agentic 작업 |

문제가 일상적인 프로덕션 워크로드를 묘사하면서 최상위 모델을 선택지로 제시하면, 비용 규율상 대개 중간 등급 모델이 정답입니다. 진정으로 어려운 다단계 추론을 묘사한다면 성능이 이깁니다. Claude Fable은 가장 까다로운 작업을 위해 Opus 위에 위치하며, 자체 평가에서 더 높은 effort 수준의 Opus로도 여전히 부족할 때 사용합니다.

<a id="chapter-2-tools-and-tool_use"></a>

## 2장: 도구와 tool_use

<a id="21-how-tool-selection-actually-works"></a>

### 2.1 도구 선택은 실제로 어떻게 작동하는가

Claude는 도구의 **description**을 읽고 도구를 선택합니다. 도구 이름도 아니고, system prompt에 묻힌 힌트도 아닙니다. description이 주된 라우팅 메커니즘입니다. 잘 작성된 description에는 다음이 포함됩니다:

- 한 문장의 목적 설명("Searches a PostgreSQL database for customer records matching the given criteria.")
- 타입, 형식, 제약 조건을 포함한 파라미터 문서("customer_id: string, UUID format, required")
- 도구가 하지 않는 일과 대신 사용할 도구를 명시하는 경계 문장("This tool searches existing records. To create records, use create_customer.")
- 한두 개의 호출 예시
- 오류 동작("Returns { error: 'not_found' } if no records match.")

완전한 도구 정의는 입력에 대한 JSON Schema와 함께 그 description을 활용합니다:

```json
{
  "name": "search_customers",
  "description": "Searches existing customer records in the CRM by name, email, or region. Returns up to 20 matches with id, name, email, and account status. Use this to FIND existing customers. To create a new customer record, use create_customer instead. Returns {\"matches\": []} when no records match; returns {\"error\": \"permission_denied\"} if the caller lacks CRM read access.",
  "input_schema": {
    "type": "object",
    "properties": {
      "query":  { "type": "string", "description": "Name, email, or partial match" },
      "region": { "type": "string", "enum": ["NA", "EMEA", "APAC"], "description": "Optional region filter" },
      "limit":  { "type": "integer", "minimum": 1, "maximum": 20, "default": 10 }
    },
    "required": ["query"]
  }
}
```

description이 무엇을 담고 있는지 주목하십시오: 목적, 이웃 도구와의 경계, 그리고 빈 결과와 오류 결과의 정확한 형태. 마지막 요소 덕분에 에이전트가 "고객을 찾지 못함"과 "조회 권한 없음"을 구분할 수 있으며, 이는 Section 2.5에서 다루는 구분입니다.

두 도구가 여전히 혼동된다면 도구를 바꾸십시오. 범위가 분명하도록 하나의 이름을 바꾸거나(모호한 `check_page`를 `extract_web_results`로), 범용 도구를 입력과 출력이 명확한 목적별 도구로 분리하십시오(`extract_totals`, `summarize_section`, `verify_claim`). 그다음 system prompt를 읽어 보십시오. "계정과 관련된 모든 것은 고객을 조회하라" 같은 키워드 규칙은 description만으로는 결코 선택되지 않았을 도구로 Claude를 끌어당길 수 있습니다.

<a id="22-how-many-tools"></a>

### 2.2 도구는 몇 개가 적당한가

**에이전트당 4-5개 도구가 신뢰할 수 있는 범위입니다.** 개수가 늘어날수록 선택 정확도가 크게 떨어지며, 약 18개 이상이 되면 Claude가 호출을 잘못 라우팅하기 시작합니다. 시스템에 다섯 개 도구로 표현할 수 있는 것보다 많은 기능이 필요하다면, 답은 범위가 제한된 도구 세트를 가진 subagent로 분할하는 것이며, 결코 모든 것을 하나의 에이전트에 넣는 것이 아닙니다.

작은 도구 세트를 실용적으로 유지하는 두 가지 개선책이 있습니다. 범용 fetch 대신 정책 URL만 받는 `load_policy_document`처럼 광범위한 도구를 제약된 도구로 교체하십시오. 그리고 어떤 역할이 전문 분야 밖의 특정 조회를 늘 필요로 한다면 그 역할에 좁은 도구 하나를 주되(작성 에이전트를 위한 사실 확인 도구), 더 큰 작업은 여전히 coordinator를 거치게 하십시오.

<a id="23-tool_choice"></a>

### 2.3 tool_choice

| 값 | 동작 | 사용 시점 |
|-------|----------|----------|
| `"auto"` | Claude가 텍스트로 답하거나 도구를 호출할 수 있음 | 기본값, Claude가 결정하도록 함 |
| `"any"` | Claude가 반드시 어떤 도구든 호출해야 함 | 도구 사용은 필요하지만 선택은 달라질 수 있을 때 |
| `{"type": "tool", "name": "extract_data"}` | Claude가 반드시 해당 도구를 호출해야 함 | 스키마를 통한 구조화된 추출을 강제하거나, 특정 단계를 먼저 실행시킬 때(enrichment 전에 metadata) |

시험 패턴: "Claude가 항상 구조화된 JSON을 반환하도록 하려면 어떻게 해야 하는가?" 답은 스키마를 강제하는 메커니즘입니다: JSON 스키마로 정의하고 `tool_choice`로 강제한 도구, 또는 constrained decoding을 통해 스키마에 맞는 JSON을 보장하는 structured outputs(`output_config.format`의 스키마, 또는 도구의 `strict: true`). "항상 JSON으로 응답하라"는 system prompt 지시는 함정 선택지입니다.

현행 API 참고: Claude Opus 및 Sonnet 5.5와 5.6, Claude Fable 5.1과 5.2는 강제 도구 사용(`any` 또는 이름이 지정된 `tool`)을 400 오류로 거부하며, Anthropic은 대신 structured outputs 또는 `auto`와 strict 도구의 조합을 권장합니다. 시험 가이드는 여전히 세 가지 값을 모두 가르칩니다. 시험의 원칙은 동일합니다: 형식 보장은 지시가 아니라 메커니즘에서 나옵니다.

<a id="24-syntax-errors-versus-semantic-errors"></a>

### 2.4 구문 오류 대 의미 오류

`tool_use`를 통한 스키마 강제 출력은 **구문 오류(syntax error)**를 제거합니다: 잘못된 JSON, 누락된 필드, 잘못된 타입. 그러나 **의미 오류(semantic error)**에는 아무 효과가 없습니다: 잘못된 값, 환각된 데이터, 잘못된 분류. 스키마 검증과 재시도는 첫 번째 부류를 처리합니다. 두 번째 부류는 평가와 사람의 검토로만 잡을 수 있습니다. 이 경계를 흐리는 문제는 검증의 한계를 아는지를 시험합니다.

<a id="25-designing-error-responses"></a>

### 2.5 오류 응답 설계

도구는 실패하며, 실패를 어떻게 보고하느냐가 에이전트의 복구 가능 여부를 결정합니다:

| 오류 유형 | isRetryable | 예시 |
|-----------|------------|----------|
| 일시적(Transient) | true | 타임아웃, 서비스 이용 불가, rate limit |
| 검증(Validation) | false | 잘못된 입력 형식, 필수 필드 누락 |
| 비즈니스 로직 | false | 잔액 부족, 정책 위반 |
| 권한(Permission) | false | 인증되지 않음, 금지된 리소스 |
| 없음(Not found) | false | 리소스가 존재하지 않음 |

시험이 직접 출제하는 규칙:

- **접근 실패와 유효한 빈 결과를 구분하십시오.** "권한 거부"와 "결과 없음"은 서로 다른 에이전트 동작을 요구합니다. 둘을 빈 목록으로 뭉뚱그리면 다운스트림 추론이 오염됩니다.
- 구조화된 오류 컨텍스트를 반환하십시오: 실패 유형, 시도한 내용, 부분 결과, 제안하는 대안.
- 빈 결과를 성공으로 조용히 반환하는 것은 복구 가능성을 차단하므로 안티패턴입니다.
- MCP 도구는 결과의 `isError` 플래그로 실패를 알립니다. content에 오류 범주, 재시도가 도움이 되는지 여부, 읽기 쉬운 설명을 담으십시오. 단순한 "Operation failed"는 에이전트가 추측하게 만듭니다.
- 먼저 로컬에서 복구하십시오. subagent는 자신의 일시적 실패를 스스로 재시도하고, 해결하지 못한 것만 시도한 내용과 부분 결과와 함께 보고합니다.

```json
{
  "status": "partial_failure",
  "completed": ["repo_scan", "dependency_check"],
  "failed": {
    "tool": "security_scan",
    "error_type": "timeout",
    "attempted": "Full repository security scan",
    "partial_results": "Scanned 47 of 120 files before timeout",
    "alternatives": ["Retry with reduced scope", "Queue for batch processing"]
  }
}
```

<a id="chapter-3-multi-agent-orchestration"></a>

## 3장: 멀티 에이전트 오케스트레이션

<a id="31-hub-and-spoke"></a>

### 3.1 Hub-and-spoke

이 시험의 주요 멀티 에이전트 아키텍처입니다. 규칙을 확실히 외워 두십시오:

- **coordinator**(hub)가 모든 통신을 관리합니다. subagent끼리는 절대 직접 통신하지 않습니다.
- subagent는 **격리된 context window**에서 실행됩니다. coordinator의 기록을 상속하지 않으므로, subagent에게 필요한 모든 것은 프롬프트로 명시적으로 전달해야 합니다.
- coordinator는 **병렬** 실행을 위해 한 번의 응답에서 여러 subagent 호출을 내보내거나, **순차** 실행을 위해 의존성을 기다릴 수 있습니다.
- 실패는 **격리됩니다**: 하나의 subagent가 크래시되어도 coordinator나 다른 subagent가 다운되지 않습니다.

| 측면 | Hub-and-spoke | Flat(올인원) |
|--------|--------------|-------------------|
| 컨텍스트 | 각 subagent가 필요한 것만 받음 | 하나의 에이전트가 모든 것을 보유 |
| 실패 영향 범위 | 하나의 subagent | 시스템 전체 |
| 에이전트당 도구 | 범위가 제한된 4-5개 | 모든 것을 로드, 선택 정확도 저하 |
| 확장 | subagent를 독립적으로 추가 | 모놀리스를 리팩터링 |
| 적합한 경우 | 복잡한 다중 도메인 작업 | 단순한 단일 도메인 작업 |

<a id="32-subagent-design-principles"></a>

### 3.2 Subagent 설계 원칙

- subagent당 **단일 책임**(보안 스캔, 의존성 분석, 코드 품질).
- **범위가 제한된 도구**: 해당 subagent의 작업에 필요한 4-5개 도구만.
- **명시적 계약**: coordinator가 무엇을 전달하고 무엇을 돌려받는지 정의합니다.
- subagent별 **타임아웃**: coordinator는 절대 무한정 기다리지 않습니다.
- **결과 정규화**: subagent는 하나의 표준화된 형식으로 반환하여 coordinator가 에이전트별 파싱 없이 병합할 수 있게 합니다.
- **metadata와 content의 분리**: 출처 URL, 문서 이름, 페이지 번호, 날짜는 별도의 필드로 전달되어 병합 후에도 출처 표시가 유지됩니다.

Agent SDK에서 subagent는 `AgentDefinition`입니다: description(coordinator가 언제 사용할지 결정하는 근거), system prompt, 그리고 허용된 도구로 구성됩니다. coordinator는 시험 가이드에서 `Task`라고 부르는 도구를 통해 subagent를 생성하므로, `Task`가 coordinator의 `allowedTools`에 있어야 합니다. 현행 버전은 같은 도구를 `Agent`라고 부르며 `Task`를 별칭으로 받습니다. coordinator의 프롬프트는 목표와 품질 기준을 중심으로 작성하고, 단계별 경로는 subagent에게 맡기십시오.

<a id="33-parallel-sequential-hybrid"></a>

### 3.3 병렬, 순차, 하이브리드

| 패턴 | 사용 시점 | 예시 |
|---------|----------|---------|
| 순차 | N단계의 출력이 N+1단계의 입력이 될 때 | 조사 → 분석 → 권고 |
| 병렬 | 단계들이 독립적일 때 | 다섯 개 저장소를 동시에 스캔 |
| 하이브리드 | 의존성이 섞여 있을 때 | 병렬 스캔 → 순차 병합 → 최종 보고서 |

<a id="34-task-decomposition"></a>

### 3.4 작업 분해

두 가지 계열이 있습니다:

- **고정 파이프라인**: 미리 정해진 단계 순서. 예측 가능하고 테스트 가능하며, 워크플로를 사전에 알고 있을 때 적합합니다.
- **동적 분해**: coordinator가 발견한 내용을 바탕으로 런타임에 하위 작업을 계획합니다. 열린 형태의 조사에 적합하며, 토큰을 더 소모하고 더 엄격한 예산이 필요합니다.

과도한 분해는 출제되는 함정입니다: 아주 작은 작업을 여러 subagent에 나누면 격리의 이점 없이 오케스트레이션 오버헤드만 늘어납니다.

반대의 실패는 너무 좁은 분해입니다. 광범위한 조사 질문을 비슷한 세 개의 하위 주제로 바꾸는 coordinator는 성공적인 보고서 세 개와 함께 영역 전체가 빠진 결과를 얻습니다. 범위를 의도적으로 분할하고(서로 다른 하위 주제나 출처 유형), 쿼리에 필요한 subagent만 호출하며, coordinator가 종합 결과의 공백을 확인하고, 표적화된 후속 작업을 보내고, 커버리지가 충분해질 때까지 다시 종합하게 하십시오.

<a id="35-state-machines-and-session-management"></a>

### 3.5 상태 머신과 세션 관리

복잡한 워크플로는 상태 머신으로 깔끔하게 모델링됩니다: planning, executing, waiting_for_tool, reviewing, escalating, complete, failed 같은 상태, `stop_reason` 값과 도구 결과와 검증 결과로 구동되는 전이, 그리고 프로그래밍 방식의 사전 조건으로서의 guard. 그 보상은 크래시 복구입니다: 상태를 저장하고, 거기서 재개합니다.

문제에 등장하는 세션 메커니즘:

- `--resume <session>`은 전체 기록을 그대로 유지한 채 이전 세션을 이어갑니다.
- `fork_session`은 공유된 기준점에서 독립적인 사본을 분기합니다. fork에서의 변경은 절대 원본으로 전파되지 않습니다.

이전 컨텍스트가 여전히 유효하면 재개하고, 그 이후 어떤 파일이 바뀌었는지 에이전트에게 알려 해당 파일만 다시 읽고 나머지는 그대로 두게 하십시오. 이전 도구 결과가 낡았다면, 구조화된 요약으로 시작하는 새 세션이 재개보다 더 신뢰할 수 있습니다.

<a id="36-orchestration-in-code"></a>

### 3.6 코드로 보는 오케스트레이션

위의 coordinator 패턴을 실제 모습으로 보여 줍니다. 병렬 fan-out은 한 턴에 여러 위임을 내보내고 모두 돌아오면 병합하는 것이고, 순차는 각 의존성을 기다리는 것입니다:

```python
# Parallel: independent subtasks, spawned together, merged once
scan_prompts = [scanner_prompt(repo, findings_schema) for repo in repos]
results = run_subagents_parallel(scan_prompts, timeout_s=300)   # isolated contexts
merged = merge_findings([r for r in results if r is not None])  # tolerate failures

# Sequential: B needs A's output, so A completes first
outline = run_subagent(outline_prompt(document))
draft   = run_subagent(draft_prompt(document, outline))          # outline passed explicitly
```

시험이 확인하는 두 가지 규칙이 코드의 형태에 그대로 드러납니다: 모든 subagent는 입력을 **프롬프트로 명시적으로** 받으며(상속되는 것은 없음), 실패한 subagent는 형제들의 작업을 망가뜨리는 예외가 아니라 허용 가능한 `None`이 됩니다.

subagent에서 coordinator로든 에이전트에서 사람으로든, 구조화된 handoff는 산문이 아니라 상태를 전달합니다:

```json
{
  "handoff_reason": "policy_ambiguity",
  "conversation_summary": "Customer requests refund of $840 for order 19384, outside the 30-day window by 3 days",
  "attempted": ["standard_refund_policy_check", "manager_exception_lookup"],
  "blocking_question": "Does the loyalty-tier exception apply to window overruns under 7 days?",
  "customer_sentiment": "calm",
  "urgency": "normal"
}
```

<a id="37-gates-and-hooks-inside-an-agent"></a>

### 3.7 에이전트 내부의 게이트와 hook

Agent SDK hook은 시험 시나리오에서 두 가지 다른 역할을 합니다:

- **호출이 실행되기 전에 막기.** `PreToolUse` hook이나 자체 도구 코드 안의 검사가, 신원 조회가 검증된 고객을 반환할 때까지 환불을 차단하고, 한도를 넘는 금액은 사람 대기열로 보냅니다.
- **모델이 읽기 전에 결과 정리하기.** `PostToolUse` hook이 여러 도구가 반환하는 혼합된 형식(Unix timestamp, ISO 날짜, 숫자 상태 코드)을 하나로 통일하여, 에이전트가 같은 것끼리 비교하게 합니다.

어느 역할이든 프롬프트 지시로 처리하면 실패율이 0보다 크므로, 돈이나 신원이 관련된 곳에서는 배제됩니다. 고객이 한 메시지에서 여러 문제를 제기하면, 이를 별도 항목으로 나누고, 공유된 사실과 함께 병렬로 조사한 뒤, 한 번에 답하십시오.

<a id="chapter-4-model-context-protocol-mcp"></a>

## 4장: Model Context Protocol (MCP)

<a id="41-what-mcp-is"></a>

### 4.1 MCP란 무엇인가

MCP는 모델이 외부 도구와 데이터 소스를 발견하고 호출하는 방식을 표준화하는 개방형 프로토콜입니다. MCP 서버는 기능을 노출하고, MCP를 지원하는 모든 클라이언트(Claude Code, connector를 통한 API, 다른 벤더의 에이전트)는 커스텀 통합 없이 이를 사용할 수 있습니다.

<a id="42-the-three-capability-types"></a>

### 4.2 세 가지 기능 유형

시험은 다음을 구분할 수 있기를 기대합니다:

- **Tools**: Claude가 파라미터와 결과를 가지고 호출할 수 있는 함수(`create_issue`, `search_documents`).
- **Resources**: Claude가 탐색할 수 있는 읽기 전용 콘텐츠 카탈로그. 데이터일 뿐 결코 동작이 아닙니다(GitHub issue, 문서, 데이터베이스 스키마).
- **Prompts**: 서버가 제공하는 재사용 가능한 프롬프트 템플릿으로, 도메인 특화 프롬프트 엔지니어링을 캡슐화합니다.

MCP Python SDK 버전 2를 사용한 서버 코드의 세 가지 기본 요소입니다(`MCPServer` 클래스는 버전 1에서 `FastMCP`라고 불렸습니다):

```python
from mcp.server import MCPServer

mcp = MCPServer("support-kb")

@mcp.tool()
def search_tickets(query: str, status: str = "open") -> str:
    """Search support tickets by keyword. Use status='closed' for resolved tickets."""
    return json.dumps(ticket_store.search(query, status))

@mcp.resource("kb://articles/{article_id}")
def get_article(article_id: str) -> str:
    """A knowledge-base article, addressable by id, browsable by the client."""
    return kb.fetch(article_id)

@mcp.prompt()
def triage_ticket(ticket_text: str) -> str:
    """Reusable triage prompt with the team's severity rubric baked in."""
    return f"Classify severity using the P1-P4 rubric...\n\nTicket:\n{ticket_text}"

mcp.run()
```

하나의 서버, 세 가지 기능 유형: tool은 모델이 호출하는 **동작**, resource는 클라이언트가 탐색하고 첨부할 수 있는 **데이터**, prompt는 패키지화된 **노하우**입니다. 시험 문제는 요구 사항을 묘사하고 어떤 기본 요소가 맞는지 묻습니다. 답은 요구 사항이 동작인지, 데이터인지, 재사용 가능한 지시 세트인지에 따라 결정됩니다.

<a id="43-configuration-and-scope"></a>

### 4.3 설정과 scope

| 파일 | Scope | 버전 관리 | 용도 |
|------|-------|--------------------|-----|
| `.mcp.json` | Project | 예 | 팀 전체 도구 설정 |
| `~/.claude.json` | User | 아니요 | 개인 설정, 실험 |

```json
{
  "mcpServers": {
    "github": {
      "type": "http",
      "url": "https://api.githubcopilot.com/mcp/",
      "headers": { "Authorization": "Bearer ${GITHUB_PAT}" }
    }
  }
}
```

시험 비중이 있는 두 가지 규칙: secret은 `${ENV_VAR}` 확장으로 넣고 절대 원문 그대로 커밋하지 않으며, 팀 전체가 같은 서버를 필요로 할 때는 언제나 프로젝트 수준 설정이 답입니다. 참조된 변수가 설정되지 않았고 `${VAR:-default}` 대체값도 없으면, Claude Code는 경고를 표시하고 텍스트를 확장하지 않은 채 서버를 로드하므로, 누락된 토큰은 연결 실패로 나타납니다.

시험이 높이 평가하는 세 가지 습관이 더 있습니다. Jira 같은 표준 제품용 서버를 직접 만들기 전에 기존 서버를 찾아보고, 커스텀 서버는 팀 자체 시스템용으로 남겨 두십시오. 더 나은 검색 도구가 있는데도 Claude가 계속 내장 Grep을 사용한다면, 그 도구의 description이 너무 빈약한 것입니다. 그리고 카탈로그(issue 목록, 스키마, 문서 트리)는 resource로 노출하여, 에이전트가 탐색에 도구 호출을 쓰지 않고도 무엇이 있는지 볼 수 있게 하십시오.

<a id="chapter-5-claude-code"></a>

## 5장: Claude Code

시험에서 가장 많은 설정을 다루는 영역입니다(독립 도메인으로 20%, 그리고 시나리오 안에서도 다시 등장합니다).

<a id="51-the-claudemd-hierarchy"></a>

### 5.1 CLAUDE.md 계층 구조

| 위치 | Scope | 버전 관리 | 로드 시점 |
|----------|-------|--------------------|--------|
| `~/.claude/CLAUDE.md` | User(개인) | 아니요 | 항상, 해당 사용자에게만 |
| `PROJECT_ROOT/CLAUDE.md` 또는 `.claude/CLAUDE.md` | Project(팀) | 예 | 항상, 모두에게 |
| `subdirectory/CLAUDE.md` | Directory | 예 | 해당 디렉터리에서 작업할 때만 |

**시험이 좋아하는 함정:** 개발자가 팀 표준을 `~/.claude/CLAUDE.md`에 넣고는 왜 팀원들이 이를 무시하는지 의아해합니다. 사용자 수준 설정은 개인용이며 저장소와 함께 배포되지 않습니다. 팀 지침은 버전 관리에 커밋된 프로젝트 수준 파일에 있어야 합니다.

내용 지침: 코딩 표준, 테스트 명령, 아키텍처 결정, 리뷰 기준. 규칙은 구체적이고 실행 가능하게 유지하고("커밋 전에 `npm test` 실행"), 가장 중요한 규칙을 맨 위에 두며, 절대 secret을 넣지 마십시오. 파일이 커지면 `.claude/rules/` 아래의 주제별 파일(`testing.md`, `deployment.md`)로 나누거나, 각 패키지의 CLAUDE.md가 해당 패키지에 적용되는 표준만 import하게 하십시오. CLAUDE.md 없이 `AGENTS.md`만 있는 저장소도 동작합니다: Claude Code가 대신 그 파일을 읽습니다.

<a id="52-path-specific-rules"></a>

### 5.2 경로별 규칙

`.claude/rules/`에는 frontmatter에 `paths:` glob 목록이 있는 규칙 파일이 들어 있으며, 각 파일은 Claude가 일치하는 파일을 편집할 때만 로드됩니다:

```yaml
---
paths:
  - "src/api/**/*.ts"
---
All API endpoints must validate input using zod schemas.
```

한 종류의 파일이 코드베이스 곳곳에 흩어져 있을 때 glob 규칙을 사용하십시오: `**/*.test.tsx`는 위치와 상관없이 모든 테스트 파일을 다루지만, 하위 디렉터리의 CLAUDE.md는 그 디렉터리만 다룹니다.

<a id="53-skills-and-slash-commands"></a>

### 5.3 Skills와 slash command

Skills는 YAML frontmatter를 가진 재사용 가능한 프롬프트 기반 확장입니다. 출제되는 필드:

```yaml
---
name: "review-security"
description: "Performs a security-focused code review"
context: fork          # runs in an isolated subagent
allowed-tools: [Read, Grep, Glob]
argument-hint: "file path or directory to review"
---
```

`context: fork`는 skill을 subagent에서 격리하여 장황한 출력이 메인 대화를 오염시키지 않게 합니다. `allowed-tools`는 최소 권한을 적용합니다. 시험 가이드는 이 필드를 skill을 특정 도구로 제한하는 방법으로 가르칩니다. 현행 버전에서는 나열된 도구를 사전 승인하며, 도구를 제거하는 필드는 `disallowed-tools`입니다.

같은 개념이 두 곳에 존재합니다. `.claude/commands/`의 command와 `.claude/skills/`의 skill은 커밋되어 팀에 공유되고, `~/.claude/` 아래의 대응 폴더는 개인용입니다. 팀 skill을 자신만을 위해 바꾸려면 다른 이름으로 개인 사본을 만드십시오. 필요할 때 호출하는 워크플로에는 skill을, 항상 적용되는 표준에는 CLAUDE.md를 선택하십시오. `argument-hint`는 사용자에게 이름 뒤에 무엇을 입력할지 알려 줍니다.

<a id="54-permission-rules-and-hooks-enforced-configuration"></a>

### 5.4 Permission 규칙과 hook: 강제 설정

CLAUDE.md는 Claude가 읽는 지침입니다. 설정의 다른 두 부분은 Claude Code 자체가 강제합니다: 설정 파일의 permission 규칙, 그리고 hook입니다. 요구 사항의 성격에 따라 선택하십시오:

| 요구 사항이 | 넣을 곳 | 예시 |
|--------------------|-----------|---------|
| 선호 사항 | CLAUDE.md 또는 규칙 파일 | "작고 순수한 함수를 선호" |
| 금지 사항 | `settings.json`의 `deny` permission 규칙 | `"Read(./secrets/**)"` |
| 매번 실행되어야 하는 동작 | Hook | Claude가 편집한 후 각 파일 포맷팅 |

```json
{
  "permissions": {
    "deny": ["Read(./secrets/**)", "Bash(git push *)"],
    "ask": ["Bash(npm publish *)"],
    "allow": ["Bash(npm test)"]
  }
}
```

규칙은 deny, ask, allow 순서로 검사됩니다. deny 규칙은 `bypassPermissions`를 포함한 모든 permission 모드에서 유지됩니다. Bash 규칙은 작성된 그대로의 명령과 일치시키므로, 인자에 따라 달라지는 금지 사항(프로덕션 호스트를 대상으로는 이 명령을 절대 실행하지 말 것)에는 전체 명령을 읽는 `PreToolUse` hook이 필요합니다.

Hook은 라이프사이클 이벤트에서 셸 명령을 실행합니다. 이는 시험에서 프로그래밍 방식 강제의 대표적인 예입니다. 핵심 이벤트:

| 이벤트 | 발생 시점 | 일반적 용도 |
|-------|-------|-------------|
| PreToolUse | 도구 실행 전 | 위험한 작업 차단, 컴플라이언스 요구 사항 게이트 |
| PostToolUse | 도구 완료 후 | Linter, formatter, 출력 검증 |
| UserPromptSubmit | 사용자가 프롬프트를 제출할 때 | 컨텍스트 주입, 입력 검사 |
| Stop | Claude가 종료하려 할 때 | 필수 단계가 실제로 실행되었는지 확인 |
| PreCompact | 기록 compaction 전 | 중요한 상태 보존 |
| SessionStart / SessionEnd | 세션 라이프사이클 | 설정, 로깅 |
| SubagentStop | subagent 종료 시 | subagent 출력 검증 |

`settings.json`의 설정은 이벤트 → matcher 그룹 → hook 핸들러 순으로 중첩됩니다. matcher는 도구 이름으로 필터링하며(정확히 일치, `|`로 구분, 또는 정규식), `if` 필드는 특정 호출로 범위를 좁힙니다:

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash",
        "hooks": [
          {
            "type": "command",
            "if": "Bash(rm *)",
            "command": "${CLAUDE_PROJECT_DIR}/.claude/hooks/block-rm.sh"
          }
        ]
      }
    ],
    "PostToolUse": [
      {
        "matcher": "Edit|Write",
        "hooks": [ { "type": "command", "command": "npx eslint --fix" } ]
      }
    ]
  }
}
```

hook 스크립트는 종료 코드와 출력으로 결과를 제어합니다: **exit 0**은 허용하며(세분화된 결정을 위해 구조화된 JSON을 반환할 수 있음), **exit 2는 동작을 차단하고**, stderr 텍스트나 JSON `permissionDecision`으로 이유를 설명합니다:

```bash
#!/bin/bash
# .claude/hooks/block-rm.sh: deny recursive deletes, allow everything else
COMMAND=$(jq -r '.tool_input.command')
if echo "$COMMAND" | grep -q 'rm -rf'; then
  jq -n '{ hookSpecificOutput: {
    hookEventName: "PreToolUse",
    permissionDecision: "deny",
    permissionDecisionReason: "Destructive command blocked by policy"
  } }'
else
  exit 0
fi
```

확실히 알아 둘 세부 사항 세 가지. 전용 커밋 이벤트는 없으므로, "커밋 전에 항상 테스트 실행"은 `Bash`와 일치하고 `git commit`에 대한 `if`가 있는 `PreToolUse` hook입니다. 커밋된 프로젝트 `settings.json`에 정의된 hook은 팀 전체에 적용되고, `~/.claude/settings.json`의 hook은 개인용입니다. 그리고 exit code 2(또는 deny 결정)만 차단합니다: 크래시되거나 타임아웃된 hook은 `"onFailure": "block"`을 설정하지 않는 한 동작을 통과시킵니다.

어떤 동작을 **보장**하는 방법을 묻는 문제라면, 답은 강제 설정입니다: 항상 실행되어야 하는 것(매 커밋 전 테스트)에는 hook, 절대 일어나서는 안 되는 것(`rm -rf`)에는 deny 규칙이나 차단 hook. CLAUDE.md 지시는 모델이 아마도 따를 지침일 뿐이며, Claude는 말로 deny 규칙이나 차단 hook을 우회할 수 없습니다.

<a id="55-imports-local-files-and-session-commands"></a>

### 5.5 Import, 로컬 파일, 세션 명령

설정 영역을 완성하는 네 가지 메커니즘이 있으며, 각각 시나리오 문제에 등장한 적이 있습니다:

- **`@path` import.** CLAUDE.md는 `@path/to/file` 구문으로 다른 파일을 가져올 수 있습니다: `See @README for the project overview and @docs/git-instructions.md for the git workflow.` import는 가져오는 파일 기준의 상대 경로로 해석되고, 최대 4단계까지 재귀하며, 백틱과 코드 블록 안에서는 건너뜁니다. import된 파일은 시작 시 로드되므로, import는 내용을 정리할 뿐 컨텍스트를 절약하지는 않습니다.
- **`CLAUDE.local.md`.** 프로젝트 CLAUDE.md와 함께 로드되는 개인용 프로젝트별 지침으로, `.gitignore`에 넣어야 합니다: sandbox URL, 선호하는 테스트 데이터, 나에게는 맞지만 팀에는 맞지 않는 모든 것. 이로써 배치 문제가 완성됩니다: 팀 전체 → 커밋된 프로젝트 파일, 개인 전역 → `~/.claude/CLAUDE.md`, 개인 이 프로젝트 → `CLAUDE.local.md`.
- **`/compact`와 그 이후에 남는 것.** compaction은 대화 기록을 요약하여 컨텍스트를 확보합니다. 프로젝트 루트 CLAUDE.md는 살아남습니다: 이후 디스크에서 다시 읽혀 재주입됩니다. 대화로만 전달된 지시는 살아남지 못하며, 바로 이 때문에 지속적인 규칙은 채팅이 아닌 파일에 있어야 합니다.
- **`/init`, `/memory`, `/context`.** `/init`은 코드베이스를 분석하여 초기 CLAUDE.md를 생성하고, `/memory`는 메모리 파일을 나열하고 편집용으로 열며, `/context`는 실제로 로드된 메모리 파일을 포함해 현재 세션의 컨텍스트를 무엇이 채우고 있는지 보여 줍니다. Claude가 지시를 무시할 때는 여기서 시작하십시오: 파일이 애초에 로드되었는지, 그리고 누군가의 개인 폴더에 있는 것은 아닌지 확인하십시오.

<a id="56-plan-mode-versus-direct-execution"></a>

### 5.6 Plan Mode 대 직접 실행

| Plan Mode | 직접 실행 |
|-----------|-----------------|
| 여러 파일에 걸친 조율된 변경 | 단일 파일 수정 |
| 여러 가지 유효한 아키텍처 접근 방식 | 버그를 가리키는 명확한 stack trace |
| 낯선 코드베이스 탐색 | 알려진 파일에 대한 단순 추가 |
| 횡단 관심사 리팩터링 | 오타와 작은 수정 |

둘은 잘 결합됩니다. Plan Mode에서 라이브러리 마이그레이션을 계획하고, 계획을 승인한 다음, Claude가 직접 실행하게 하십시오. 긴 탐색 단계에는 내장 Explore subagent를 보내십시오: 자체 컨텍스트에서 폭넓게 읽고 요약을 반환하므로, 메인 대화는 실제 작업을 위한 공간을 유지합니다.

<a id="57-built-in-tools"></a>

### 5.7 내장 도구

| 도구 | 목적 | 시험 비중이 있는 세부 사항 |
|------|---------|------------------------|
| Grep | 파일 내용 검색 | 정규식, ripgrep 기반 |
| Glob | 파일 경로 매칭 | `**/*.ts` 같은 패턴 |
| Read | 파일 읽기 | 줄 범위, 이미지, PDF |
| Edit | 대상 지정 수정 | 일치시킬 고유한 텍스트 앵커가 필요, 없으면 파일을 Read한 뒤 전체를 Write |
| Write | 생성 또는 덮어쓰기 | 변경에는 Edit, 새 파일에는 Write |
| Bash | 셸 명령 | 프로젝트 안의 `cd`는 다음 호출로 이어지지만, 환경 변수는 이어지지 않음 |

점진적으로 조사하십시오: Grep/Glob으로 위치를 찾고, 관련 영역을 Read한 다음, Edit합니다. 검색으로 충분한데 큰 파일 전체를 컨텍스트로 읽는 것이 시험이 묻는 안티패턴입니다. wrapper 모듈을 통해 re-export되는 함수를 추적하려면, 먼저 export된 이름을 나열한 다음, 각 이름을 코드베이스 전체에서 검색하십시오.

macOS와 Linux에서 현행 버전의 Claude Code는 이러한 검색을 Bash를 통해 실행하며, `--tools` 같은 플래그로 이름을 지정할 때만 Grep과 Glob을 별도 도구로 나열합니다. 시험 가이드는 여전히 이들을 별도 도구로 설명합니다.

<a id="58-cicd-and-headless-mode"></a>

### 5.8 CI/CD와 headless 모드

- `-p` / `--print`: 비대화형 모드. 이것이 없으면 파이프라인이 입력을 기다리며 멈춥니다. 필수 플래그입니다.
- `--output-format json`: 기계가 파싱할 수 있는 출력. 결과가 스키마와 일치해야 할 때, 예를 들어 스크립트가 이를 인라인 코멘트로 게시할 수 있도록 할 때는 `--json-schema`를 추가합니다.
- `--tools "Read,Grep,Glob"`: 실행을 해당 내장 도구로 제한합니다(자동화에서의 최소 권한).
- `--allowedTools`는 다른 플래그입니다: 도구를 사전 승인하여 permission 프롬프트 없이 실행되게 하며, `--disallowedTools`는 특정 도구를 제거하거나 거부합니다. 제한과 프롬프트 없음이 모두 필요한 CI 작업은 전자에 `--tools`를, 후자에 `--allowedTools`를 사용합니다.
- `--max-turns`와 `--max-budget-usd`: 한 번의 print 모드 실행에서 agentic 턴 수와 지출에 상한을 둡니다. 둘 다 기본 제한이 없으므로 예약된 작업에는 둘 다 설정하십시오. 그러면 Claude Code가 작업 타임아웃보다 훨씬 앞서 스스로 실행을 중단하고 어떤 제한에 도달했는지 보고합니다. 지출 검사는 턴 사이에 실행되므로, 최종 비용이 상한을 약간 넘을 수 있습니다.
- `--append-system-prompt`는 Claude Code의 기본 system prompt에 텍스트를 추가합니다. `--system-prompt`는 코딩과 도구 사용을 위한 내장 지침을 포함해 기본값을 대체하므로, 완전히 다른 역할이 필요한 실행에만 사용하십시오.

```bash
claude -p "Review this PR for security issues" --output-format json \
  --tools "Read,Grep,Glob" --max-turns 20 --max-budget-usd 2.00
```

CLAUDE.md는 파이프라인 실행에 프로젝트 컨텍스트를 제공합니다: 테스트 표준, 사용 가능한 fixture, 유용한 테스트의 모습. 저장소 루트의 `REVIEW.md`는 코드 리뷰만 읽는 지침을 담습니다: 무엇을 지적하고, 무엇을 건너뛰고, 각 유형의 결과가 얼마나 심각한지. 테스트 생성의 경우 기존 테스트 파일을 컨텍스트에 넣어 Claude가 이미 다루고 있는 케이스를 제안하지 않게 하십시오.

두 가지 원칙이 함께 따라옵니다: 반복 리뷰가 새롭거나 아직 열려 있는 문제만 보고하도록 이전 결과를 프롬프트에 포함하고, 생성과 리뷰를 분리하십시오. 같은 세션에서 방금 작성한 코드를 리뷰하는 모델은 그 코드를 만든 추론을 유지하고 있어 승인 쪽으로 편향됩니다. 독립적인 리뷰 세션이 이를 해결합니다.

<a id="59-refining-a-result-step-by-step"></a>

### 5.9 결과를 단계적으로 다듬기

첫 결과가 빗나갔을 때, 시험은 어떤 종류의 피드백이 이를 고치는지 알기를 기대합니다:

- **입력과 출력 예시.** 설명한 변환이 매번 다르게 나온다면, 구체적인 쌍을 두세 개 보여 주십시오. 그중 하나는 마이그레이션 스크립트의 null 값처럼 문제를 일으키는 엣지 케이스여야 합니다.
- **테스트 먼저.** 구현 전에 테스트 스위트를 작성하고(예상 동작, 엣지 케이스, 성능), 매 라운드마다 실패 결과를 공유하십시오. 실패한 테스트는 누구도 잘못 읽을 수 없는 피드백입니다.
- **Claude가 인터뷰하게 하기.** 낯선 영역에서는 코드를 작성하기 전에 캐시 무효화나 실패 모드에 대해 질문하게 하십시오(Section 6.4).
- **상호작용하는 수정은 묶기.** 서로 영향을 주는 문제는 하나의 상세한 메시지로 전달하고, 독립적인 문제는 하나씩 고치는 편이 쉽습니다.

<a id="chapter-6-prompt-engineering-and-structured-output"></a>

## 6장: 프롬프트 엔지니어링과 구조화된 출력

<a id="61-explicit-criteria-beat-vague-guidance"></a>

### 6.1 명시적 기준이 모호한 지침을 이긴다

"보수적으로 하라"는 false positive를 줄이지 않고, "철저히 하라"는 커버리지를 개선하지 않습니다. 효과적인 지시는 기준을 명시합니다: "직접적인 보안 영향이 있는 high 이상 심각도의 문제만 지적하라." "SQL injection, XSS, CSRF, 인증 우회를 확인하라." 좋은 기준인지 판별하는 테스트: 출력을 읽는 사람이 그 기준이 충족되었는지 검증할 수 있는가.

False positive는 그것이 만드는 소음보다 더 큰 비용을 치릅니다. 개발자들이 "naming" 지적 대부분을 무시한다면, 보안 지적도 읽지 않게 됩니다. 프롬프트를 개선하는 동안 소음이 많은 범주는 끄고, 정확한 범주는 계속 실행하십시오. 일관된 심각도를 위해 각 수준을 해당 수준에 속하는 짧은 코드 예시로 정의하십시오.

System prompt의 구조: 역할을 먼저, 그다음 번호가 매겨진 명시적 기준, 그다음 경계 문장("스타일 변경을 제안하지 마라"), 그다음 정확한 출력 형식.

<a id="62-few-shot-examples-what-they-can-and-cannot-do"></a>

### 6.2 Few-shot 예시: 할 수 있는 것과 할 수 없는 것

분류 추론과 출력 형식을 보여 주는 표적화된 예시 2-4개를 사용하되, 지적하지 말아야 할 것의 예시 하나와 까다로운 엣지 케이스 하나를 반드시 포함하십시오. 그럴듯한 대안 대신 왜 그 동작을 선택했는지 보여 주면, 모델이 나열하지 않은 케이스에도 그 판단을 적용할 수 있습니다. 추출에서는 레이아웃이 다른 문서(예: 인라인 인용과 참고문헌 목록)의 예시를 사용하십시오: 필수 필드가 비어서 돌아올 때 도움이 됩니다.

few-shot이 할 수 없는 것, 그리고 시험이 확인하는 것: **순서나 준수를 강제하는 것**. 도구가 올바른 순서로 호출되는 예시를 보여 줘도 그 순서가 보장되지는 않습니다. 순서는 컴플라이언스 요구 사항이며, 컴플라이언스 요구 사항은 프로그래밍 방식으로 강제합니다(hook, 게이트, 오케스트레이션).

<a id="63-prompt-chaining"></a>

### 6.3 Prompt chaining

복잡한 작업은 각각 하나의 일을 하는 집중된 연쇄 프롬프트로 나뉩니다: 추출 → 검증 → 보강 → 포맷팅. 각 단계는 자체 지시와 자체 검증을 가집니다. 모든 것을 한 번에 처리하는 하나의 거대한 프롬프트는 덜 신뢰할 수 있고 디버깅하기도 훨씬 어렵습니다.

<a id="64-the-interview-pattern-and-self-correction"></a>

### 6.4 인터뷰 패턴과 자기 수정

이름이 붙은 두 가지 패턴이 chaining을 확장하며, 둘 다 시나리오 문제에 등장합니다:

- **인터뷰 패턴**은 흐름을 뒤집습니다: 모델에게 무엇이 필요한지 추측하는 대신, 모델에게 질문하라고 지시합니다. "마이그레이션 계획 초안을 작성하기 전에, 필요하지만 저장소에서 추론할 수 없는 제약 조건에 대해 최대 다섯 가지 질문을 하라." 이는 요구 사항이 사람의 머릿속에 있는 작업에 적합하며, 잘못 추측하는 길고 추측성인 프롬프트보다 낫습니다.
- **별도 패스로서의 자기 수정.** 생성 후, 후속 프롬프트가 모델에게 명시적 기준에 따라 자신의 출력을 확인하도록 요청합니다: "위의 추출 결과를 스키마와 대조하여 검토하라. 값이 원문에 의해 직접 뒷받침되지 않는 필드를 모두 나열한 다음, 수정된 JSON을 출력하라." 명시된 기준을 가진 자기 수정 패스는 실제 오류를 잡지만, 같은 지시를 원래 프롬프트에 끼워 넣으면("작업을 다시 확인하라") 대부분 효과가 없습니다. Section 6.7과의 경계에 주의하십시오: *기준*에 대한 자기 수정은 도움이 되지만, 같은 컨텍스트에서 열린 품질에 대한 자기 *리뷰*는 편향된 채로 남으며, 이것이 독립적인 리뷰 인스턴스가 존재하는 이유입니다.

<a id="65-schema-design-for-structured-output"></a>

### 6.5 구조화된 출력을 위한 스키마 설계

스키마를 통해 추출을 강제하고(structured outputs, 또는 강제를 허용하는 모델에서 스키마로 정의하고 `tool_choice`로 강제한 도구), 스키마는 현실 세계에 맞게 설계하십시오:

- 원문에 존재하지 않을 수 있는 데이터를 위한 **nullable 필드**.
- 진정으로 모호한 필드를 위한 **`"unclear"` enum 값**.
- 미리 정의된 enum 밖의 범주를 위한 **`"other"`와 상세 문자열**.

모든 필드에는 우아한 "모르겠다" 경로가 있어야 합니다. 때때로 없는 정보에 대해 필수이면서 non-nullable인 필드는 어떤 재시도로도 고칠 수 없는 검증 실패를 보장합니다.

스키마는 형태를 제어하고 값은 열어 두므로, 정규화 규칙은 스키마 옆의 프롬프트에 넣으십시오: 날짜는 `YYYY-MM-DD`, 금액은 별도 통화 필드와 함께 순수 숫자로. 추출 스키마가 여러 개이고 문서 유형을 사전에 모른다면, `tool_choice: "any"`가 그중 하나가 사용되도록 보장합니다.

<a id="66-validation-and-retry"></a>

### 6.6 검증과 재시도

추출이 검증에 실패하면, 재시도 프롬프트는 세 가지를 담습니다: 원본 문서, 실패한 출력, 구체적인 검증 오류, 그리고 그 오류만 고치라는 지시.

출제되는 경계: **재시도는 실행 오류를 고칠 뿐, 정보 공백은 결코 고치지 못합니다.** Claude가 날짜 형식을 잘못 지정했다면 재시도로 고쳐집니다. 원본 문서에 매출 수치 자체가 없다면, 아무리 재시도해도 만들어 낼 수 없으며, 대신 nullable 스키마가 이를 흡수합니다.

두 개의 스키마 필드가 두 번째 모델 없이 오류를 드러냅니다. `stated_total` 옆에 `calculated_total`을 추출하여 코드에서 비교하고, 자기모순이 있는 출처를 위해 `conflict_detected` boolean을 추가하십시오. 리뷰 결과의 경우, `detected_pattern` 필드가 각 결과를 촉발한 코드 구조를 기록하므로, 나중에 개발자들이 어떤 패턴을 계속 무시하는지 볼 수 있습니다.

<a id="67-batch-api"></a>

### 6.7 Batch API

| 측면 | Batch API | Real-time API |
|--------|-----------|---------------|
| 비용 | 50% 저렴 | 표준 |
| 처리 | 최대 24시간 | 수 초 |
| 지연 시간 SLA | 없음 | 있음 |
| 도구 루프 | 불가: 요청 중간에 도구를 실행하고 계속할 수 없음 | 가능 |
| 상관관계 | 요청별 `custom_id` | 대화/세션 |
| 적합한 경우 | 야간 보고서, 주간 감사, 대량 추출 | 사용자 대면, 대화형 |

영원한 함정: 사용자가 기다리고 있는 작업에 Batch를 제안하는 것. SLA가 없다는 것은 24시간이 걸릴 수도 있다는 뜻입니다. 반대 함정도 등장합니다: Batch로 절반이 될 야간 대량 작업에 실시간 가격을 지불하는 것.

시험은 제출 주기도 묻습니다. 약속에서 거꾸로 계산하십시오: 결과가 30시간 이내에 나와야 하고 batch가 24시간 걸릴 수 있다면, 문서는 제출 전에 최대 6시간까지만 기다릴 수 있으며, 4시간마다 batch를 보내면 약간의 여유가 남습니다. 대규모 실행 전에는 샘플로 프롬프트를 테스트하십시오. 이후에는 `custom_id`로 찾은 실패한 요청만, 원인을 고친 뒤 다시 제출하십시오(너무 길었던 문서는 청크로 나눠 다시 보냄).

<a id="68-multi-instance-review"></a>

### 6.8 다중 인스턴스 리뷰

같은 컨텍스트에서의 자기 리뷰는 편향됩니다: 모델은 출력을 만든 추론을 유지하고 있어 이를 확인하는 경향이 있습니다. 프로덕션 리뷰는 산출물만 보고 그것을 생성한 대화는 보지 않는 독립적인 인스턴스를 사용합니다. 코드의 경우, 파일별 패스(국소적 문제)와 파일 간 통합 패스(시스템적 문제)를 분리하십시오.

검증 패스는 각 결과 옆에 신뢰도 값을 기록할 수도 있습니다. 이를 사람이 어떤 결과를 먼저 볼지 결정하는 데 사용하고, 의존하기 전에 사람들이 이미 판정한 결과와 대조해 확인하십시오.

<a id="chapter-7-context-management-in-production"></a>

## 7장: 프로덕션 환경의 컨텍스트 관리

<a id="71-lost-in-the-middle"></a>

### 7.1 Lost-in-the-middle

모델은 context window의 시작과 끝에는 주의를 잘 기울이지만 중간에는 잘 기울이지 못합니다. 시험이 문제로 만드는 결과:

- 중요한 정보는 **시작**(또는 끝)에 있어야 하며, 절대 컨텍스트 중간에 묻혀서는 안 됩니다.
- "context window를 늘린다"는 주의(attention) 문제의 해결책이 아니며 대표적인 함정 답입니다. 대신 구조를 바꾸십시오: 핵심 사실을 맨 위의 블록으로 추출하거나, 집중된 패스로 나누십시오.

<a id="72-keeping-context-lean"></a>

### 7.2 컨텍스트를 간결하게 유지하기

- 기록에 추가하기 전에 **도구 출력을 다음 단계에 필요한 필드로 잘라내십시오**.
- **의례적인 내용 제거**: "file saved successfully" 메시지 및 기타 무관한 성공 메시지.
- **점진적 요약**: N번의 도구 호출마다 상세한 기록을 요약으로 대체합니다. 위험은 정확한 값이 흐려진다는 것입니다: "$847.20, order 19384, promised by June 3"이 "최근 환불 문제"가 됩니다. 그런 사실은 먼저 뽑아 두십시오.
- **Sliding window**: 마지막 N개 턴만, 또는 가장 최근에 검색된 결과만 보냅니다. 크기에 상한을 두며, 밀려난 것은 모델에게서 사라집니다.
- **핵심 사실 추출**: 이름, 숫자, 날짜, 결정 사항을 프롬프트 맨 위의 지속적인 구조화된 블록으로 뽑아냅니다. 이 블록은 요약되거나 window 처리된 기록과 별개로 모든 요청에 들어가며, 고객이 여러 문제를 가져오면 문제당 하나의 항목을 둡니다.
- **Scratchpad 파일**: 결과를 window 밖에 완전히 저장하고, 필요한 것만 다시 읽습니다.
- **Subagent로 오프로딩**: 분석할 파일이 열 개라면 요약을 반환하는 열 개의 집중된 subagent 컨텍스트를 의미하며, 열 개를 모두 담은 하나의 컨텍스트가 아닙니다.

도구 정의도 자기 몫을 차지합니다. 보내는 모든 이름, description, 스키마는 대화가 시작되기 전에 매 요청마다 입력으로 계산되며, 연결된 MCP 서버 몇 개만으로도 수만 토큰이 추가될 수 있습니다. 작업에 필요한 도구만 보내거나, 나머지는 tool search로 지연시키십시오.

현행 모델에서는 자체 코드로 이전 턴을 편집하거나 삭제하면 Claude의 thinking 블록이 무효화될 수 있으며, 그러면 API가 400 오류로 응답합니다. 서버 측 context editing과 compaction은 그런 문제 없이 기록을 줄여 줍니다.

<a id="73-position-aware-input-and-scratchpads"></a>

### 7.3 위치를 고려한 입력과 scratchpad

위치를 고려한 입력은 주의 곡선을 의도적으로 활용합니다. 같은 사실을 중요한 블록이 앞에 오도록 재구성한 예:

```python
prompt = f"""CASE FACTS (authoritative, extracted from prior steps):
- Customer: {facts['customer_id']}, tier: {facts['tier']}
- Order {facts['order_id']}: ${facts['amount']}, delivered {facts['delivered']}
- Policy window: 30 days; request is {facts['days_over']} days past it

TASK: {task}

SUPPORTING MATERIAL (reference only):
{long_tool_outputs}"""
```

scratchpad는 상태를 window 밖으로 완전히 옮깁니다. 에이전트는 작업하면서 결과를 파일에 추가하고 다음 단계에 필요한 것만 다시 읽습니다:

```python
def note(finding: dict):
    with open("scratchpad.jsonl", "a") as f:
        f.write(json.dumps(finding) + "\n")

def recall(topic: str) -> list[dict]:
    return [json.loads(l) for l in open("scratchpad.jsonl")
            if topic in l]          # selective read-back, never the whole file
```

이 패턴의 핵심은 선택적 재읽기입니다: 모든 프롬프트에 통째로 쏟아붓는 scratchpad는 막으려던 비대한 컨텍스트를 다시 발명한 것에 불과합니다.

<a id="74-detecting-context-degradation"></a>

### 7.4 컨텍스트 저하 감지

모델이 맥락을 놓쳤다는 신호:

- 한 세션 내에서 같은 질문에 대한 일관되지 않은 답변
- 이 대화의 구체적인 결과 대신 "일반적인 패턴"을 언급
- 결과가 이미 기록에 있는 도구를 다시 실행
- 제공된 적 없는 정보를 인용

해결책: scratchpad, subagent 오프로딩, 그리고 핵심을 보존하면서 대화를 compaction하기(Claude Code의 `/compact`). 긴 탐색의 단계 사이에서는 첫 단계에서 발견한 내용을 요약하고 그 요약을 다음 단계의 subagent에게 전달하십시오.

<a id="chapter-8-reliability-escalation-and-recovery"></a>

## 8장: 신뢰성, 에스컬레이션, 복구

<a id="81-escalation-and-human-in-the-loop"></a>

### 8.1 에스컬레이션과 human-in-the-loop

다음의 경우 에스컬레이션하십시오:

- 고객이 명시적으로 사람을 요청할 때
- 정책이 **모호하고** 명확한 규칙이 적용되지 않을 때
- 에이전트가 여러 번 시도한 후에도 진전이 없을 때(결정적 루프 감지)
- 동작이 되돌릴 수 없을 때(삭제, 임계값을 넘는 환불)
- 출처들이 프로그래밍 방식으로 해결할 수 없는 방식으로 상충할 때

다음의 이유만으로는 에스컬레이션하지 마십시오:

- 고객이 불만스러워 보일 때(감정은 트리거가 아님)
- 모델이 스스로 보고한 신뢰도가 낮을 때(**신뢰도 점수는 보정이 잘 되어 있지 않으며**, 시험은 이 함정을 이름을 들어 출제함)
- 작업이 복잡하지만 명확한 정책 범위 안에 있을 때

멘탈 모델: **복잡성은 에이전트의 일이고, 모호함은 사람의 일입니다.** handoff는 구조화됩니다: 상태, 기록 요약, 시도한 내용, 에스컬레이션이 발생한 이유.

지원 시나리오에서는 세 가지 세부 사항이 나옵니다:

- **사람을 명시적으로 요청하면 즉시 들어줍니다**, 먼저 조사하지 않고. 단지 불만스러운 고객은 사례가 단순하다면 공감 표현과 해결책을 받으며, 다시 요청하면 에스컬레이션합니다.
- **정책의 침묵은 모호함으로 간주됩니다.** 정책이 자사 사이트의 가격 조정만 다루는데 고객이 다른 매장 가격에 맞춰 달라고 요청한다면, 사람이 처리할 사례입니다.
- **일치하는 고객이 여러 명이면 질문을 하나 더 합니다.** 주문 번호나 우편번호 같은 다른 식별자를 요청하십시오. 가장 가능성 높은 일치를 고르는 것이 함정입니다.

이 기준들을 두 가지 결과의 예시 몇 개와 함께 system prompt에 넣으십시오.

<a id="82-error-propagation-in-chains"></a>

### 8.2 체인에서의 오류 전파

메커니즘은 2.5장에서 다루었습니다. 오케스트레이션 수준의 규칙: 부분 결과를 보존하고(네 개 중 세 개의 성공한 스캔은 여전히 가치가 있음), coordinator에게 복구 결정을 내릴 수 있는 구조화된 컨텍스트를 제공하며, 하나의 실패가 무관한 subagent로 연쇄되지 않게 하십시오.

<a id="83-crash-recovery"></a>

### 8.3 크래시 복구

장시간 실행되는 에이전트는 **manifest 파일**에 체크포인트를 기록합니다: 완료된 단계, 대기 중인 단계, 중간 결과, 타임스탬프. 재시작 시 coordinator는 manifest를 새 프롬프트에 로드하고 체크포인트에서 재개합니다. 이를 뒷받침하는 두 가지 속성:

- **멱등성(Idempotency)**: 중복 부작용 없이 재실행해도 안전한 도구 호출로, 체크포인트에서 다시 실행해도 무해합니다.
- **Circuit breaker**: 도구가 N번 연속 실패하면 재시도를 멈추고, 대체 수단으로 전환하며, 쿨다운 후 재설정합니다.
- **Graceful degradation**: 중요하지 않은 도구의 실패는 출력 범위를 좁혀야 하며("결과에는 이용할 수 없었던 보안 스캔이 제외됨"), 결코 워크플로를 중단해서는 안 됩니다.

<a id="84-coverage-annotations"></a>

### 8.4 커버리지 주석

에이전트가 많은 항목(검토한 파일, 스캔한 저장소, 처리한 문서)에 걸친 작업을 보고할 때, 침묵을 신뢰하지 말고 명시적인 커버리지 주석을 요구하십시오:

```json
{
  "reviewed": ["auth.py", "sessions.py", "tokens.py"],
  "skipped": [
    { "file": "legacy_crypto.py", "reason": "exceeds single-pass size; queued for focused pass" }
  ],
  "coverage": "3 of 4 files"
}
```

주석이 없으면 "감사에서 문제가 발견되지 않음"과 "실제로 실행된 감사의 60%에서 문제가 발견되지 않음"을 구별할 수 없으며, 이것이 시험이 묻는 실패입니다. 같은 원칙이 2.5장의 구조화된 부분 실패 응답을 만들었으며, 커버리지 주석은 이를 오류에서 정상 작동으로 확장합니다.

<a id="85-provenance"></a>

### 8.5 출처 추적(Provenance)

여러 출처에서 종합할 때: 모든 주장을 그 출처(URL, 문서, 발췌문, 날짜)에 매핑하십시오. 출처가 상충할 때는 두 값 모두에 출처를 표시하고 충돌을 드러내십시오. 조용히 하나를 고르는 것이 출제되는 안티패턴입니다. 인용, 의역, 추론을 구분하고, 최신성을 추적하십시오.

출처 표시는 대개 요약 단계에서 사라지므로, 이를 형식의 일부로 만드십시오: 각 subagent는 주장, 출처, 발췌문, 날짜를 별도 필드로 반환하고, 이후의 모든 단계가 이를 유지합니다. 날짜가 중요한 이유는 서로 다른 해의 두 수치가 모순처럼 보이지만 실제로는 시간에 따른 변화일 수 있기 때문입니다. 최종 보고서에서는 확립된 결과와 논쟁 중인 결과를 분리하고, 각 유형의 내용에 맞는 형식을 부여하십시오: 수치는 표로, 사건은 산문으로, 기술적 결과는 목록으로.

<a id="86-quality-assurance-beyond-the-average"></a>

### 8.6 평균을 넘어서는 품질 보증

97%의 전체 정확도가 드문 문서 유형에서의 완전한 실패를 가릴 수 있습니다: 입력의 90%가 쉽다면, 어려운 10%는 편안한 평균 뒤에서 완전히 실패하고 있을 수 있습니다. 출제되는 답은 **층화 샘플링**입니다: 문서 유형별 그리고 필드별로 샘플링하고, 층별로 임계값을 설정하며, 신뢰도가 낮은 추출은 조용히 수용하지 말고 사람의 검토로 보내십시오.

여기서 신뢰도는 한 가지 조건하에 유용합니다. 모델이 각 필드에 점수를 매기게 한 다음, 레이블이 지정된 검증 세트에 맞춰 검토 임계값을 설정하여 해당 필드에서 0.9가 실제로 무엇을 의미하는지 알 수 있게 하십시오. 고신뢰도 그룹도 계속 샘플링하십시오: 다른 누구도 보고 있지 않으므로 새로운 유형의 오류가 몇 주 동안 거기 머물 수 있습니다. 사람의 검토를 줄이기 전에 문서 유형별, 필드별 정확도를 확인하십시오.

---

<a id="part-ii-exam-domain-notes"></a>

# Part II: 시험 도메인 노트

복습 중심의 요약입니다. 각 도메인은 알아야 할 것(사실)과 할 수 있어야 할 것(판단)을 나열한 다음, 해당 도메인의 안티패턴을 제시합니다.

<a id="domain-1-agentic-architecture--orchestration-27"></a>

## 도메인 1: Agentic Architecture & Orchestration (27%)

**알아야 할 것:** agentic loop와 `stop_reason`의 의미, hub-and-spoke 규칙(격리된 컨텍스트, 명시적 데이터 전달, coordinator를 통한 통신), 병렬 대 순차 대 하이브리드 실행, 고정 대 동적 분해, 상태 머신 모델링, `--resume` 대 `fork_session` 대 요약을 가진 새 세션, `AgentDefinition`과 `allowedTools`의 `Task`(현재 `Agent`) 도구, 호출을 게이트하거나 결과를 정규화하는 hook, 토큰 예산 메커니즘(~80%에서 소프트 경고, 프로그래밍 방식의 하드 스톱).

**할 수 있어야 할 것:** 반복 상한이 아닌 의미에 따라 종료되는 루프 설계, subagent에게 진정으로 필요한 컨텍스트 결정, 데이터 의존성에 따라 병렬 또는 순차 선택, 과도한 분해와 너무 좁은 분할 인식, 선행 조건이 실행될 때까지 단계 차단, 토큰 예산을 모델의 통제 밖에 배치.

**안티패턴:** 종료 여부를 위해 산문을 파싱하기, 반복 상한을 주된 중단 수단으로 쓰기, coordinator의 전체 컨텍스트를 subagent와 공유하기, 도구 순서를 강제하기 위한 few-shot 예시, 하나의 subagent 실패가 연쇄되도록 두기.

<a id="domain-2-tool-design--mcp-integration-18"></a>

## 도메인 2: Tool Design & MCP Integration (18%)

**알아야 할 것:** description이 라우팅 메커니즘이라는 점, 4-5개 도구라는 최적 지점과 ~18개 이상에서의 성능 저하, 세 가지 `tool_choice` 값, isRetryable 오류 분류 체계와 MCP `isError` 플래그, `.mcp.json`(project, 커밋됨) 대 `~/.claude.json`(user, 개인), `${ENV_VAR}` secret 확장, MCP tools 대 resources 대 prompts, 내장 도구의 용도.

**할 수 있어야 할 것:** 목적, 파라미터, 경계, 예시, 오류 동작을 갖춘 description 작성, 오류의 재시도 가능성 분류, 부분 결과를 포함한 구조화된 오류 응답 설계, 접근 실패와 빈 결과 구분, 요구 사항에 맞는 올바른 MCP 기능 유형 선택, 겹치는 도구의 이름 변경 또는 분리.

**안티패턴:** 도구 이름으로 라우팅하기, 18개 이상의 도구를 가진 만능 에이전트, 커밋된 설정의 원문 secret, 일반적인 "error occurred" 응답, 빈 결과를 성공으로 처리하기.

<a id="domain-3-claude-code-configuration--workflows-20"></a>

## 도메인 3: Claude Code Configuration & Workflows (20%)

**알아야 할 것:** CLAUDE.md 계층 구조와 어느 수준이 버전 관리되는지, 사용자 설정에 팀 표준을 넣는 함정, `.claude/rules/` 경로 범위 지정, skill frontmatter(`context: fork`, `allowed-tools`, `argument-hint`), 강제 설정으로서의 permission 규칙(deny, 그다음 ask, 그다음 allow)과 hook, hook 이벤트와 그 `settings.json` 구문, Plan Mode 기준과 Explore subagent, headless 플래그(`-p`, `--output-format json`, `--json-schema`, 제한용 `--tools`, 사전 승인용 `--allowedTools`, 상한용 `--max-turns`와 `--max-budget-usd`, 대체용 `--system-prompt`와 확장용 `--append-system-prompt`), 코드 리뷰 전용 `REVIEW.md`.

**할 수 있어야 할 것:** 규칙을 올바른 계층 수준에 배치, 요구 사항을 선호(CLAUDE.md), 금지(deny 규칙), 매번 실행되어야 하는 동작(hook)으로 분류, glob 규칙과 디렉터리 CLAUDE.md 중 선택, skill의 도구를 최소 권한으로 제한, 변경의 형태에 따라 Plan Mode 대 직접 실행 결정, 비대화형을 유지하고 턴 또는 지출 상한에서 스스로 멈추며 새로운 결과만 보고하는 CI 리뷰 구성.

**안티패턴:** `~/.claude/CLAUDE.md`의 팀 표준, hook이 필요한 곳에 CLAUDE.md 지침 사용, 도구 제한이 없는 skill, `-p` 없이 또는 상한 없이 실행하는 CI 호출, 생성 세션에서의 자기 리뷰.

<a id="domain-4-prompt-engineering--structured-output-20"></a>

## 도메인 4: Prompt Engineering & Structured Output (20%)

**알아야 할 것:** 명시적이고 검증 가능한 기준의 원칙, few-shot의 범위(형식과 추론은 가능, 준수는 불가), prompt chaining 단계, nullable/unclear/other 스키마 설계, 검증-재시도 루프의 입력, 실행 오류 대 정보 공백, Batch 대 실시간 전체 표, false positive가 개발자 신뢰에 미치는 영향, 다중 인스턴스 리뷰의 근거.

**할 수 있어야 할 것:** 모호한 지침을 검증 가능한 기준으로 재작성, 부정 예시를 포함한 2-4개 예시의 few-shot 세트 구성, 누락되고 모호한 데이터에도 견디는 스키마 설계, 재시도 프롬프트 구성, 충돌을 드러내는 필드 추가(`stated_total` 옆의 `calculated_total`), 워크로드를 Batch와 실시간 사이에 올바르게 라우팅하고 제출 빈도 산출, 편향 없는 리뷰 구성.

**안티패턴:** 지시로서의 "보수적으로/철저히", 순서를 위한 few-shot, 없는 데이터를 만들어 내려는 재시도, 기다리는 사용자 뒤의 Batch, 프롬프트만으로 JSON 형식 지정, 탈출 값이 없는 enum.

<a id="domain-5-context-management--reliability-15"></a>

## 도메인 5: Context Management & Reliability (15%)

**알아야 할 것:** lost-in-the-middle과 그 완화책, 잘라내기, 제거, 점진적 요약과 그것이 흐리는 것, sliding window와 그것이 버리는 것, 도구 정의가 소모하는 컨텍스트, 핵심 사실 블록, scratchpad, subagent 오프로딩, 저하 신호, 에스컬레이션 트리거와 비트리거, manifest 기반 크래시 복구, 멱등성, circuit breaker, graceful degradation, 주장-출처 provenance, 날짜와 충돌 주석, 레이블된 데이터로 보정된 신뢰도 점수, 층화 대 무작위 샘플링.

**할 수 있어야 할 것:** 중요한 사실이 앞에 오도록 프롬프트 재구성, 행동 신호로부터 저하 감지, 감정이나 자기 신뢰도가 아닌 모호함과 비가역성에 반응하는 에스컬레이션 정책 작성, 여러 고객이 일치할 때 다른 식별자 요청, 체크포인트 manifest 설계, 전체 지표가 가리는 층별 품질 뷰 노출.

**안티패턴:** 주의 문제의 해결책으로서의 "더 큰 context window", 긴 워크플로에서 상태 저장 없음, 층화 없는 전체 정확도, 부분 결과 폐기, 출처 간 조용한 충돌 해소.

---

<a id="part-iii-exam-preparation"></a>

# Part III: 시험 준비

<a id="the-preparation-ladder"></a>

## 준비 사다리

순서대로 다섯 단계입니다. 각 단계는 이전 단계 위에 쌓이며, 무료 단계만으로도 놀라울 만큼 멀리 갈 수 있습니다. Anthropic은 시험이 Pearson VUE로 이전되면서 공식 모의시험을 폐지했으며, 공식 시험 가이드의 샘플 문제가 남아 있는 전부입니다.

| 단계 | 자료 | 비용 |
|------|----------|------|
| 1. 용어 익히기 | [Anthropic Partner Academy 강좌](https://claude.com/partners), 공식 시험 가이드, 그리고 참고 자료에 정리된 [Claude Academy 강좌](https://academy.claude.com/courses) | 무료 |
| 2. 원천 자료로 가기 | [Claude Developer Platform 문서](https://platform.claude.com/docs)(API, tool use, Agent SDK, MCP)와 [Claude Code 문서](https://code.claude.com/docs) | 무료 |
| 3. 첫 번째 점검 | 이 저장소의 [해설이 포함된 30개 연습 문제](./ko-practice-questions.md) | 무료 |
| 4. 전체 점검 | 정확한 도메인 비중으로 구성된 Preporato의 [시나리오 형식 전체 길이 모의고사 6회와 500장 플래시카드 덱](https://preporato.com/certificates/claude-certified-architect), 페이지에서 무료 샘플 문제를 먼저 풀어 볼 수 있음 | 유료 |
| 5. 실습으로 증명하기 | [자동 채점되는 12개의 구축-제출 프로젝트](https://preporato.com/certificates/claude-certified-architect): agentic loop, hub-and-spoke 시스템, MCP 서버, 추출 파이프라인 | 유료 |

1-3단계는 비용이 들지 않으며 현재 위치를 정직하게 알려 줍니다. 4-5단계는 그들이 드러낸 격차를 메우는 방법입니다.

<a id="the-golden-rule-and-five-mental-models"></a>

## 황금률과 다섯 가지 멘탈 모델

**황금률: 프로그래밍 방식의 강제가 프롬프트 기반 지침을 이긴다.** 둘 다 등장하는 문제에서는 메커니즘(hook, 게이트, 스키마 검증, 재시도 루프, 하드 스톱)이 지시를 이깁니다. 프롬프트는 확률적이고, 메커니즘은 결정적입니다. 어떤 동작이 반드시 항상 일어나야 한다면, 답은 결코 "system prompt에 추가하라"가 아닙니다.

선택지를 평가하기 위한 다섯 가지 멘탈 모델:

1. **결정성 테스트.** 이 해결책이 조용히 실패할 수 있는가? 그렇다면 프로그래밍 방식의 강제가 필요합니다.
2. **격리 원칙.** 이 subagent에게 이 모든 컨텍스트가 필요한가? 최소한의 필요 컨텍스트가 거의 항상 정답입니다.
3. **복구 질문.** 아무도 보지 않는 새벽 3시에 이것이 실패하면 시스템이 복구할 수 있는가? 구조화된 오류, 부분 결과, 체크포인트가 있는 답을 선호하십시오.
4. **주의 예산.** 중요한 정보가 컨텍스트 중간에 묻혀 있는가? "모든 것을 한 번에 처리"는 통합 단계가 있는 집중된 패스에 집니다.
5. **보정 점검.** 이것이 Claude가 자신의 신뢰도나 품질을 평가하는 데 의존하는가? 외부 검증과 결정적 임계값으로 대체하십시오.

<a id="the-seven-anti-patterns"></a>

## 일곱 가지 안티패턴

| 안티패턴 | 틀린 이유 | 올바른 접근 |
|--------------|-----------|------------------|
| 도구 순서를 위한 few-shot 예시 | 순서는 준수의 문제이고, few-shot은 확률적임 | Hook, 게이트, 오케스트레이션 |
| 에스컬레이션을 위한 자기 보고 신뢰도 | 보정이 잘 되어 있지 않음 | 결정적 임계값과 규칙 트리거 |
| 사용자 대면 차단 흐름에 Batch API | SLA 없음, 최대 24시간 | 스트리밍을 사용하는 Real-time API |
| 더 큰 컨텍스트 = 더 나은 주의 | Lost-in-the-middle은 지속됨 | 집중된 패스, 핵심 사실을 앞에 |
| 실패 시 조용한 빈 결과 | 복구 가능성 차단 | 부분 결과를 포함한 구조화된 오류 컨텍스트 |
| 하나의 에이전트에 모든 도구 | ~18개 도구부터 선택 정확도 저하 | 범위가 제한된 4-5개 도구, subagent로 분할 |
| 프롬프트만으로 JSON 형식 지정 | 확률적, 잘못된 출력 가능 | 스키마 강제 출력(structured outputs 또는 스키마로 정의된 도구)과 값 검증 |

<a id="critical-distinctions"></a>

## 핵심 구분

| A | B | 차이 |
|---|---|----------------|
| `stop_reason: end_turn` | `stop_reason: tool_use` | 완료 대 루프 계속 |
| `tool_choice: any` | `tool_choice: auto` | 반드시 어떤 도구든 호출 대 텍스트로 답할 수 있음 |
| `~/.claude/CLAUDE.md` | `.claude/CLAUDE.md` | 개인 대 팀(버전 관리됨) |
| `context: fork` | 기본 skill 컨텍스트 | 격리된 subagent 대 메인 대화 |
| 구문 오류 | 의미 오류 | 스키마는 전자를 고치고, 리뷰는 후자를 잡음 |
| `isRetryable: true` | `isRetryable: false` | 일시적 대 검증/권한/로직 |
| Batch API | Real-time API | 50% 저렴, 최대 24시간, SLA 없음 대 즉시 |
| Plan Mode | 직접 실행 | 다중 파일/아키텍처 대 단일 파일/명백함 |
| Hook과 deny 규칙 | CLAUDE.md 지시 | 결정적 대 확률적 |
| `--append-system-prompt` | `--system-prompt` | 기본 프롬프트에 추가 대 대체 |
| `REVIEW.md` | `CLAUDE.md` | 코드 리뷰만 읽음 대 모든 세션에서 로드 |
| 층화 샘플링 | 무작위 샘플링 | 유형별 실패를 잡음 대 가림 |
| `--resume` | `fork_session` | 같은 세션 계속 대 독립 분기 |
| 접근 실패 | 유효한 빈 결과 | 서로 다른 복구를 요구하는 서로 다른 실패 |
| 토큰 하드 스톱 | 토큰 소프트 경고 | 프로그래밍 방식 중단 대 마무리 지시 |

<a id="exam-day-strategy"></a>

## 시험 당일 전략

**시간.** 120분, 60문항이므로 평균 2분입니다. 네 개의 시나리오는 무작위로 정해지므로 선택할 것이 없습니다: 각 시나리오에 약 25분을 배정하고, 첫 문제 전에 시나리오 소개를 한 번 제대로 읽으며, 마지막 15분은 표시해 둔 문항을 위해 남겨 두십시오. 답은 확실한 오류가 있을 때만 바꾸십시오.

**문항마다** 선택지를 읽기 전에 세 가지를 파악하십시오: 어떤 도메인을 시험하는지, 올바른 접근을 묻는지 안티패턴을 묻는지, 그리고 황금률이 적용되는지.

**이름 붙은 함정 패턴.** 메커니즘이 있는데 "system prompt를 업데이트하여 항상...". 주의 문제에 "context window를 늘려라". 에스컬레이션에 "Claude의 신뢰도 점수를 사용하라". 순서 준수에 "few-shot 예시를 더 추가하라". 층화 없이 "97% 정확도가 작동을 증명한다".

<a id="worked-questions"></a>

## 풀이 예제 문제

시험 스타일의 새로운 문제 열두 개와 그 추론입니다. (이 가이드를 위해 작성된 문제이며, 시간 제한이 있는 전체 길이 연습은 참고 자료에 링크되어 있습니다.)

**문제 1.** agentic loop가 모호한 작업에서 때때로 끝없이 실행됩니다. 팀원이 해결책으로 `max_iterations = 15`를 제안합니다. 가장 강력한 반론은 무엇입니까?

- A) 복잡한 작업에 15회 반복은 너무 적으므로 상한을 훨씬 높게 설정해야 한다
- B) 루프는 Claude의 응답 텍스트가 작업 완료를 말하는지 확인해야 한다
- C) 이와 같은 프로덕션 루프에서는 토큰 예산이 이미 반복 상한을 불필요하게 만든다
- D) 상한은 증상을 다룰 뿐이며, `stop_reason`이 루프를 끝내고 상한은 안전망이어야 한다

**정답: D.** 루프의 주된 계약은 `stop_reason`입니다. 반복 상한은 정당한 보조 장치이지만 주된 메커니즘으로는 부적절합니다. A는 숫자를 논하며 원칙을 놓치고, B는 산문 파싱 안티패턴이며, C는 상호 보완적인 두 안전망을 혼동합니다.

**문제 2.** 지원 에이전트는 환불이 $500를 초과할 때마다 사람에게 넘겨야 합니다. 이 규칙은 어디에 있어야 합니까?

- A) 환불 도구가 실행되기 전에 금액을 확인하는 프로그래밍 방식의 게이트
- B) system prompt: "Always escalate any refund above $500 to a human agent"
- C) $600 환불이 올바르게 에스컬레이션되는 것을 보여 주는 few-shot 예시
- D) 환불 도구의 description, 받는 파라미터 옆에

**정답: A.** "~할 때마다"는 준수를 의미하며, 준수는 메커니즘으로 강제됩니다(환불 도구 실행 전 코드에서의 검사, `PreToolUse` hook과 같은 개념). B와 C는 확률적이며, D는 선택을 개선하지만 임계값을 강제할 수 없습니다.

**문제 3.** Claude는 모든 추출에서 엄격한 스키마와 일치하는 유효한 JSON을 반환해야 합니다. 어떤 조합이 형식을 보장합니까?

- A) 스키마를 붙여 넣고 정확히 따르라고 지시한 system prompt
- B) 문서 유형마다 하나씩, 올바른 형식의 출력을 보여 주는 few-shot 예시
- C) structured outputs 같은 스키마 강제 출력과 값 검증
- D) 모델이 답하기 전에 JSON을 확인하도록 더 높은 effort 수준

**정답: C.** 스키마 강제(structured outputs, 또는 JSON 스키마로 정의하고 허용되는 모델에서 강제한 추출 도구)는 구문 오류를 제거하고, 검증은 잘못된 값처럼 스키마가 잡지 못하는 것을 잡습니다. A, B, D는 확률적입니다.

**문제 4.** 문서 추출 파이프라인이 일부 문서에서 `revenue` 필드의 검증에 계속 실패합니다. 조사해 보니 해당 문서에는 실제로 매출 수치가 없습니다. 해결책은?

- A) 실패로 표시하기 전에 실패한 문서를 최대 다섯 번 재시도한다
- B) `revenue`를 nullable로 만들고, 다운스트림 로직이 부재를 처리하게 한다
- C) 매출이 올바르게 추출되는 것을 보여 주는 few-shot 예시를 추가한다
- D) 수치를 찾을 수 있는 더 뛰어난 모델로 해당 문서를 보낸다

**정답: B.** 이것은 정보 공백입니다. 재시도(A)와 예시(C)는 원문에 없는 데이터를 만들 수 없고, 더 강한 모델(D)도 마찬가지입니다. 스키마가 현실을 흡수해야 합니다.

**문제 5.** coordinator가 네 개의 저장소 스캐너를 병렬로 생성합니다. 하나가 타임아웃됩니다. 실패한 스캐너의 어떤 반환값이 시스템에 가장 도움이 됩니까?

- A) 병합 단계가 실패로 방해받지 않도록 빈 결과 목록
- B) 누군가 조사할 수 있도록 전체 감사를 중단시키는 예외 발생
- C) 결과 대신 null과 함께 "Scan failed" 메시지
- D) 구조화된 오류: 타임아웃, 시도한 내용, 완료한 파일, 재시도 옵션

**정답: D.** 부분 결과와 컨텍스트(예: 스캔을 마친 120개 중 47개 파일)는 정보에 기반한 복구 결정을 가능하게 합니다. A는 빈 결과를 성공으로 처리하는 것이고, C는 컨텍스트 없는 실패이며, B는 성공한 세 개의 스캔을 버립니다.

**문제 6.** 연구 보조 도구가 질문마다 25개의 구절을 검색하여 하나의 프롬프트로 모두 보냅니다. 검토자들은 결정적인 구절이 12번째 위치쯤에 있을 때 그것을 자주 놓친다는 것을 발견합니다. 어떤 변경이 원인을 해결합니까?

- A) 이런 질문에 대해 더 큰 context window를 가진 모델로 옮긴다
- B) 결정적인 구절이 포함될 가능성이 높아지도록 50개로 늘린다
- C) 구절을 재순위화하여 가장 좋은 몇 개만 보내고, 질문을 그 뒤에 둔다
- D) system prompt에 모든 구절을 똑같이 주의 깊게 읽으라고 지시한다

**정답: C.** 구절은 검색된 다음 중간에서 사라지므로, 해결책은 더 적은 구절을 더 좋은 위치에 두는 것입니다. A는 공간을 늘릴 뿐 주의 곡선은 그대로 두고, B는 구절을 더 깊이 묻으며, D는 뒷받침하는 메커니즘이 없는 요청입니다.

**문제 7.** 야간 컴플라이언스 작업이 40,000개의 지원 대화 기록을 요약합니다. 비용이 관심사이며, 아침 전에는 아무도 결과를 읽지 않습니다. 어떤 전달 메커니즘을 사용합니까?

- A) 대화 기록마다 `custom_id`를 붙인 Batch API
- B) 지시에 prompt caching을 적용한 real-time API
- C) 밤사이 더 빨리 끝내기 위해 스트리밍을 사용하는 real-time API
- D) 대화 기록을 순서대로 처리하는 agentic loop

**정답: A.** 야간, 대량, 기다리는 사람 없음: SLA 없이 50% 절약되는 Batch가 정확히 맞으며, `custom_id`로 결과를 다시 매핑합니다. B와 C는 아무도 쓰지 않는 지연 시간을 위해 실시간 가격을 지불하고, D는 필요 없는 곳에 오케스트레이션을 추가합니다.

**문제 8.** 긴 코드 조사를 30분 진행한 후, Claude가 이미 실행한 검색을 다시 실행하고 읽은 파일을 인용하는 대신 "이런 코드베이스의 일반적인 패턴"을 설명하기 시작합니다. 무슨 일이 일어나고 있으며, 올바른 대응은 무엇입니까?

- A) 모델이 환각을 일으키고 있으므로 세션을 더 큰 모델로 옮겨야 한다
- B) context window가 너무 작으므로 이 세션에서는 늘려야 한다
- C) 컨텍스트 저하: scratchpad를 사용하고, 기록을 compaction하고, 작업을 오프로딩한다
- D) 도구가 잘못 설정되었으므로 검색 도구를 처음부터 다시 등록해야 한다

**정답: C.** 반복되는 도구 호출과 일반적인 패턴을 말하는 표현은 이름 붙은 저하 신호입니다. 핵심 결과를 scratchpad에 저장하고 남은 하위 작업을 집중된 subagent로 오프로딩하십시오. B는 더 큰 컨텍스트 함정이고, A와 D는 신호를 잘못 해석합니다.

**문제 9.** 추출 시스템의 전체 정확도는 97%이지만, 한 고객이 특정 지역 형식의 구매 주문서가 일관되게 틀린다고 불만을 제기합니다. QA 프로세스에 무엇이 필요합니까?

- A) 앞으로 99%처럼 시스템 전체에 대한 더 높은 전체 정확도 목표
- B) 모든 추출이 수용되기 전에 투표하는 두 번째 모델
- C) 지역 오류가 더 자주 드러나도록 더 큰 무작위 샘플
- D) 문서 유형과 필드별 층화 샘플링, 층별 임계값

**정답: D.** 전체 수치가 유형별 실패를 가리며, 층화만이 이를 드러냅니다. A와 C는 같은 가려진 평균을 계속 측정하고, B는 측정 대상을 바꾸지 않은 채 비용만 늘립니다.

**문제 10.** 리뷰어 에이전트가 생성 에이전트가 방금 만든 코드를 평가해야 합니다. 어떤 구성이 가장 신뢰할 수 있는 리뷰를 만듭니까?

- A) 코드만 보는 새 세션, 파일별 패스와 파일 간 패스 포함
- B) 컨텍스트를 가지고 있으므로 생성 에이전트가 같은 세션에서 자신의 출력을 리뷰
- C) 생성 에이전트가 같은 세션에서, 완전히 객관적이 되라는 프롬프트와 함께 리뷰
- D) 코드와 생성 에이전트의 전체 추론을 받는 독립 세션

**정답: A.** 독립성은 생성 추론을 상속하지 않는 것을 요구하며, 파일별 패스와 통합 패스는 국소적 문제와 시스템적 문제를 모두 잡습니다. B와 C는 편향을 유지하고, D는 대화 기록을 통해 편향을 다시 들여옵니다.

**문제 11.** 컴플라이언스 팀은 어떤 개발자든, 예외 없이, Claude Code가 프로덕션 호스트를 대상으로 `curl`이 포함된 셸 명령을 절대 실행할 수 없도록 요구합니다. 어떤 구현이 요구 사항을 충족합니까?

- A) 커밋된 프로젝트 CLAUDE.md의 규칙: "Never run curl against production hosts"
- B) 각 위반을 사후에 보안 채널로 보고하는 `PostToolUse` hook
- C) 커밋된 프로젝트 설정에서 위반을 차단하는 Bash에 대한 `PreToolUse` hook
- D) 온보딩 중에 설정하는, 각 개발자 자신의 `~/.claude/CLAUDE.md`에 있는 메모

**정답: C.** "절대, 어떤 개발자든, 예외 없이"는 강제이며, 이 선택지 중 *커밋된 프로젝트* 설정의 차단 `PreToolUse` hook만이 이를 제공합니다: 스크립트가 명령을 검사하고 exit 2로 종료하거나(또는 deny 결정을 반환), 실행 전에 결정적으로 처리합니다. A는 확률적 지침이고, B는 피해가 발생한 후에 작동하며, D는 다른 누구에게도 닿지 않는 개인 scope입니다.

**문제 12.** 한 개발자가 "Claude가 기억하도록" 개인 sandbox URL과 테스트 자격 증명 경로를 프로젝트의 커밋된 CLAUDE.md에 두고 있으며, 팀원들은 그 소음에 불만을 제기합니다. 그 내용은 어디에 있어야 합니까?

- A) 관련 코드 근처, 프로젝트 하위 디렉터리의 CLAUDE.md
- B) 프로젝트 루트의 `CLAUDE.local.md`, `.gitignore`에 등록
- C) 각 세션의 system prompt, 세션 시작 시 입력
- D) 커밋된 CLAUDE.md에서 개발자의 홈 폴더로의 `@import`

**정답: B.** 개인적이고 프로젝트별인 내용에는 전용 위치가 있습니다: 프로젝트 파일과 함께 로드되고 버전 관리에서 제외되는 `CLAUDE.local.md`. A는 여전히 팀에 배포되고, C는 유지되지 않으며, D는 한 사람의 홈 디렉터리에 대한 참조를 공유 파일에 커밋하여 다른 모두에게 문제를 일으킵니다.

<a id="30-day-study-plan"></a>

## 30일 학습 계획

- **1-7일: 공식 기준선.** 고용주가 [Claude Partner Network](https://claude.com/partners)에 속해 있는지 확인하고(등록에는 회사 이메일이 필요), Partner Academy 아키텍트 강좌를 완료하고, 공식 시험 가이드를 읽고, 자신의 경험을 다섯 개 도메인에 비추어 정리하십시오.
- **8-21일: 구축.** 프로젝트를 열어 둔 채 [Claude Developer Platform 문서](https://platform.claude.com/docs)와 [Claude Code 문서](https://code.claude.com/docs)를 학습하십시오: 도구와 실제 루프를 가진 에이전트, MCP 서버, CLAUDE.md 계층 구조를 갖춘 Claude Code 설정, hook 하나, skill 하나, 그리고 headless CI 호출. 이 가이드의 Part I이 읽기 동반자입니다. 시험은 이러한 실패 모드를 직접 겪어 본 사람에게 유리합니다. 이런 구축물을 점검받고 싶다면, [실습 프로젝트](https://preporato.com/certificates/claude-certified-architect)(유료)가 자동 루브릭 채점으로 같은 영역을 다룹니다.
- **22-30일: 점검.** 이 저장소의 [30개 연습 문제](./ko-practice-questions.md)로 시작해 형식을 익힌 다음, [시간 제한이 있는 시나리오 형식 전체 길이 모의고사](https://preporato.com/certificates/claude-certified-architect)를 치르십시오. 도메인별 결과를 검토하고, 해당 Part II 노트를 다시 읽고, 마지막 며칠은 가장 약한 두 도메인에 쓰십시오. 전날 밤에는 Part III의 표와 [치트 시트](https://preporato.com/blog/claude-certified-architect-cheat-sheet-2026)를 복습하십시오.

주별로 확장된 버전: [30일 CCAR-F 학습 계획](https://preporato.com/blog/cca-f-study-plan-30-day-preparation).

<a id="pre-exam-checklist"></a>

## 시험 직전 체크리스트

모든 항목이 참이면 준비된 것입니다:

- [ ] agentic loop와 왜 `stop_reason`이(산문 파싱이나 반복 상한이 아니라) 종료를 제어하는지 설명할 수 있다
- [ ] hub-and-spoke 규칙을 안다: 격리된 컨텍스트, 명시적 데이터 전달, coordinator를 통한 통신, 격리된 실패
- [ ] 데이터 의존성에 따라 병렬 대 순차 대 하이브리드 실행을 선택할 수 있다
- [ ] 에스컬레이션 트리거(모호함, 비가역성, 명시적 요청, 진전 없음)와 비트리거(감정, 자기 보고 신뢰도)를 안다
- [ ] 도구 description이 선택을 라우팅하며, 범위가 제한된 4-5개 도구가 신뢰할 수 있는 범위임을 안다
- [ ] 세 가지 `tool_choice` 값과 그 사용 사례를 모두 말할 수 있다
- [ ] 재시도 가능성으로 오류를 분류하고 구조화된 부분 실패 응답을 설계할 수 있다
- [ ] CLAUDE.md 계층 구조, 무엇이 버전 관리되는지, 그리고 팀 설정 함정을 안다
- [ ] `.mcp.json` 대 `~/.claude.json`과 `${ENV_VAR}` secret 확장을 안다
- [ ] MCP tools, resources, prompts를 구분할 수 있다
- [ ] 요구 사항을 CLAUDE.md, deny 규칙, hook으로 분류할 수 있고, 왜 뒤의 두 가지가 보장인지 안다
- [ ] `context: fork`, `allowed-tools`, 경로 범위 규칙을 안다
- [ ] headless 플래그를 안다: `-p`, `--output-format json`, `--tools`(제한), `--allowedTools`(사전 승인), `--max-turns`와 `--max-budget-usd`(상한)
- [ ] 모호한 프롬프트 지침을 명시적이고 검증 가능한 기준으로 재작성할 수 있다
- [ ] few-shot이 형식과 추론을 가르치지만 순서를 강제할 수 없음을 안다
- [ ] 스키마가 구문 오류를 고치고, 리뷰가 의미 오류를 잡는다는 것을 안다
- [ ] nullable/unclear/other 스키마와 검증-재시도 프롬프트를 설계할 수 있다
- [ ] 재시도가 실행 오류를 고칠 뿐 정보 공백은 결코 고치지 못함을 안다
- [ ] Batch 대 실시간 전체 표와 양방향 함정을 모두 안다
- [ ] 왜 독립적인 리뷰 세션이 자기 리뷰보다 나은지 안다
- [ ] lost-in-the-middle과 그 완화책을 설명할 수 있다
- [ ] sliding window가 무엇을 버리는지, 그리고 도구 정의가 매 요청마다 컨텍스트를 사용한다는 것을 안다
- [ ] 컨텍스트 저하를 감지하고 scratchpad, compaction, 오프로딩으로 해결할 수 있다
- [ ] 멱등성 있는 도구로 manifest 기반 크래시 복구를 설계할 수 있다
- [ ] 왜 전체 정확도가 유형별 실패를 가리는지, 그리고 층화 샘플링이 이를 어떻게 고치는지 안다
- [ ] 일곱 가지 안티패턴과 다섯 가지 멘탈 모델을 완벽히 숙지했다
- [ ] 시간 제한이 있는 전체 길이 모의고사를 최소 두 번 치르고 틀린 문제를 모두 검토했다

<a id="resources"></a>

## 참고 자료

**공식(무료):**
- Anthropic Partner Academy의 [Claude Certified Architect - Foundations](https://anthropic-partners.skilljar.com/claude-certified-architect-foundations-certification): 시험 가이드, 준비 강좌, 등록
- [Claude Developer Platform 문서](https://platform.claude.com/docs)(API, agent, tool use, MCP)와 [Claude Code 문서](https://code.claude.com/docs)
- 이 시험의 도메인에 대응시킨 Claude Academy 강좌(anthropic.skilljar.com을 대체한 Anthropic의 무료 강좌 사이트):
  - [Claude Code 101](https://academy.claude.com/courses/claude-code-101)과 [Claude Code in Action](https://academy.claude.com/courses/claude-code-in-action): 20%의 Claude Code 도메인
  - [Introduction to Model Context Protocol](https://academy.claude.com/courses/introduction-to-model-context-protocol)과 [MCP: Advanced Topics](https://academy.claude.com/courses/model-context-protocol-advanced-topics): 18%의 도구 설계와 MCP 도메인
  - [Introduction to subagents](https://academy.claude.com/courses/introduction-to-subagents)와 [Introduction to agent skills](https://academy.claude.com/courses/introduction-to-agent-skills): 오케스트레이션과 Claude Code 설정
  - [Building with the Claude API](https://academy.claude.com/courses/building-with-the-claude-api): 다른 모든 것의 기반이 되는 API

**무료 아티클(preporato.com):**
- [CCAR-F 완벽 가이드](https://preporato.com/blog/claude-certified-architect-complete-guide-2026) · [치트 시트](https://preporato.com/blog/claude-certified-architect-cheat-sheet-2026) · [도메인 분석](https://preporato.com/blog/cca-f-exam-domains-complete-breakdown-2026) · [시험 형식](https://preporato.com/blog/cca-f-exam-format-structure-what-to-expect) · [첫 응시에 합격하는 법](https://preporato.com/blog/how-to-pass-cca-f-first-attempt-2026) · [응시 데이터로 본 가장 어려운 주제](https://preporato.com/blog/hardest-cca-f-exam-topics-practice-attempt-data-2026)
- 기술 가이드: [hooks](https://preporato.com/blog/claude-code-hooks-explained-cca-f-guide) · [subagent 오케스트레이션](https://preporato.com/blog/claude-code-subagents-orchestration-patterns-cca-f) · [MCP 도구 설계](https://preporato.com/blog/mcp-tool-design-best-practices-cca-f) · [MCP 아키텍처](https://preporato.com/blog/model-context-protocol-mcp-architecture-guide-2026) · [구조화된 출력](https://preporato.com/blog/structured-output-prompt-engineering-claude-cca-f) · [CLAUDE.md 컨텍스트 관리](https://preporato.com/blog/claude-md-context-management-best-practices-2026) · [permission 우선순위](https://preporato.com/blog/claude-code-permissions-settings-precedence-guide)

**연습:**
- 이 저장소의 [해설이 포함된 30개 연습 문제](./ko-practice-questions.md)(무료)
- [Preporato의 CCAR-F 페이지](https://preporato.com/certificates/claude-certified-architect): 무료 샘플 문제로 시작한 다음 아래의 전체 모의고사로
- (유료) 정확한 도메인 비중으로 구성된 [시나리오 형식 전체 길이 모의고사 6회와 500장 플래시카드 덱](https://preporato.com/certificates/claude-certified-architect)
- (유료) [12개의 실습 프로젝트](https://preporato.com/certificates/claude-certified-architect): 루브릭에 따라 자동 채점되는 구축-제출 과제(agentic loop, hub-and-spoke 시스템, MCP 서버, 추출 파이프라인)

---

*Anthropic과 제휴 관계가 없습니다. 시험 세부 사항은 2026년 12월 기준 프로그램을 반영하며, Partner Academy가 공식 기준입니다. 오류를 발견하셨나요? [Issue를 열어 주세요](https://github.com/preporato/claude-certification-guide/issues).*
