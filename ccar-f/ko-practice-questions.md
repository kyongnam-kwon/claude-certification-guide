<a id="ccar-f-practice-questions"></a>

# CCAR-F 연습 문제

**Claude Certified Architect - Foundations**(CCAR-F)를 위한 연습 문제 30개입니다. 이 저장소를 위해 작성했으며, 시험의 5개 도메인에 공식 비중에 따라 분배했습니다. 실제 시험과 마찬가지로 각 문제의 정답은 하나입니다.

처음 8개 문제는 이 저장소를 위해 작성한 두 개의 연습 시나리오로 묶여 있어, 실제 시험이 문제를 묶는 방식을 따릅니다. 실제 시험은 공식 가이드의 6개 시나리오 중 4개를 무작위로 선택해 출제합니다.

해설을 열기 전에 먼저 답을 고르세요.

**시간을 재며 풀어 보고 싶다면?** [Preporato의 CCAR-F 페이지](https://preporato.com/certificates/claude-certified-architect)에서 무료 샘플 문제와 시험 형식의 실전 길이 시간제 모의고사를 제공하며, 도메인별 점수도 확인할 수 있습니다.

| 도메인 | 시험 비중 | 이 문서의 문제 수 |
|---|---|---|
| Agentic Architecture & Orchestration | 27% | 8 |
| Tool Design & MCP Integration | 18% | 5 |
| Claude Code Configuration & Workflows | 20% | 6 |
| Prompt Engineering & Structured Output | 20% | 6 |
| Context Management & Reliability | 15% | 5 |

---

<a id="scenario-1-retail-support-coordinator"></a>

## 시나리오 1: 소매업체 지원 coordinator

> 한 소매업체의 지원 시스템은 각 고객 대화를 받아 세 개의 subagent에 위임하는 coordinator 에이전트를 사용합니다. 읽기 전용 주문 도구를 가진 주문 조회 에이전트, 환불을 실행할 수 있는 환불 에이전트, 반품 정책 지식 베이스를 검색하는 정책 에이전트입니다. 회사 정책: \$250를 초과하는 환불은 사람의 승인이 필요하며, 고객은 7일 이내에 열려 있는 대화로 돌아올 수 있습니다.

<a id="question-1"></a>

### 문제 1

*Agentic Architecture & Orchestration*

환불 에이전트는 자격 여부를 판단하기 위해 주문 총액, 구매일, 고객이 밝힌 사유가 필요합니다. coordinator는 작업을 위임할 때 무엇을 포함해야 할까요?

- **A.** 환불 에이전트가 고객에게 주문 세부 정보를 다시 말해 달라고 요청하라는 지시
- **B.** 원본 대화 기록 전체와 이전의 모든 도구 출력, 환불 에이전트가 판단에서 아무것도 놓치지 않도록
- **C.** 필요한 구체적 사실을 위임 prompt에 명시: 주문 id, 총액, 구매일, 밝힌 사유
- **D.** 추가로 아무것도 필요 없음, subagent는 coordinator의 대화 기록을 직접 읽을 수 있기 때문

<details>
<summary>정답</summary>

**C.** hub-and-spoke 설계에서 subagent는 자신만의 context window로 시작하며 coordinator가 전달한 것만 볼 수 있으므로, 필요한 최소한의 context를 명시적으로 전달하는 C가 올바른 설계입니다. D는 존재하지 않는 상속을 가정합니다. B는 판단에 필요 없는 자료에 토큰과 주의력을 낭비하며, 이것이 lost-in-the-middle 오류가 시작되는 지점입니다. A는 coordinator가 이미 가진 사실로 메울 수 있는 공백을 고객에게 떠넘깁니다.

</details>

<a id="question-2"></a>

### 문제 2

*Context Management & Reliability*

에이전트가 열려 있는 대화들을 처리하고 있습니다. 다음 중 사람 상담원에게 handoff해야 하는 상황은 무엇일까요?

- **A.** 고객의 질문에 답하려면 도구 호출 세 번과 정책 조회 두 번이 필요함
- **B.** 고객이 한 주문에 대해 \$400 환불을 요청했고, 반품 정책이 이를 명확히 허용함
- **C.** 보장 대상인 \$120 환불에 대한 판단에서 모델이 0.62의 신뢰도 점수를 보고함
- **D.** 고객이 대문자로 글을 쓰며 보장 대상인 \$90 환불에 대해 몹시 화가 났다고 말함

<details>
<summary>정답</summary>

**B.** \$400 환불은 \$250 승인 기준을 넘으므로, 정책이 반품을 허용하더라도 handoff는 필수입니다(B). 요청이 명확한 정책 범위 안에 있다면 감정(D)만으로는 handoff 사유가 되지 않으며, 에이전트는 불만을 인정하고 문제를 해결할 수 있습니다. 자체 보고한 신뢰도(C)는 보정이 잘 되어 있지 않아 신뢰할 수 없는 기준입니다. 추가 조회(A)는 에이전트가 해야 할 일입니다. 또 하나의 상시 handoff 사유는 사람과 연결해 달라는 명시적 요청이며, 에이전트는 이를 즉시 따릅니다.

</details>

<a id="question-3"></a>

### 문제 3

*Tool Design & MCP Integration*

정책 에이전트의 지식 베이스 검색은 검색 서비스 시간 초과로 실패하기도 하고, 해당 사례를 다루는 정책이 없어서 아무것도 찾지 못하기도 합니다. 현재는 두 경우 모두 빈 목록을 반환합니다. 도구는 대신 어떻게 응답해야 할까요?

- **A.** 두 경우 모두 예외를 발생시켜, coordinator가 대화를 종료하고 사람이 후속 조치하도록 함
- **B.** 두 경우 모두 계속 빈 목록을 반환하고, 결과가 나올 때까지 에이전트가 검색을 계속 재시도하도록 함
- **C.** 두 경우 모두 가장 근접한 정책을 반환해, 에이전트가 항상 인용할 무언가를 갖도록 함
- **D.** 시간 초과에는 구조화된 오류(유형, retryable: true, 시도한 내용)를, 일치 항목 없음에는 성공한 빈 결과를 반환

<details>
<summary>정답</summary>

**D.** D는 일시적 실패와 유효한 빈 결과를 구분하며, 두 경우는 서로 다른 복구가 필요합니다. 검색을 재시도하거나, 적용되는 정책이 없다고 고객에게 알리는 것입니다. B에서는 에이전트가 장애와 실제 답을 구분할 수 없어, 장애 중에 해당 사례를 다루는 정책이 없다고 보고할 수 있습니다. A는 복구 가능한 시간 초과 때문에 대화를 종료합니다. C는 관련성을 지어내어, 에이전트가 적용되지 않는 정책을 인용하게 만듭니다.

</details>

<a id="question-4"></a>

### 문제 4

*Agentic Architecture & Orchestration*

한 고객이 나흘 뒤에 돌아와 대기 중인 환불에 관한 대화를 이어가려 합니다. 이와 별도로, 한 관리자는 고객이 보는 내용을 바꾸지 않고 그 대화의 사본에서 다른 해결 방법을 테스트하고 싶어 합니다. 어떤 조합이 적합할까요?

- **A.** 고객의 세션은 resume하여 전체 기록을 복원하고, 관리자를 위해서는 별도의 사본을 fork함
- **B.** 고객을 위해 세션을 fork하고, 관리자의 실험을 위해 원래 세션을 resume함
- **C.** 둘 다 새 세션을 시작하고, context를 이어가기 위해 마지막 assistant 메시지를 각 system prompt에 붙여 넣음
- **D.** 둘 다 같은 세션을 resume하여, 고객과 관리자가 같은 기록을 보도록 함

<details>
<summary>정답</summary>

**A.** resume은 기록을 그대로 유지한 채 세션을 이어가므로, 돌아온 고객에게 필요한 방식입니다. fork는 같은 기록에서 독립된 분기를 만들며, fork에서의 변경은 원본으로 돌아가지 않으므로 관리자에게 필요한 방식입니다. A는 두 경우 모두에 맞습니다. B는 둘을 뒤바꿉니다. D는 관리자의 실험이 고객의 대화를 바꾸게 만듭니다. C는 context 대부분을 버리고 메시지 하나에 의존합니다.

</details>

<a id="scenario-2-nightly-multi-repository-audit"></a>

## 시나리오 2: 야간 다중 저장소 감사

> 보안팀이 40개 저장소에 대해 야간 감사를 실행합니다. coordinator는 저장소마다 scanner subagent를 하나씩 생성합니다. 각 scanner는 `Read`, `Grep`, `Glob`와 의존성 검사 도구를 가지고 있습니다. coordinator는 결과를 아침 스탠드업용 보고서 하나로 병합하고, 새로운 치명적 이슈에 대해 티켓을 생성합니다.

<a id="question-5"></a>

### 문제 5

*Agentic Architecture & Orchestration*

스캔 단계와 보고서 단계에 맞는 실행 패턴은 무엇일까요?

- **A.** 각 scanner가 이전 scanner의 결과에서 배울 수 있도록 순차적으로 스캔한 뒤, 보고서는 섹션별로 병렬 작성
- **B.** 스캔을 병렬로 실행한 뒤, 여러 보고서 작성자를 병렬로 실행하고 그 출력을 이어 붙임
- **C.** 독립적인 40개 스캔을 병렬로 fan out한 뒤, 하나의 병합 단계가 정규화된 결과로 보고서를 작성
- **D.** 저장소 간 패턴을 파악할 수 있도록 하나의 에이전트가 단일 context에서 40개 저장소를 모두 스캔

<details>
<summary>정답</summary>

**C.** 독립적인 작업은 병렬로, 의존적인 작업은 순차로 실행해야 하므로, C의 혼합 방식이 데이터 의존성에 맞습니다. 스캔끼리는 서로 필요 없고, 보고서는 모든 스캔이 필요합니다. A는 독립적인 작업을 직렬화해 아무 이득 없이 감사를 늦춥니다. D는 40개 저장소를 하나의 context에 밀어 넣어 주의력을 떨어뜨리고, 하나의 실패를 전체 실패로 만듭니다. B는 결과를 하나로 보는 시각이 없는 보고서를 만드는데, 바로 그것이 병합 단계가 존재하는 이유입니다.

</details>

<a id="question-6"></a>

### 문제 6

*Context Management & Reliability*

어젯밤 감사가 27번째 저장소에서 중단되었습니다. 재실행은 1번 저장소부터 다시 시작했고, 이미 보고된 결과에 대해 중복 티켓을 생성했습니다. 두 문제를 모두 해결하는 변경은 무엇일까요?

- **A.** 완료된 저장소의 manifest로부터 재개하고, 각 티켓을 저장소와 finding id로 키를 지정
- **B.** 중단 후에는 40개 저장소를 모두 다시 실행하고, 아침에 누군가 중복 티켓을 닫도록 함
- **C.** 시작 시 coordinator에게 어젯밤 중단 전에 어떤 저장소를 이미 완료했는지 물어봄
- **D.** coordinator가 완료한 저장소를 계속 기억하도록 더 큰 context window를 제공

<details>
<summary>정답</summary>

**A.** manifest는 재시작된 coordinator가 27번 저장소부터 이어가게 하고, finding별 키는 티켓 생성을 반복해도 안전하게 만들어 재실행된 단계가 중복을 만들 수 없게 합니다(A). context window(D)는 크기와 상관없이 프로세스 중단에서 살아남지 못합니다. API는 stateless이므로 coordinator에게는 물어볼 이전 실행의 기억이 없습니다(C). 수작업 정리(B)는 두 문제를 그대로 받아들이며 스캔 비용을 두 번 지불합니다.

</details>

<a id="question-7"></a>

### 문제 7

*Tool Design & MCP Integration*

한 엔지니어가 '필요할 경우를 대비해' 모든 scanner에 `Write`, `Bash`, 티켓 도구를 포함한 전체 도구 세트를 주자고 제안합니다. 가장 좋은 대응은 무엇일까요?

- **A.** 제안을 받아들임, 도구가 많을수록 scanner가 특이한 저장소를 더 잘 처리할 수 있기 때문
- **B.** scanner에 모든 도구를 주고, 아무것도 쓰지 못하게 금지하는 system prompt 규칙을 추가
- **C.** Bash가 다른 도구가 하는 일을 모두 할 수 있으므로, scanner 도구를 Bash 하나로 대체
- **D.** 각 scanner는 작업에 필요한 읽기 전용 도구만 유지하고, 티켓은 coordinator만 생성하도록 함

<details>
<summary>정답</summary>

**D.** 최소 권한 원칙은 각 에이전트를 그 책임에 필요한 범위로 제한합니다. D는 도구 선택의 정확도도 유지하며, 오작동하는 scanner가 코드를 변경하거나 티켓을 생성하지 못하게 막습니다. A는 피해 범위를 넓히고 아무도 쓰지 않는 기능으로 선택 노이즈를 늘립니다. B는 애초에 존재해서는 안 되는 기능을 확률적인 지시로 억제하려 합니다. C는 scanner에 가장 광범위한 도구를 넘겨줍니다.

</details>

<a id="question-8"></a>

### 문제 8

*Context Management & Reliability*

아침 보고서에는 '모든 저장소에서 치명적 이슈가 발견되지 않음'이라고 적혀 있었습니다. 나중에 팀은 scanner 6개가 토큰 예산에 도달해 가장 큰 파일들을 건너뛰었다는 사실을 알게 됩니다. 보고서 형식은 무엇을 요구했어야 할까요?

- **A.** 각 scanner의 신뢰도 점수를 병합된 보고서의 결과 옆에 표시
- **B.** 모든 scanner의 coverage 주석(검토한 파일, 건너뛴 파일과 그 이유)을 보고서에 포함
- **C.** 보고서에는 아무것도 필요 없음. scanner가 예산 안에 끝내려면 더 성능이 좋은 모델이 필요했음
- **D.** 각 scanner가 무엇을 살펴보고 어떤 결론을 내렸는지 자세히 설명하는 더 긴 서술형 요약

<details>
<summary>정답</summary>

**B.** coverage를 명시하지 않으면 '이슈 없음'과 '실행된 부분에서는 이슈 없음'을 구분할 수 없습니다. B는 그 공백을 드러내어, 건너뛴 파일을 집중 검토 대상으로 대기열에 넣을 수 있게 합니다. 자체 보고한 신뢰도(A)는 보정이 잘 되어 있지 않으며 무엇을 건너뛰었는지 알려 주지 않습니다. 더 긴 요약(D)은 수치 없이 말만 늘립니다. 더 강한 모델(C)도 예산에 도달할 수 있으며, 보고서는 여전히 그것을 숨길 것입니다.

</details>

<a id="standalone-questions"></a>

## 독립 문제

<a id="question-9"></a>

### 문제 9

*Agentic Architecture & Orchestration*

첫 번째 도구 호출 이후, agent loop의 모든 후속 요청이 400 오류로 실패합니다. 다음은 loop가 다음 요청을 구성하는 방식입니다. 무엇이 잘못되었을까요?

```python
response = client.messages.create(model=MODEL, max_tokens=1024,
                                  tools=tools, messages=messages)
if response.stop_reason == "tool_use":
    call = next(b for b in response.content if b.type == "tool_use")
    result = run_tool(call.name, call.input)
    messages.append({"role": "user", "content": [{
        "type": "tool_result",
        "tool_use_id": call.id,
        "content": result,
    }]})
```

- **A.** `tool_result` 블록은 system prompt에 있어야 하며, 모델은 메시지를 읽기 전에 그것을 먼저 읽음
- **B.** `tool_use` 블록이 있는 assistant 턴이 추가되지 않아, `tool_result`에 대응하는 호출이 없음
- **C.** 모델이 계속 도구를 사용하도록 첫 호출 이후 loop가 `tool_choice`를 `any`로 설정해야 함
- **D.** tool loop에 비해 `max_tokens`가 너무 낮아, 두 번째 요청에서 결과를 담을 공간이 부족함

<details>
<summary>정답</summary>

**B.** API는 stateless이므로 각 요청은 전체 교환 내용을 담아야 합니다. `tool_use` 블록이 있는 assistant 메시지가 먼저 오고, 그다음 대응하는 `tool_result`가 있는 user 메시지가 와야 합니다(B). 그것이 없으면 `tool_use_id`가 가리키는 대상이 없습니다. A는 도구 결과의 위치를 잘못 잡았으며, 도구 결과는 user 턴에 들어갑니다. D와 C는 잘못된 기록과 관계없는 설정을 바꿉니다.

</details>

<a id="question-10"></a>

### 문제 10

*Agentic Architecture & Orchestration*

리서치 에이전트가 서버 측 web search 도구를 사용합니다. 일부 응답이 `stop_reason` `pause_turn`으로 돌아오는데, loop가 이를 완료로 처리해 반쯤 끝난 리서치를 반환합니다. 올바른 처리 방법은 무엇일까요?

- **A.** web search를 로컬에서 실행하고 그에 대한 `tool_result`를 반환해, loop가 다음 단계로 넘어가도록 함
- **B.** 일시 중지된 응답에는 이미 찾은 검색 결과가 들어 있으므로, `pause_turn`을 `end_turn`과 동일하게 처리
- **C.** 검색이 한 응답에서 끝나도록 `max_tokens`를 늘리고 원래 요청을 다시 보냄
- **D.** 일시 중지된 응답을 그대로 추가해 후속 요청을 보내, Claude가 서버 측 작업을 이어가도록 함

<details>
<summary>정답</summary>

**D.** `pause_turn`은 서버 측 tool loop가 작업 도중 반복 한도에 도달했다는 뜻입니다. 문서화된 처리 방법은 D입니다. 응답을 최신 assistant 턴으로 돌려보내면 Claude가 멈춘 곳에서 이어갑니다. B는 문제에 나온 버그 그 자체입니다. A는 서버 도구를 클라이언트 도구처럼 다룹니다. 여러분의 코드가 응답할 `tool_use`는 없습니다. C는 작업을 처음부터 다시 시작해 비용을 두 번 지불합니다.

</details>

<a id="question-11"></a>

### 문제 11

*Agentic Architecture & Orchestration*

한 팀이 두 페이지짜리 정책에 대한 한 줄짜리 FAQ 질문에 답하기 위해 6개 subagent 파이프라인을 사용합니다. retriever, reader, drafter, tone checker, fact checker, formatter입니다. 답변에 25초가 걸리고 비용도 예상보다 훨씬 많이 듭니다. 가장 좋은 변경은 무엇일까요?

- **A.** 정책을 context에 넣은 단일 모델 호출로 통합하고, 필요하면 가벼운 검증 단계를 추가
- **B.** 반복되는 질문이 전체 파이프라인을 건너뛰도록 각 subagent의 출력을 캐시
- **C.** 단계들이 서로를 기다리지 않도록 coordinator 아래에서 6개 subagent를 병렬로 실행
- **D.** 파이프라인을 느리게 만드는 재시도를 줄이기 위해 모든 subagent를 가장 성능이 좋은 모델로 변경

<details>
<summary>정답</summary>

**A.** 이것은 과도한 분해입니다. 작업이 작고 단일 도메인이며 하나의 context에 들어가므로, subagent는 격리의 이점 없이 orchestration 비용만 더합니다. A는 그 오버헤드를 제거합니다. 병렬화(C)는 각 단계가 이전 단계의 출력을 필요로 하는 체인에는 맞지 않습니다. D는 존재해서는 안 되는 설계의 비용을 올립니다. B는 똑같은 질문이 반복될 때만 도움이 되며 체인의 지연 시간은 그대로 남깁니다.

</details>

<a id="question-12"></a>

### 문제 12

*Agentic Architecture & Orchestration*

결제 서비스의 오류율이 급증했습니다. 원인은 코드, 설정, 인프라, 서드파티 API 중 어디에든 있을 수 있으며, 다음에 무엇을 확인할지는 각 확인 결과에 따라 달라집니다. coordinator는 조사를 어떻게 분해해야 할까요?

- **A.** 아무것도 놓치지 않도록 coordinator 없이 생각할 수 있는 모든 확인을 병렬로 실행
- **B.** 코드부터 마지막의 서드파티 API까지 네 가지 확인을 정해진 순서로 실행하는 고정 파이프라인
- **C.** 동적 분해: 각 발견에 따라 다음 단계를 계획하되, 코드로 토큰 예산과 반복 상한을 둠
- **D.** 오류율 그래프를 첨부해 Claude에게 근본 원인을 묻는 단일 prompt

<details>
<summary>정답</summary>

**C.** 방금 알게 된 것에 따라 다음 단계가 달라지는 열린 조사에는 동적 분해가 필요합니다. 이 패턴은 비용이 더 들고 방향을 잃을 수 있으므로, C는 모델 외부에서 강제되는 한도와 함께 사용합니다. 고정 파이프라인(B)은 미리 알려진 워크플로에 적합합니다. A는 노력을 낭비하며 결과를 연결할 주체가 없습니다. D는 모델에게 증거를 수집할 수단을 주지 않고 답을 요구합니다.

</details>

<a id="question-13"></a>

### 문제 13

*Agentic Architecture & Orchestration*

긴 리서치 작업이 가끔 예상의 10배에 달하는 토큰을 사용하는데, 청구서가 도착할 때까지 아무도 눈치채지 못합니다. 어떤 설계가 각 작업을 예산 안에 유지할까요?

- **A.** loop의 모든 호출에서 `max_tokens`를 50으로 설정해, 어떤 응답도 비싸지지 않도록 함
- **B.** 각 응답의 usage 필드에서 토큰을 합산하고, 80%에서 모델에 경고하며, 100%에서 코드로 loop를 종료
- **C.** system prompt에 한도를 명시: '각 리서치 작업은 도구 결과와 thinking을 포함해 50,000 토큰 이내로 유지하라'
- **D.** 매 턴 후 Claude에게 지금까지 사용한 토큰 수를 묻고, 그 답이 한도를 넘으면 중지

<details>
<summary>정답</summary>

**B.** 예산은 모델 외부에서 측정하고 강제합니다. usage 필드는 실제 수치를 제공하고, 경고는 Claude에게 마무리할 기회를 주며, 코드의 검사는 항상 loop를 멈춥니다(B). 지시(C)에는 강제력이 없고, 모델 자신의 추정(D)은 측정이 아닙니다. 아주 작은 `max_tokens`(A)는 모든 응답을 잘라 버리며, 턴마다 늘어나는 입력 토큰에는 아무 효과가 없습니다.

</details>

<a id="question-14"></a>

### 문제 14

*Tool Design & MCP Integration*

한 팀의 MCP 서버는 (1) Claude가 Jira 티켓을 생성하게 하고, (2) 사용자가 context로 첨부할 수 있도록 팀의 API 스키마 파일을 노출하며, (3) 팀의 심각도 루브릭이 포함된 재사용 가능한 '이 인시던트를 triage하라' 템플릿을 제공해야 합니다. 순서대로 어떤 MCP primitive가 맞을까요?

- **A.** Resource, tool, prompt
- **B.** Prompt, resource, tool
- **C.** Tool, resource, prompt
- **D.** Tool, tool, tool

<details>
<summary>정답</summary>

**C.** 티켓 생성은 동작이므로 tool입니다. 스키마 파일은 클라이언트가 탐색하고 첨부하는 읽기 전용 데이터이므로 resource입니다. 패키징된 triage 템플릿은 prompt입니다. C는 동작, 데이터, 노하우를 순서대로 맞춥니다. D는 데이터와 템플릿을 호출 가능한 함수로 만듭니다. A와 B는 동작을 잘못된 primitive에 넣습니다.

</details>

<a id="question-15"></a>

### 문제 15

*Tool Design & MCP Integration*

팀의 모든 개발자가 Claude Code에서 동일한 내부 MCP 서버를 사용해야 하며, 이 서버에는 API 토큰이 필요합니다. 올바른 설정은 무엇일까요?

- **A.** 서버를 정의하고 환경 변수에서 `${INTERNAL_API_TOKEN}`을 읽는, 커밋된 `.mcp.json`
- **B.** 각 개발자가 자신의 토큰으로 local scope에 서버를 추가하는 명령어를 담은 위키 페이지
- **C.** 토큰을 직접 기록한 커밋된 `.mcp.json`, 팀의 모든 개발자가 한 단계로 설정할 수 있도록
- **D.** 서버는 커밋된 `.mcp.json`에, 토큰은 `CLAUDE.md`에 두어 Claude가 서버에 전달하도록 함

<details>
<summary>정답</summary>

**A.** project scope는 버전 관리를 통해 팀 전체에 전달되며, 환경 변수 확장은 비밀 정보를 저장소 밖에 둡니다(A). 각 개발자는 변수를 한 번만 설정하면 됩니다. 변수가 없으면 Claude Code가 경고하고 서버는 인증할 수 없습니다. C는 자격 증명을 커밋합니다. B는 모든 개발자가 수동 단계를 반복하는 데 의존하며, local scope는 전파되지 않습니다. D는 비밀 정보를 모델의 context에 넣어, 출력이나 로그를 통해 유출될 수 있게 합니다.

</details>

<a id="question-16"></a>

### 문제 16

*Tool Design & MCP Integration*

사용자가 이메일 주소 변경을 요청하면, Claude가 `update_customer` 대신 `get_customer`를 호출한 뒤 변경이 완료되었다고 사용자에게 말하는 경우가 많습니다. 두 도구 모두 존재합니다. 가장 먼저 할 수정은 무엇일까요?

- **A.** `get_customer`를 `fetch_customer`로 이름을 바꿔, 고객 레코드를 변경할 수 있는 것처럼 들리지 않게 함
- **B.** 사용자가 업데이트를 요청할 때마다 `update_customer`를 사용하라는 문장을 system prompt에 추가
- **C.** 에이전트에서 `get_customer`를 제거해, `update_customer`만 유일한 고객 도구로 남김
- **D.** 두 설명을 모두 다시 작성: 각각 무엇을 하는지, 언제 사용하는지, 언제 다른 도구를 사용하는지, `get_customer`는 읽기 전용임을 명시

<details>
<summary>정답</summary>

**D.** Claude는 주로 설명을 보고 도구를 선택하므로, 겹치거나 모호한 설명이 가장 먼저 고칠 대상이며(D), 경계를 밝히는 문장('레코드를 변경하려면 `update_customer`를 사용하라')이 이 혼동을 해결합니다. 이름 변경(A)은 설명이 모호한 한 별 효과가 없습니다. system prompt 패치(B)는 라우팅 신호 자체를 고치는 것보다 약합니다. 읽기 도구를 제거하면(C) 정당한 모든 조회가 깨집니다.

</details>

<a id="question-17"></a>

### 문제 17

*Claude Code Configuration & Workflows*

팀에는 저장소에서 Claude Code를 사용하는 모든 사람을 위한 세 가지 요구 사항이 있습니다. 작은 함수를 선호할 것, `secrets/` 폴더는 절대 읽지 말 것, Claude가 파일을 편집한 직후 모든 파일을 포맷할 것. 각각은 어디에 두어야 할까요?

- **A.** 선호는 `PreToolUse` hook에, 금지는 `CLAUDE.md`에, 포맷은 project settings의 allow 규칙으로
- **B.** Claude에게 맡기는 것이 없도록, 세 가지 모두 각 개발자의 `~/.claude/settings.json`에 `PreToolUse` hook으로
- **C.** Claude가 모든 세션 시작 시 읽도록, 세 가지 모두 커밋된 `CLAUDE.md`에 IMPORTANT로 표시
- **D.** 선호는 `CLAUDE.md`에, 금지는 project settings의 deny 규칙으로, 포맷은 `PostToolUse` hook에

<details>
<summary>정답</summary>

**D.** 요구 사항에 맞는 메커니즘을 고르세요. 선호는 지침이고, 금지는 Claude Code가 강제하는 deny 규칙이며, 모든 편집 후 반드시 일어나야 하는 일은 `PostToolUse` hook입니다(D). 대문자(C)는 금지와 포맷을 모델의 판단에 맡깁니다. A는 절대 실패해서는 안 되는 유일한 규칙인 금지를 강제되지 않는 유일한 곳에 두며, allow 규칙은 아무것도 실행하지 않고 동작을 승인할 뿐입니다. B는 개별 머신에만 존재하며, `PreToolUse` hook은 포맷할 편집이 생기기 전에 실행됩니다.

</details>

<a id="question-18"></a>

### 문제 18

*Claude Code Configuration & Workflows*

야간 `claude -p` 작업이 불안정한 테스트를 수정합니다. 테스트를 수정할 수 없으면 파이프라인의 6시간 timeout이 종료시킬 때까지 실행이 계속 시도하며, 지난주에는 한 번의 실행에 \$180가 들었습니다. 어떤 변경이 Claude Code가 이런 실행을 스스로 끝내게 할까요?

- **A.** 명령어에 `--max-turns`와 `--max-budget-usd`를 추가하고, 작업이 어떤 한도에 도달했는지 보고하게 함
- **B.** 각 실행이 돈을 쓸 시간이 줄도록 파이프라인 timeout을 6시간에서 1시간으로 단축
- **C.** `--append-system-prompt`로 Claude에게 다섯 번 시도 후 포기하고 지출을 주시하라고 지시
- **D.** 각 실행 후 스크립트가 결과에서 비용을 읽을 수 있도록 작업을 `--output-format json`으로 전환

<details>
<summary>정답</summary>

**A.** 두 플래그는 print 모드 실행의 agentic 턴 수와 지출에 상한을 둡니다. 둘 다 기본값이 없으므로, 이 플래그가 없으면 Claude Code 내부의 어떤 것도 loop를 끝내지 않습니다. 또한 결과에 어떤 한도에 도달했는지 표시되므로 해당 테스트를 사람에게 넘길 수 있습니다(A). 더 짧은 timeout(B)은 여전히 외부에서 실행을 강제 종료하며 쓸 만한 결과를 남기지 않습니다. 지시(C)는 모델이 따르지 않을 수도 있는 요청입니다. 사후에 비용을 읽는 것(D)은 청구액을 보고할 뿐 제한하지 않습니다.

</details>

<a id="question-19"></a>

### 문제 19

*Claude Code Configuration & Workflows*

`Write`에 대한 `PostToolUse` hook이 Claude가 작성한 각 파일을 스캔합니다. 이 hook이 Claude가 방금 작성한 파일에서 API 키를 발견하고 종료 코드 2로 종료합니다. 무슨 일이 일어날까요?

- **A.** 아무 일도 일어나지 않음, `Write`에 대한 `PostToolUse` hook에서는 종료 코드 2가 무시되기 때문
- **B.** 쓰기가 취소되어 파일이 생성되지 않으며, Claude는 hook의 메시지를 받음
- **C.** 파일은 이미 작성됨. Claude는 hook의 stderr 메시지를 받고 이에 대응할 수 있음
- **D.** 비밀 정보가 저장소에 기록되었으므로 Claude Code가 세션을 종료함

<details>
<summary>정답</summary>

**C.** `PostToolUse`는 도구가 실행된 후에 실행되므로 쓰기를 되돌릴 수 없으며, 종료 코드 2는 stderr를 Claude에게 보여 줍니다(C). 쓰기 자체를 막으려면 검사를 `PreToolUse` hook에 두어야 하며, 거기서는 종료 코드 2가 호출을 차단합니다. 이것이 B가 설명하는 동작입니다. D와 A는 존재하지 않는 동작을 설명합니다.

</details>

<a id="question-20"></a>

### 문제 20

*Claude Code Configuration & Workflows*

한 개발자가 Claude Code에게 40개 파일을 callback 기반 API 클라이언트에서 async/await로 마이그레이션해 달라고 요청합니다. 이 변경은 공유 타입에 영향을 주며, 합리적인 마이그레이션 전략이 두 가지 있습니다. 어떻게 시작하는 것이 가장 좋을까요?

- **A.** 'async/await를 사용하라'는 `CLAUDE.md` 규칙을 두어, Claude가 건드리는 파일마다 변환하도록 함
- **B.** Plan Mode: Claude가 코드베이스를 탐색하고, 변경 전에 검토할 마이그레이션 계획을 제안
- **C.** 전체 변경을 하나의 prompt로 처리한 뒤, 40개 파일 전체의 최종 diff를 꼼꼼히 검토
- **D.** 직접 실행, 파일별로 진행하며 문제가 생길 때마다 고치고 진행하면서 테스트를 실행

<details>
<summary>정답</summary>

**B.** 유효한 접근 방식이 여럿인 다중 파일, 횡단적 변경은 Plan Mode가 필요한 경우입니다(B). 40개 파일을 옮기기 전에 전략을 합의합니다. D와 C는 누구도 선택지를 비교하기 전에 하나의 접근 방식에 매달리며, 잘못된 선택은 되돌리는 비용이 큽니다. A는 마이그레이션을 계획하지 않고 선호만 밝힙니다.

</details>

<a id="question-21"></a>

### 문제 21

*Claude Code Configuration & Workflows*

팀의 의존성 감사 skill이 수천 줄의 출력을 쏟아내고, 팀원들은 그것이 메인 대화를 뒤덮는다고 불평합니다. 어떤 frontmatter 변경이 이를 해결할까요?

- **A.** `allowed-tools: Read`, skill이 실행되는 동안 파일만 읽을 수 있도록
- **B.** `disable-model-invocation: true`, 누군가 호출할 때만 skill이 실행되도록
- **C.** `context: fork`, skill이 격리된 subagent에서 실행되고 결과를 반환하도록
- **D.** `model: haiku`, skill의 작업을 더 빠르고 저렴한 모델이 처리하도록

<details>
<summary>정답</summary>

**C.** `context: fork`(C)는 skill을 자체 subagent context에서 실행하므로, 장황한 작업이 메인 대화 밖에 머뭅니다. B는 Claude가 skill을 자동으로 호출하지 못하게 할 뿐이며, 누군가 실행할 때마다 출력은 여전히 대화를 뒤덮습니다. A는 사전 승인된 도구를 바꾸고 D는 모델을 바꾸지만, 둘 다 출력을 옮기지 않습니다.

</details>

<a id="question-22"></a>

### 문제 22

*Claude Code Configuration & Workflows*

한 모노레포에는 60개 컴포넌트 폴더에 `*.test.tsx` 파일이 있습니다. 팀은 Claude가 테스트 파일을 작업할 때마다 테스트 규칙이 context에 있고, 그 외에는 빠져 있기를 원합니다. 무엇을 사용해야 할까요?

- **A.** 루트 `CLAUDE.md` 상단 근처에 '테스트 파일 전용'이라는 제목의 섹션
- **B.** frontmatter에 `paths: ["**/*.test.tsx"]`가 있는 `.claude/rules/`의 파일
- **C.** 60개 컴포넌트 폴더 각각에 테스트 규칙을 담은 `CLAUDE.md` 파일
- **D.** 테스트 규칙을 담은 skill, 개발자가 테스트를 편집하기 전에 호출

<details>
<summary>정답</summary>

**B.** glob 규칙은 파일이 어디에 있든 파일 유형을 따라가며, Claude가 일치하는 파일로 작업할 때만 로드됩니다(B). 60개의 사본(C)은 서로 달라지게 되며, 각각은 테스트 여부와 상관없이 해당 폴더의 모든 파일에 대해 로드됩니다. 루트 `CLAUDE.md`(A)는 섹션 이름과 상관없이 모든 세션에서 로드됩니다. 누군가 호출해야 하는 skill(D)은 사람들이 기억하는 데 의존합니다.

</details>

<a id="question-23"></a>

### 문제 23

*Prompt Engineering & Structured Output*

코드 리뷰 prompt에 '꼼꼼하되 사소한 지적은 피하라'라고 적혀 있습니다. 리뷰는 스타일 이슈를 일관성 없이 지적하고 SQL injection을 놓칩니다. 어떤 재작성이 원인을 해결할까요?

- **A.** 'SQL injection, XSS, 인증 우회, 코드 내 비밀 정보만 high 또는 critical 심각도로 보고하라. 포맷과 명명은 건너뛰어라.'
- **B.** '코멘트는 보수적으로 달고, 시니어 리뷰어가 제기할 만한 이슈만 제기하라.'
- **C.** '당신은 대형 은행의 프로덕션 코드를 리뷰하는 세계 최고 수준의 시니어 보안 엔지니어다.'
- **D.** '극도로 꼼꼼하게, 아무것도 놓치지 말고, 아무리 사소해 보여도 보이는 모든 이슈에 코멘트하라.'

<details>
<summary>정답</summary>

**A.** 모호한 지시는 모델이 기준을 추측해야 하므로 일관성 없는 동작을 낳습니다. A는 범주, 최소 심각도, 제외 항목을 명시하며, 리뷰를 읽는 누구나 그것을 따랐는지 확인할 수 있습니다. D와 B는 같은 모호한 지침을 서로 다른 방향으로 밀어붙입니다. 기준 없는 역할 문장(C)은 같은 추측을 남깁니다.

</details>

<a id="question-24"></a>

### 문제 24

*Prompt Engineering & Structured Output*

분류기가 물리적 안전 위험을 언급하는 지원 티켓을 표시해야 합니다. 테스트에서 'fire'라는 단어가 포함된 모든 티켓을 표시하며, 'firewall rules reset after update'도 포함됩니다. 가장 좋은 few-shot 개선은 무엇일까요?

- **A.** 표시해야 할 사례를 많이 보도록, 실제 안전 티켓 예시 20개
- **B.** 라벨을 붙이기 전에 각 티켓을 더 깊이 생각하도록, 더 높은 effort 수준
- **C.** prompt에 지시 추가: '키워드에 속지 말고, 먼저 티켓 전체를 읽고 실제 위험을 판단하라.'
- **D.** 예시 2-4개: 이유와 함께 not-safety로 라벨링된 firewall 티켓, 실제 안전 티켓, 애매한 티켓

<details>
<summary>정답</summary>

**D.** few-shot 예시는 모델이 그냥 두어야 할 사례를 포함할 때 추론과 경계 사례를 가장 잘 가르치므로, D의 까다로운 부정 예시가 핵심입니다. A는 긍정 예시만 쌓아 오탐에 대해서는 아무것도 가르치지 않습니다. C는 모호한 지침입니다. 더 높은 effort(B)는 경계가 어디인지 보여 주는 것이 없으므로 오해를 그대로 남깁니다.

</details>

<a id="question-25"></a>

### 문제 25

*Prompt Engineering & Structured Output*

인보이스 파이프라인은 `output_config.format`에 JSON 스키마를 지정한 structured outputs를 사용하므로 응답이 깔끔하게 파싱됩니다. 한 팀원이 데이터가 회계팀으로 가기 전의 나머지 검사를 삭제하고 싶어 합니다. 파이프라인에 여전히 필요한 검사는 무엇일까요?

- **A.** 없음, 스키마와 일치하는 응답은 원본 문서에 대해서도 정확하기 때문
- **B.** 빠진 쉼표와 괄호를 고치는 검사, 스키마는 유효한 JSON 구문을 보장하지 않기 때문
- **C.** Claude에게 답이 스키마를 따랐는지 묻고, 아니라고 하면 재시도하는 검사
- **D.** `stop_reason`이 `end_turn`인지, 항목 합계가 명시된 총액과 일치하는지 확인하는 검사

<details>
<summary>정답</summary>

**D.** structured outputs는 완료된 응답의 형식을 보장합니다. 거부나 `max_tokens` 중단은 여전히 스키마를 깨뜨릴 수 있으므로 stop reason을 먼저 확인해야 하며, 숫자가 맞는지는 여러분의 코드만 판단할 수 있습니다(D). 구문 수정(B)은 constrained decoding이 이미 제거한 문제를 해결합니다. 모델에게 자신의 준수 여부를 채점하게 하는 것(C)은 코드 검사가 가능한 곳에 확률적 단계를 추가합니다. A는 유효한 형식과 정확한 값을 혼동합니다.

</details>

<a id="question-26"></a>

### 문제 26

*Prompt Engineering & Structured Output*

`invoice_date`가 존재하지 않는 날짜인 2026-04-31로 반환되어 추출이 검증에 실패합니다. 재시도 요청에는 무엇이 포함되어야 할까요?

- **A.** 원본 문서, 실패한 출력, 구체적인 오류, 그리고 해당 필드만 수정하라는 지시
- **B.** 첫 답이 거부되었음을 모델이 알도록, 실패한 출력과 '다시 시도하라'는 말
- **C.** 모델이 대부분의 다른 시도에서는 날짜를 맞히므로, 아무 변경 없이 원본 문서를 다시 보냄
- **D.** 잘못된 날짜를 만들 가능성이 더 낮은, 더 성능이 좋은 모델에 같은 요청을 보냄

<details>
<summary>정답</summary>

**A.** 유용한 재시도는 무엇이 실패했는지('`invoice_date` 2026-04-31은 유효한 날짜가 아님') 정확히 알려 주고, 대조해서 고칠 원본을 제공합니다(A). C는 오류를 만든 조건을 반복합니다. B는 모델이 날짜를 수정하는 데 필요한 원본을 제거합니다. D는 무엇이 잘못되었는지 알려 주지 않고 모델만 바꿉니다.

</details>

<a id="question-27"></a>

### 문제 27

*Prompt Engineering & Structured Output*

한 제품팀이 비용을 절반으로 줄이기 위해 실시간 채팅 어시스턴트를 Message Batches API로 옮기려 합니다. 올바른 평가는 무엇일까요?

- **A.** 승인, 단 답장이 지연 없이 나타나도록 앱이 매초 결과를 polling한다는 조건으로
- **B.** 거부: batch에는 지연 시간 보장이 없으므로(최대 24시간), 캐싱이나 더 저렴한 티어로 비용을 절감
- **C.** 승인: 사용자는 절반 가격에 같은 품질을 얻고, 절감액으로 다른 기능에 투자
- **D.** 거부, batch 요청에는 system prompt나 대화 기록을 포함할 수 없기 때문

<details>
<summary>정답</summary>

**B.** batch 할인에는 비동기 처리와 지연 시간 무보장이 따르므로, 답을 기다리는 사람이 있는 경우에는 사용할 수 없습니다. 대부분의 batch는 1시간 이내에 끝나지만 일부는 최대 24시간이 걸립니다(B). C는 지연 시간을 무시합니다. polling(A)은 처리 속도를 높이지 못합니다. D는 틀렸습니다. batch 요청은 일반 Messages 요청과 같은 파라미터를 받습니다.

</details>

<a id="question-28"></a>

### 문제 28

*Prompt Engineering & Structured Output*

하나의 prompt가 Claude에게 계약서에서 30개 필드를 추출하고, 모든 통화를 정규화하고, 위험 조항을 분류하고, 경영진 요약을 작성하라고 요청합니다. 결과가 실행마다 다르고, 오류를 추적하기 어렵습니다. 가장 좋은 재구성은 무엇일까요?

- **A.** 네 가지 작업을 한꺼번에 처리할 수 있는, 더 성능이 좋은 모델에서 같은 단일 prompt 사용
- **B.** 요약이 추출의 틀을 잡도록, 경영진 요약을 먼저 요청한 뒤 필드를 요청
- **C.** 각자 검사를 갖춘 집중된 prompt들의 체인(추출, 검증, 정규화, 분류, 요약)
- **D.** 네 가지 작업 중 어느 것도 건너뛰지 않도록, 각 요구 사항을 대문자 IMPORTANT로 표시한 같은 단일 prompt

<details>
<summary>정답</summary>

**C.** prompt chaining은 각 단계에 하나의 작업과 검증 지점을 주므로, 실패가 그것을 일으킨 단계에서 드러납니다(C). 강조(D)는 하나의 prompt에 담긴 작업 수를 줄이지 않습니다. 더 강한 모델(A)은 조금 도움이 될 수 있지만 오류는 여전히 추적할 수 없습니다. 순서 변경(B)은 아직 아무도 확인하지 않은 필드 위에 요약을 만듭니다.

</details>

<a id="question-29"></a>

### 문제 29

*Context Management & Reliability*

비용을 통제하기 위해 지원 채팅은 각 요청에 마지막 15턴만 보냅니다. 긴 대화에서 에이전트가 주문 번호를 다시 묻고 잘못된 환불 금액을 안내하는데, 고객은 처음에 둘 다 알려 주었습니다. 가장 좋은 해결책은 무엇일까요?

- **A.** system prompt에서 에이전트에게 고객이 언급한 모든 주문 번호와 금액을 기억하라고 지시
- **B.** 대부분의 대화에서 세부 정보가 더 오래 보이도록 window를 15턴에서 30턴으로 확대
- **C.** 에이전트가 고객이 무엇에 대해 썼는지 알 수 있도록 이전 턴을 짧은 한 문장으로 요약
- **D.** 주문 번호, 금액, 날짜를 window와 함께 모든 요청에 들어가는 case-facts 블록에 보관

<details>
<summary>정답</summary>

**D.** sliding window는 벗어난 것을 모두 버리므로, 정확한 사실은 window 밖에 둘 곳이 필요합니다. 구조화된 블록으로 추출해 매번 보내세요(D). 더 넓은 window(B)는 사실이 사라지는 시점을 늦출 뿐이며 모든 요청의 비용을 올립니다. 한 문장 요약(C)은 정확한 값이 흐려지는 곳입니다. API는 stateless이므로 모델은 요청에 없는 것을 기억할 수 없습니다(A).

</details>

<a id="question-30"></a>

### 문제 30

*Context Management & Reliability*

두 내부 문서가 보증 기간에 대해 서로 다릅니다. 2024년 정책은 12개월, 2026년 업데이트는 24개월이라고 합니다. 에이전트의 답변은 어떻게 해야 할까요?

- **A.** 정책팀의 누군가가 상충하는 문서를 고칠 때까지 답변을 거부
- **B.** 두 문서를 모두 반영하도록 두 값을 평균 내어 18개월이라고 답변
- **C.** 출처를 밝혀 답변: 두 값, 각 문서와 날짜, 더 최신 값이 현재 유효할 가능성이 높다는 점, 그리고 플래그
- **D.** 최신 문서가 항상 이전 문서보다 우선하므로, 충돌을 언급하지 않고 24개월이라고 답변

<details>
<summary>정답</summary>

**C.** provenance는 각 주장을 그 출처와 연결하고, 충돌을 조용히 해결하는 대신 검토를 위해 표시합니다(C). 조용히 한 값을 고르는 것(D)은 그 선택이 우연히 맞더라도 시험에서 다루는 안티패턴입니다. 문서가 서로 다르다는 사실을 아무도 알 수 없기 때문입니다. B는 어느 출처도 뒷받침하지 않는 숫자를 만듭니다. A는 단서를 달면 줄 수 있는 답을 보류합니다.

</details>

---

<a id="where-to-go-next"></a>

## 다음 단계

- **도메인별로 복습하세요.** 틀린 문제가 특정 도메인에 몰려 있다면 [CCAR-F 학습 가이드](./ko-guide.md) Part II의 해당 도메인을 다시 읽으세요.
  - [Agentic Architecture & Orchestration](./ko-guide.md#domain-1-agentic-architecture--orchestration-27)
  - [Tool Design & MCP Integration](./ko-guide.md#domain-2-tool-design--mcp-integration-18)
  - [Claude Code Configuration & Workflows](./ko-guide.md#domain-3-claude-code-configuration--workflows-20)
  - [Prompt Engineering & Structured Output](./ko-guide.md#domain-4-prompt-engineering--structured-output-20)
  - [Context Management & Reliability](./ko-guide.md#domain-5-context-management--reliability-15)
- **실전 길이로 연습하세요.** [Preporato의 CCAR-F 페이지](https://preporato.com/certificates/claude-certified-architect)에서 무료 샘플 문제와 시험 형식의 실전 길이 시간제 모의고사(유료)를 제공하며, 도메인별 점수도 확인할 수 있습니다.

문제에서 오류를 발견하셨나요? [이슈를 등록](https://github.com/preporato/claude-certification-guide/issues/new?template=outdated-fact.yml)해 주시면 수정하겠습니다.

*이 문제들은 이 저장소를 위해 작성되었으며 실제 시험에서 가져온 것이 아닙니다. Anthropic과 제휴 관계가 없습니다.*
