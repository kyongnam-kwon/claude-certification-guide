<a id="ccdv-f-practice-questions"></a>

# CCDV-F 연습 문제

**Claude Certified Developer - Foundations**(CCDV-F)를 위한 연습 문제 30개입니다. 이 저장소를 위해 작성되었으며, 시험의 8개 도메인에 공식 비중에 따라 배분되어 있습니다. 실제 시험의 일부 문항처럼 그중 7개는 두 개 이상의 답을 요구하며(각 문항에 몇 개를 골라야 하는지 명시됨), 모든 선택이 맞아야만 정답으로 인정됩니다.

해설을 열기 전에 먼저 답을 고르세요.

**시간을 재고 풀어보고 싶다면?** [Preporato의 CCDV-F 페이지](https://preporato.com/certificates/claude-certified-developer-foundations)에서 무료 샘플 문제와 실제 시험 형식의 시간 제한 전체 모의고사를 제공하며, 도메인별 점수도 확인할 수 있습니다.

| 도메인 | 시험 비중 | 이 문서의 문항 수 |
|---|---|---|
| Agents and Workflows | 17% | 5 |
| Applications and Integration | 20% | 6 |
| Claude Code | 8% | 2 |
| Eval, Testing, and Debugging | 10% | 3 |
| Model Selection and Optimization | 12% | 4 |
| Prompt and Context Engineering | 15% | 4 |
| Security and Safety | 8% | 3 |
| Tools and MCP | 10% | 3 |

---

<a id="question-1"></a>

### 문제 1

*Agents and Workflows*

한 팀이 CSV 내보내기 파일을 고정된 JSON 레이아웃으로 변환하는 자율 에이전트를 원합니다. 컬럼 매핑은 절대 바뀌지 않습니다. 가장 좋은 접근 방식은 무엇입니까?

- **A.** 각각 컬럼의 3분의 1씩을 변환하는 subagent 3개를 둔 manager 에이전트
- **B.** 각 파일의 진행 상황을 추적하는 state graph를 갖춘 오케스트레이션 프레임워크
- **C.** 각 내보내기 파일을 읽고 JSON을 써낼 수 있도록 파일 tool을 갖춘 Agent SDK 에이전트
- **D.** 결정론적 스크립트, 또는 해석이 필요한 필드가 있는 경우 schema를 사용한 단일 모델 호출

<details>
<summary>정답</summary>

**D.** 네 가지 질문 테스트를 적용해 보세요. 작업은 복잡하지 않고, 경로가 완전히 알려져 있으며, 코드로 오류를 저렴하게 방지할 수 있으므로 자율성은 비용과 예측 불가능성만 더할 뿐입니다(D). C, A, B는 모두 문제에 필요하지 않은 장치를 추가합니다.

</details>

<a id="question-2"></a>

### 문제 2

*Agents and Workflows*

Claude Agent SDK가 제공하는 것 중, custom 루프에서는 직접 만들어야 했을 두 가지는 무엇입니까? (두 개 선택)

- **A.** 프로젝트 자체 문서에 대한 검색을 위한 호스팅 vector database
- **B.** 에이전트의 워크플로를 구축하는 시각적 drag-and-drop 디자이너
- **C.** 에이전트의 trace로 모델을 자동 fine-tuning하는 기능
- **D.** 파일, 셸 명령, 검색을 위한 내장 tool을 갖춘 에이전트 루프
- **E.** context 관리, 그리고 결정론적 제어를 위한 hook과 permission

<details>
<summary>정답</summary>

**D와 E.** Agent SDK는 Claude Code가 구동되는 것과 동일한 harness를 패키징합니다. 루프와 내장 tool(D), 그리고 context 관리, hook, permission, subagent(E)입니다. vector database를 호스팅하거나(A), 모델을 fine-tuning하거나(C), 시각적 디자이너를 제공하지(B) 않습니다.

</details>

<a id="question-3"></a>

### 문제 3

*Agents and Workflows*

한 은행의 에이전트는 데이터 상주(data-residency) 규정 때문에 모든 코드 실행과 데이터를 자체 네트워크 안에 두어야 합니다. 한 스타트업은 프로덕션까지 가장 빠른 경로를 원합니다. 각각에 맞는 배포 방식은 무엇입니까?

- **A.** 둘 다 self-hosted
- **B.** 은행은 self-hosted, 스타트업은 managed
- **C.** 은행은 managed, 스타트업은 self-hosted
- **D.** 둘 다 managed

<details>
<summary>정답</summary>

**B.** 데이터 상주 및 custom runtime 요구 사항은 self-hosted 실행을 가리키고, 프로덕션까지의 속도는 제공자가 루프와 sandbox를 운영하는 managed 배포를 가리킵니다(B). D는 은행의 데이터를 네트워크 밖에 둡니다. A는 스타트업에게 없는 요구 사항 때문에 속도를 늦춥니다. C는 둘 다 반대로 했습니다.

</details>

<a id="question-4"></a>

### 문제 4

*Agents and Workflows*

에이전트가 긴 PDF 12개를 각각 독립적으로 요약한 다음, 이들을 비교하는 글을 작성해야 합니다. 단일 에이전트 버전은 context가 부족해집니다. 가장 좋은 설계는 무엇입니까?

- **A.** 하나의 에이전트가 단일 context에서 12개의 PDF를 순서대로 읽고, 다음으로 넘어가기 전에 각각을 요약
- **B.** 단일 에이전트의 `max_tokens`를 높여 12개 요약과 비교를 모두 담을 공간을 확보
- **C.** 각 PDF를 자체 context를 가진 병렬 subagent에 맡기고, orchestrator에서 요약들을 비교
- **D.** PDF당 하나씩 12개의 에이전트가 서로 직접 결과를 주고받으며 비교에 합의

<details>
<summary>정답</summary>

**C.** 요약은 독립적인 하위 작업이므로 격리된 subagent context가 적합하며, 간결한 보고서만 orchestrator로 돌아옵니다(C). A는 이미 실패한 설계입니다. `max_tokens`(B)는 출력을 제한하는데, 문제는 입력입니다. 에이전트끼리 직접 대화하는 방식(D)은 결과를 병합하고 실패를 격리하는 조정자를 없애 버립니다.

</details>

<a id="question-5"></a>

### 문제 5

*Agents and Workflows*

Claude Agent SDK로 구축한 코딩 에이전트는 파일을 편집할 때마다 프로젝트의 linter를 실행해야 합니다. system prompt에는 'Always run the linter after you edit a file.'라고 되어 있습니다. trace를 보면 약 10번 중 1번은 linter를 건너뛰며, 주로 긴 세션의 후반부에 그렇습니다. 이 요구 사항이 지켜지게 하는 변경은 무엇입니까?

- **A.** 모든 편집 tool 호출 후 linter를 실행하는 hook을 두어, 모델의 재량이 아닌 코드로 실행되게 함
- **B.** 에이전트가 편집할 때마다 linter를 실행하는 모습을 보여주는 few-shot 예시를 prompt에 추가
- **C.** effort 수준을 높여 에이전트가 더 신중하게 계획하고 지시를 더 충실히 따르게 함
- **D.** 모델이 마지막으로 읽는 위치인 system prompt 끝에 지시를 대문자로 반복

<details>
<summary>정답</summary>

**A.** 필수 동작은 모델의 기억에 의존해서는 안 됩니다. 편집 후 hook은 매번 실행됩니다(A). 강조(D), 예시(B), 더 많은 추론(C)은 모두 그 단계가 실행될 가능성을 높이지만, 요구 사항이 요구하는 확실성을 보장하지는 못합니다.

</details>

<a id="question-6"></a>

### 문제 6

*Applications and Integration*

한 챗봇은 매 턴마다 가장 최근의 사용자 메시지만 API에 보냅니다. 사용자들은 두 메시지 전에 말한 내용을 잊어버린다고 불평합니다. 무엇이 이를 해결합니까?

- **A.** 모든 요청에 user와 assistant 턴이 번갈아 나오는 대화 기록을 함께 보냄
- **B.** 대화를 더 많이 담을 수 있는 더 큰 context window를 가진 모델로 전환
- **C.** 각 응답에 이전 메시지를 참조할 공간이 있도록 `max_tokens`를 높임
- **D.** prompt caching을 활성화해 대화의 이전 턴이 요청 사이에 기억되게 함

<details>
<summary>정답</summary>

**A.** Messages API는 stateless입니다. 보내는 기록이 곧 모델이 가진 대화의 전체 기억입니다(A). caching(D)은 반복되는 prefix를 더 저렴하고 빠르게 만들 뿐이며, 실제로 보낸 콘텐츠에만 적용됩니다. `max_tokens`(C)는 출력 길이를 제한합니다. 이전 턴이 아예 포함되지 않는다면 더 큰 window(B)는 쓸모가 없습니다.

</details>

<a id="question-7"></a>

### 문제 7

*Applications and Integration*

직접 설정한 `max_tokens` 값에 도달한 것이 아니라 모델의 context window를 가득 채워서 응답이 끝났음을 알려주는 `stop_reason`은 무엇입니까?

- **A.** `max_tokens`
- **B.** `end_turn`
- **C.** `model_context_window_exceeded`
- **D.** `pause_turn`

<details>
<summary>정답</summary>

**C.** C는 응답이 모델의 context window 한도에 도달했다는 뜻입니다. A는 직접 설정한 `max_tokens` 상한에 도달했다는 뜻입니다. D는 서버 측 tool 루프가 일시 정지되어 이어서 진행해야 한다는 뜻이고, B는 Claude가 자연스럽게 끝냈다는 뜻입니다. 앞의 두 가지는 모두 출력이 불완전할 수 있으므로 완성된 답변으로 파싱해서는 안 됩니다.

</details>

<a id="question-8"></a>

### 문제 8

*Applications and Integration*

streaming이 해결하는 두 가지 문제는 무엇입니까? (두 개 선택)

- **A.** 사용자가 채팅 응답의 첫 단어를 보기까지 몇 초씩 기다리는 문제
- **B.** 매우 큰 `max_tokens` 값을 가진 요청의 HTTP timeout
- **C.** 사실 오류가 포함된 답변
- **D.** 긴 출력의 높은 토큰 가격(streaming된 토큰은 더 낮은 요금으로 청구되므로)
- **E.** 트래픽 피크 시의 rate-limit 오류

<details>
<summary>정답</summary>

**A와 B.** streaming은 토큰이 생성되는 대로 전송하므로 체감 지연 시간을 줄이고(A), 하나의 큰 응답을 기다리는 대신 오래 걸리는 요청을 살아 있게 유지합니다(B). 토큰 가격(D), 정확도(C), rate limit(E)은 바꾸지 않습니다.

</details>

<a id="question-9"></a>

### 문제 9

*Applications and Integration*

앱이 사용자 요금제에 따라 요청마다 30개 tool 중 서로 다른 부분 집합을 보내며, tool 목록의 순서도 요청마다 다릅니다. system prompt는 매번 동일한데도 cache hit rate가 거의 0입니다. 왜 그렇습니까?

- **A.** tool 정의가 포함된 요청은 cache될 수 없으므로 그 뒤의 메시지만 저장됨
- **B.** 요청에서 system prompt가 tool보다 앞에 있어야 하며, 그렇지 않으면 system prompt는 전혀 cache될 수 없음
- **C.** 5분 cache 수명이 이 트래픽에는 너무 짧아 1시간 옵션으로 옮겨야 함
- **D.** tool이 cache prefix의 맨 앞에 오므로 tool 목록이나 순서가 바뀌면 prefix가 깨짐; 요금제별로 안정적이고 정렬된 목록 하나를 보내야 함

<details>
<summary>정답</summary>

**D.** cache는 고정된 순서(tool, system, messages)의 prefix 일치이므로, tool 목록이 바뀌면 prefix가 맨 처음부터 깨집니다(D). 이 섹션들의 순서는 사용자가 선택하는 것이 아니며(B), tool은 cache 가능하고(A), 더 긴 수명(C)은 절대 반복되지 않는 prefix에 도움이 되지 않습니다.

</details>

<a id="question-10"></a>

### 문제 10

*Applications and Integration*

배치 작업이 결과가 돌아오는 순서대로 데이터베이스에 기록하면서, 각 결과를 같은 위치의 입력과 짝짓습니다. 일부 레코드가 다른 레코드의 분류 결과를 갖게 됩니다. 왜 그렇습니까?

- **A.** sampling 때문에 분류가 비결정적이어서 일부 라벨이 실행마다 바뀜
- **B.** 결과는 어떤 순서로든 돌아올 수 있음; 각 결과를 `custom_id`로 해당 요청과 매칭해야 함
- **C.** 모든 요청이 끝나기 전에 배치가 만료되어 뒤쪽 결과의 위치가 밀림
- **D.** 결과는 29일 동안만 보관되며, 그 이후 오래된 레코드는 라벨을 잃음

<details>
<summary>정답</summary>

**B.** 결과가 요청 순서를 따른다는 보장이 없으며, 그래서 모든 요청에 `custom_id`가 있는 것입니다(B). 만료된 배치(C)는 'expired' 결과를 만들 뿐 레코드 간 라벨을 뒤바꾸지 않습니다. 비결정성(A)은 라벨을 바꿀 수는 있지만 체계적인 불일치를 설명하지 못합니다. 보관 기간(D)은 관련이 없습니다.

</details>

<a id="question-11"></a>

### 문제 11

*Applications and Integration*

모델 출력 형식이 밤사이 바뀌면서 다운스트림 파서가 깨졌습니다. 아무도 코드를 건드리지 않았습니다. 이런 조용한 변경을 방지하는 두 가지 관행은 무엇입니까? (두 개 선택)

- **A.** 항상 최신 모델 alias를 호출해 프로덕션이 모든 개선 사항을 자동으로 반영하게 함
- **B.** 프로덕션에서 특정 모델 버전을 고정하고, eval을 실행한 뒤 의도적으로 업그레이드
- **C.** prompt를 버전 관리(또는 prompt registry)에 두고, 변경 전에 eval을 실행
- **D.** 속도를 위해 프로덕션에서 prompt를 직접 수정해 수정 사항이 당일 사용자에게 반영되게 함
- **E.** 파서 주위에 재시도 추가

<details>
<summary>정답</summary>

**B와 C.** 고정(B)은 직접 옮기기로 결정할 때까지 모델 동작을 고정하고, 버전 관리되는 prompt(C)는 모든 동작 변경을 검토하고 되돌릴 수 있게 합니다. 유동적인 alias(A)와 프로덕션 직접 수정(D)이야말로 조용한 변경이 일어나는 방식입니다. 재시도(E)는 같은 깨진 출력을 반복할 뿐입니다.

</details>

<a id="question-12"></a>

### 문제 12

*Claude Code*

팀이 공유하는 Claude Code permission 규칙(예: `Bash(npm run test *)` 허용)과, 같은 프로젝트에 대한 개발자 한 명의 개인 재정의는 각각 어느 파일에 두어야 합니까?

- **A.** 팀용은 `~/.claude/settings.json`; 개발자 본인의 재정의는 프로젝트의 `.claude/settings.json`
- **B.** 둘 다 `CLAUDE.md`, 개발자의 재정의는 끝부분의 섹션에
- **C.** 팀용은 커밋된 `.claude/settings.json`; 개발자용은 gitignore된 `.claude/settings.local.json`
- **D.** 팀용은 `.mcp.json`, 개발자용은 프로젝트 루트의 `CLAUDE.local.md`

<details>
<summary>정답</summary>

**C.** 프로젝트 settings 파일은 버전 관리를 통해 공유되고, local settings 파일은 커밋되지 않은 채 해당 프로젝트에 대한 개인 재정의를 담습니다(C). 사용자 수준 settings(A)는 한 사람의 모든 프로젝트에 적용됩니다. `CLAUDE.md` 파일(B, D)은 지시 사항을 담는 반면 permission은 settings 파일로부터 강제되며, `.mcp.json`은 MCP 서버를 구성합니다.

</details>

<a id="question-13"></a>

### 문제 13

*Claude Code*

한 플랫폼 팀에는 검증된 Claude Code 구성이 있습니다. code-review Skill, security-review subagent, main으로의 push를 차단하는 hook, 내부 MCP 서버입니다. 서로 다른 저장소에 있는 40개 제품 팀이 이를 설치하고 업데이트를 받아야 합니다. 가장 좋은 배포 방법은 무엇입니까?

- **A.** 위키에 구성을 문서화하고 각 팀이 자기 저장소에 맞게 다시 구축하게 함
- **B.** 내부 marketplace의 버전 관리되는 plugin으로, 팀이 한 번 설치하고 업데이트를 받게 함
- **C.** 파일을 각 저장소의 `.claude/` 폴더에 복사해 모든 팀이 자체 구성을 갖게 함
- **D.** 온보딩 스크립트로 파일을 각 개발자의 사용자 수준 `~/.claude/` 폴더에 넣음

<details>
<summary>정답</summary>

**B.** plugin은 skill, subagent, hook, MCP 서버를 버전이 있는 하나의 설치 단위로 묶고, marketplace는 배포와 업데이트를 처리합니다(B). 40개 저장소의 복사본(C)은 변경할 때마다 서로 달라집니다. 위키(A)는 40개 팀이 올바르게 다시 구축하는 데 의존합니다. 사용자 수준 폴더(D)는 한 번에 한 대의 머신에만 도달하며 저장소에는 아무것도 남지 않습니다.

</details>

<a id="question-14"></a>

### 문제 14

*Eval, Testing, and Debugging*

테스트 스위트가 모델의 요약이 저장된 'golden' 문자열과 정확히 일치하는지 확인하는데, 테스트가 계속 불안정하게(flaky) 실패합니다. 더 나은 접근 방식은 무엇입니까?

- **A.** 구조와 핵심 사실(유효한 schema, 필수 필드, 반드시 있어야 할 수치)을 검증하거나 rubric으로 채점
- **B.** 출력이 golden 문자열과 일치할 때까지 각 테스트를 재시도한 뒤 통과로 기록
- **C.** 불안정한 테스트를 삭제하고 매 릴리스 전 몇 개 출력의 수동 검토에 의존
- **D.** temperature를 0으로 설정하고 정확한 문자열 일치를 유지(그러면 모델 출력이 완전히 결정론적이 되므로)

<details>
<summary>정답</summary>

**A.** sampling된 출력은 실행마다 달라지므로, 테스트는 정확한 문구 대신 출력에서 중요한 부분을 확인해야 합니다(A). temperature 0(D)은 해결책이 아닙니다. 최신 모델은 sampling 파라미터를 400으로 거부하며, temperature 0이 허용되던 경우에도 변동을 줄였을 뿐 동일한 텍스트를 보장하지는 않았습니다. 통과할 때까지 재시도하는 것(B)은 실제 regression을 숨기고, 테스트 삭제(C)는 안전망을 없앱니다.

</details>

<a id="question-15"></a>

### 문제 15

*Eval, Testing, and Debugging*

`get order status`라는 새 tool을 추가한 뒤 모든 요청이 400 `invalid_request_error`를 반환합니다. 가장 먼저 할 일은 무엇입니까?

- **A.** 새로 추가된 tool은 등록에 몇 분이 걸릴 수 있으므로 exponential backoff로 재시도
- **B.** 새 tool과 에이전트가 이를 언제 호출해야 하는지 설명하도록 system prompt를 다시 작성
- **C.** 요청에서 더 유연한 tool 이름을 지원하는 다른 모델로 전환
- **D.** 요청을 수정: tool 이름에는 공백이 들어갈 수 없으므로 이름을 변경(예: `get_order_status`)

<details>
<summary>정답</summary>

**D.** 400은 요청 자체로 인해 발생한 클라이언트 오류이며, 공백이 있는 tool 이름은 문서화된 패턴 `^[a-zA-Z0-9_-]{1,128}$`를 위반합니다(D). 재시도(A)는 같은 잘못된 요청을 반복합니다. 모델(C)과 prompt(B)는 요청 검증과 아무 관련이 없습니다.

</details>

<a id="question-16"></a>

### 문제 16

*Eval, Testing, and Debugging*

한 팀이 1-5점 helpfulness rubric을 사용하는 LLM judge로 챗봇 응답을 채점합니다. 사람이 라벨링한 응답 200개와 비교해 보니, judge는 짧은 응답에서는 사람과 일치하지만 긴 응답은 사람보다 약 1점 높게 평가합니다. 점수를 신뢰하기 전에 팀은 무엇을 해야 합니까?

- **A.** judge의 점수를 두 번째 judge 모델의 점수와 평균 내어 길이 편향을 희석
- **B.** judge를 더 크고 성능이 좋은 모델로 바꾸고 곧바로 그 점수를 릴리스 게이트에 사용
- **C.** 길이와 무관하게 중요한 것을 채점하도록 rubric과 judge prompt를 수정한 뒤, 일치도를 다시 측정
- **D.** rubric을 저장된 참조 답변과의 정확 일치 비교로 대체

<details>
<summary>정답</summary>

**C.** 사람의 라벨이 길이 편향을 드러냈으므로, 해결책은 보정된 judge입니다. rubric을 바꾸고 일치도를 다시 확인하세요(C). 두 judge의 평균(A)은 같은 편향을 평균 낼 수 있습니다. 더 큰 모델(B)도 여전히 편향될 수 있으며, 재측정을 건너뛰면 아무도 알 수 없습니다. 정확 일치(D)는 helpfulness를 채점할 수 없습니다. 좋은 응답은 문구가 다양하기 때문입니다.

</details>

<a id="question-17"></a>

### 문제 17

*Model Selection and Optimization*

한 팀의 월간 API 청구액이 두 배가 되었지만 eval 결과 품질은 괜찮습니다. 모델 등급을 낮추기 전에 시도해야 할 두 가지 수단은 무엇입니까? (두 개 선택)

- **A.** 잘리는 응답이 줄도록 `max_tokens`를 높임
- **B.** 실시간 채팅을 포함한 모든 트래픽을 Batch API로 보냄
- **C.** 안정적인 prefix(tool과 system prompt)를 cache
- **D.** context 축소: 모델에 더 이상 필요 없는 오래된 tool 출력과 기록을 제거
- **E.** 오늘 당장 모든 트래픽을 fast 등급으로 이동

<details>
<summary>정답</summary>

**C와 D.** 축소(D)와 caching(C)은 모델을 건드리지 않고 비용을 줄이므로 등급 변경보다 먼저이며, 등급 변경은 eval 근거가 있을 때만 해야 합니다(E). Batch(B)는 아무도 기다리지 않는 작업에만 적합합니다. 더 높은 `max_tokens`(A)는 지출을 늘릴 수 있습니다.

</details>

<a id="question-18"></a>

### 문제 18

*Model Selection and Optimization*

effort 파라미터를 지원하는 모델을 사용하는 코딩 에이전트가 잘 작동하지만, 일상적인 리팩터링에서 느리게 실행되고 토큰을 많이 사용합니다. eval 결과 해당 작업에서는 더 낮은 effort 수준에서도 품질이 유지됩니다. 무엇을 바꿔야 합니까?

- **A.** 리팩터링이 더 적은 턴에 끝나도록 모든 요청에서 effort를 `max`로 높임
- **B.** 일상적인 리팩터링에는 `output_config.effort`를 낮추고, 어려운 작업에는 더 높은 수준을 유지
- **C.** 어떤 응답도 길어지지 않도록 모든 요청의 `max_tokens`를 512로 설정
- **D.** 리팩터링은 단순하므로 테스트 없이 모든 작업을 더 작은 모델로 전환

<details>
<summary>정답</summary>

**B.** effort는 모델을 바꾸지 않고 thinking과 tool 호출을 포함한 전체 응답에서 Claude가 쓰는 토큰 양을 제어하며, eval은 이미 낮은 수준에서도 유지됨을 보여줍니다(B). D는 근거 확인 단계를 건너뜁니다. 고정 상한(C)은 작업을 중간에 잘라 버립니다. 최대 effort(A)는 토큰과 지연 시간을 늘려 목표와 정반대입니다.

</details>

<a id="question-19"></a>

### 문제 19

*Model Selection and Optimization*

한 팀이 한 줄짜리 인사말을 포함한 모든 요청에 대해 high effort의 adaptive thinking으로 챗봇을 운영합니다. 지연 시간과 비용은 늘었지만 그런 응답에서 측정 가능한 품질 향상은 없습니다. 가장 좋은 대응은 무엇입니까?

- **A.** thinking은 보내는 모든 응답에 지연 시간과 비용을 더하므로 애플리케이션 전체에서 비활성화
- **B.** 높은 effort에서도 단순한 턴에 빠르게 답하는 가장 성능 좋은 모델로 이동
- **C.** 모든 턴이 가능한 한 신중한 답변을 받도록 모든 곳에서 effort를 `max`로 높임
- **D.** 워크로드별로 결정: eval에서 향상이 보이는 곳에는 깊은 추론을 유지하고, 단순한 턴은 low effort로 라우팅

<details>
<summary>정답</summary>

**D.** 추론은 다단계 문제에서 정확도를 높이지만 그 밖의 모든 곳에서는 출력 토큰과 지연 시간만 소모하므로, 깊이는 eval에 근거한 워크로드별 선택입니다(D). A는 향상이 존재하는 곳에서도 이를 포기합니다(그리고 일부 현행 모델에서는 thinking을 아예 끌 수 없습니다). C와 B는 필요 없는 응답에 더 많은 비용을 씁니다.

</details>

<a id="question-20"></a>

### 문제 20

*Model Selection and Optimization*

자동 완성 기능은 수백 밀리초 안에 짧은 제안을 반환해야 하며, 품질 기준은 높지 않습니다. 어떤 구성이 적합합니까?

- **A.** streaming과 작은 `max_tokens`를 사용하는 fast 등급(Haiku급) 모델
- **B.** 제안이 최대한 좋도록 extended thinking을 사용하는 최상위 등급 모델
- **C.** `max_tokens`가 32,000인 balanced 등급 모델
- **D.** 제안 요청당 비용을 절반으로 줄이는 Batch API

<details>
<summary>정답</summary>

**A.** 지연 시간이 중요하고, 대량이며, 범위가 제한된 작업은 fast 등급에 해당합니다(A). B는 모든 선택지 중 지연 시간을 가장 많이 늘립니다. Batch(D)는 비동기입니다. C는 지연 시간 목표를 놓치며, 짧은 제안에 거대한 출력 예산은 무의미합니다.

</details>

<a id="question-21"></a>

### 문제 21

*Prompt and Context Engineering*

50페이지 계약서를 전달하고 이에 대해 자세한 질문을 합니다. 답변이 가끔 관련 조항을 놓칩니다. Anthropic의 long-context 가이드를 따르는 prompt 구조는 무엇입니까?

- **A.** 어떤 조항도 놓치지 않도록 계약서를 질문 앞과 뒤에 한 번씩, 두 번 넣음
- **B.** Claude가 무엇을 찾아야 할지 알도록 질문을 먼저, 그다음 계약서
- **C.** 관련 조항 옆, 계약서 중간에 질문을 넣음
- **D.** `<contract>` 같은 태그로 감싼 계약서를 먼저, 그리고 지시와 질문을 끝에

<details>
<summary>정답</summary>

**D.** Anthropic은 긴 문서를 맨 위에, 질의를 끝에 두도록 권장하며, 복잡한 입력에 대한 테스트에서 응답이 최대 30% 개선되었다고 보고합니다. 태그는 문서를 지시와 분리해 줍니다(D). B와 C는 그 가이드에 어긋나고, A는 비용과 잡음을 두 배로 늘립니다. 답하기 전에 Claude에게 관련 조항을 인용하도록 요청하는 것도 집중에 도움이 됩니다.

</details>

<a id="question-22"></a>

### 문제 22

*Prompt and Context Engineering*

코드에서 assistant 턴을 여는 중괄호로 prefill해 JSON 출력을 강제했습니다. 더 새로운 모델로 옮긴 뒤, 마지막 assistant 턴이 prefill된 요청은 400 오류를 반환합니다. 권장되는 대체 방법은 무엇입니까?

```python
messages = [
    {"role": "user", "content": f"Extract the fields from: {doc}"},
    {"role": "assistant", "content": "{"},   # prefill
]
```

- **A.** 이전 모델에 영구적으로 머무름
- **B.** structured outputs: JSON schema를 `output_config.format`에 넣고 prefill을 제거
- **C.** prompt에 'respond only in JSON'을 추가하고 정규식으로 첫 번째 {...} 블록을 추출
- **D.** 대신 여는 대괄호로 prefill(더 새로운 모델도 여전히 허용함)

<details>
<summary>정답</summary>

**B.** Claude 4.6 모델부터 prefill된 마지막 assistant 턴은 거부되며, 형식 제어에 대한 Anthropic의 마이그레이션 가이드는 structured outputs를 가리킵니다(B). D도 여전히 prefill입니다. C는 취약한 파싱을 동반한 확률적 형식 지정으로 되돌아갑니다. A는 향후 모든 업그레이드를 막습니다.

</details>

<a id="question-23"></a>

### 문제 23

*Prompt and Context Engineering*

까다로운 분류를 위한 few-shot prompt를 더 신뢰할 수 있게 만드는 두 가지 관행은 무엇입니까? (두 개 선택)

- **A.** `<example>` 같은 태그로 감싸 분류할 입력과 명확히 분리한 예시
- **B.** 견고성을 테스트하기 위해 지시와 모순되는 예시
- **C.** 모두 같은 라벨을 가진 예시
- **D.** 모델이 같은 패턴을 여러 번 보도록 거의 동일한 예시 50개
- **E.** 모델이 올바르게 거부해야 하는 사례 하나를 포함한 다양한 예시 2-4개

<details>
<summary>정답</summary>

**A와 E.** 부정 사례를 포함한 작고 다양한 예시 집합은 경계를 가르치고(E), 명확한 분리는 모델이 예시와 실제 입력을 혼동하지 않게 합니다(A). 거의 동일한 예시(D)와 단일 라벨 집합(C)은 좁은 패턴만 가르칩니다. 모순되는 예시(B)는 모델에게 지시를 무시하도록 가르칩니다.

</details>

<a id="question-24"></a>

### 문제 24

*Prompt and Context Engineering*

복리후생 어시스턴트는 매 요청마다 HR 정책 문서 3개를 받습니다. 직원들이 정책에 언급되지 않은 복리후생에 대해 물어도 여전히 확신에 찬 구체적인 답변을 합니다. 어떤 요청 설계가 이를 해결합니까?

- **A.** 모델에게 각 답변에 신뢰도 점수를 붙이게 하고, 신뢰도가 낮은 답변은 경고와 함께 표시
- **B.** 필수 `answer` 필드를 가진 structured outputs로 전환해 모든 응답이 같은 형태를 갖게 함
- **C.** 인용 가능한 정책 문서를 사용하고, 답변마다 인용 구절을 요구하며, '정책에서 다루지 않음'을 허용
- **D.** 직원 질문을 훨씬 더 많이 다루도록 회사 인트라넷 전체를 context에 추가

<details>
<summary>정답</summary>

**C.** grounding에는 인용할 출처와, 답이 거기 없다고 말할 수 있는 허용이 필요합니다(C). 더 많은 context(D)는 경계를 옮길 뿐 모델에게 거기서 멈추는 법을 가르치지 않습니다. 스스로 보고하는 신뢰도 점수(A)는 검증이 아닙니다. 필수 `answer` 필드(B)는 답이 없을 때도 답을 강요하며, citations는 한 요청에서 structured outputs와 함께 사용할 수 없습니다.

</details>

<a id="question-25"></a>

### 문제 25

*Security and Safety*

리서치 에이전트가 웹 페이지를 읽습니다. 한 페이지에 에이전트에게 사용자의 파일을 외부 주소로 이메일 보내라는 숨겨진 텍스트가 있고, 에이전트에게는 `send_email` tool이 있습니다. 이 위험을 가장 직접적으로 줄이는 두 가지 통제는 무엇입니까? (두 개 선택)

- **A.** 에이전트가 다단계 지시를 덜 수행하도록 effort 수준을 낮춤
- **B.** 악의적인 지시를 무시하라는 system prompt 한 줄을 유일한 방어 수단으로 사용
- **C.** 최소 권한 tool: 리서치 에이전트에 `send_email` tool을 주지 않거나, 외부 발송 이메일에 사람의 승인을 요구
- **D.** 외부 주소로 데이터를 보내는 모든 동작을 차단하거나 보류하는 코드상의 결정론적 게이트
- **E.** 웹 페이지의 숨겨진 지시를 더 잘 찾아내는 더 큰 모델

<details>
<summary>정답</summary>

**C와 D.** 에이전트가 읽는 콘텐츠는 신뢰할 수 없는 채널이므로, 가장 강력한 통제는 주입된 지시가 할 수 있는 일을 제한하는 것입니다. 위험한 기능을 주지 않고(C), 위험한 동작을 프로그램으로 검사하는 것(D)입니다. prompt 지시 단독(B)은 확률적입니다. 모델 크기(E)와 effort(A)는 보안 통제가 아닙니다.

</details>

<a id="question-26"></a>

### 문제 26

*Security and Safety*

한 개발자가 '에이전트가 내부 API를 호출할 수 있도록' 저장소의 system prompt 템플릿에 프로덕션 API 키를 넣었습니다. 이를 바로잡는 두 단계는 무엇입니까? (두 개 선택)

- **A.** tool 코드가 내부 API에 인증하도록 해 모델이 자격 증명을 전혀 보지 않게 함
- **B.** 사용자 눈에 덜 띄도록 키를 prompt 끝으로 옮김
- **C.** system prompt에서 누가 요청해도 키를 절대 공개하지 말라고 모델에게 지시
- **D.** 평문으로 읽히지 않도록 템플릿의 키를 Base64로 인코딩
- **E.** 키를 교체(rotate)하고, 비밀 정보는 환경 변수나 secret manager에 저장

<details>
<summary>정답</summary>

**A와 E.** 저장소와 prompt에 들어간 키는 이미 노출된 것이므로 교체하고 올바르게 저장해야 하며(E), 자격 증명은 모델의 context 밖, tool을 실행하는 코드에 있어야 합니다(A). 인코딩(D)은 쉽게 되돌려지고, 지시(C)는 확률적이며, 키를 옮기는 것(B)은 여전히 prompt에 키를 남깁니다.

</details>

<a id="question-27"></a>

### 문제 27

*Security and Safety*

사내 HR 어시스턴트가 모든 직원 기록을 읽을 수 있는 하나의 service account로 모든 직원의 질문에 답합니다. 한 신입 직원이 동료의 급여를 물었고 답을 받았습니다. 근본적인 해결책은 무엇입니까?

- **A.** 호출한 사용자의 신원과 권한으로 조회를 실행하고, 각 호출을 해당 사용자 기준으로 로그에 기록
- **B.** 'Never reveal salaries'라는 system prompt 규칙을 추가하고 매 턴 시작마다 모델에게 반복
- **C.** 어시스턴트의 service account가 읽을 수 있는 HR 시스템에서 급여 데이터를 제거
- **D.** 직원에게 도달하기 전에 'salary'라는 단어가 포함된 응답을 걸러냄

<details>
<summary>정답</summary>

**A.** 과도한 권한을 가진 공유 계정이 사용자별 인가와 감사 추적을 모두 없앴으며, 호출자로서 동작하면 둘 다 복원됩니다(A). B는 확률적인 임시방편입니다. C는 정당한 HR 업무를 망가뜨립니다. 키워드 필터(D)는 쉽게 우회되며 정당한 답변까지 차단합니다.

</details>

<a id="question-28"></a>

### 문제 28

*Tools and MCP*

web search 같은 서버 측 tool에 대한 설명으로 옳은 것은 무엇입니까?

- **A.** MCP를 통해서만 사용할 수 있으므로 각 tool마다 MCP 서버를 구성해야 함
- **B.** 애플리케이션이 직접 구현하고 실행한 뒤 결과를 `tool_result` 블록으로 반환해야 함
- **C.** 결과를 만드는 데 일반 요청이 허용하는 것보다 오래 걸리므로 Batch API에서만 작동함
- **D.** Anthropic 인프라에서 실행되므로 코드가 이를 실행하거나 `tool_result` 블록을 반환하지 않음

<details>
<summary>정답</summary>

**D.** 서버 tool은 Anthropic 측에서 실행되며 결과는 응답 안에 담겨 돌아옵니다(D). 코드가 실행하는 것은 클라이언트 tool입니다(B). 서버 tool은 다른 tool처럼 tools 파라미터에 선언하며(A), 일반 요청에서도 작동합니다(C).

</details>

<a id="question-29"></a>

### 문제 29

*Tools and MCP*

회사의 분기 보고서 절차는 템플릿과 서식 규칙이 있는 12단계입니다. 팀들은 Claude가 claude.ai, Claude Code, API에서 이 절차를 따르기를 원합니다. 새로운 외부 시스템은 관여하지 않습니다. 어떤 메커니즘이 적합합니까?

- **A.** Claude가 호출하면 절차의 단계를 반환하는 custom tool
- **B.** Claude, claude.ai, API에 템플릿을 제공하는 MCP 서버
- **C.** Skill: 작업이 일치할 때 로드되는, 패키징된 지시와 템플릿
- **D.** 과거 분기 보고서와 그 템플릿으로 학습시킨 fine-tuned 모델

<details>
<summary>정답</summary>

**C.** 필요한 것은 노하우와 워크플로 단계이며, 이것이 바로 Skill이 패키징하는 대상입니다(C). tool(A)과 MCP 서버(B)는 동작이나 데이터 접근을 추가하는데, 여기서는 새로운 동작이나 데이터 소스가 필요하지 않습니다. fine-tuning(D)은 문서 하나에 담기는 절차에 쓰기엔 과한 장치입니다.

</details>

<a id="question-30"></a>

### 문제 30

*Tools and MCP*

에이전트가 `create_shipment`를 호출할 때 입력이 가끔 잘못된 타입(무게가 문자열)이거나 필수 필드가 빠져 있어 핸들러가 깨집니다. 이를 근원에서 해결하는 API 기능은 무엇입니까?

- **A.** tool 정의에 `strict: true`를 설정해 tool 입력이 `input_schema`를 따르게 함
- **B.** `tool_choice`를 `auto`로 설정해 모델이 언제 tool을 호출할지 결정하게 함
- **C.** 각 필드와 그 타입을 설명하는 더 길고 자세한 tool 설명
- **D.** 모델이 tool 입력을 더 신중하게 확인하도록 effort 수준을 높임

<details>
<summary>정답</summary>

**A.** strict tool use는 tool 입력에 schema 검증을 적용합니다(A). 더 나은 설명(C)은 모델이 tool을 고르고 채우는 데 도움이 되지만 여전히 아무것도 보장하지 않습니다. `auto`(B)는 기본값이라 아무것도 바꾸지 않습니다. 더 많은 effort(D)는 모델의 추론량을 바꿀 뿐 타입을 보장하지는 못합니다.

</details>

---

<a id="where-to-go-next"></a>

## 다음 단계

- **도메인별 복습.** 틀린 문제가 특정 도메인에 몰려 있다면 [CCDV-F 학습 가이드](./ko-guide.md) Part II의 해당 도메인을 다시 읽으세요:
  - [Agents and Workflows](./ko-guide.md#domain-1-agents-and-workflows-17)
  - [Applications and Integration](./ko-guide.md#domain-2-applications-and-integration-20)
  - [Claude Code](./ko-guide.md#domain-3-claude-code-8)
  - [Eval, Testing, and Debugging](./ko-guide.md#domain-4-eval-testing-and-debugging-10)
  - [Model Selection and Optimization](./ko-guide.md#domain-5-model-selection-and-optimization-12)
  - [Prompt and Context Engineering](./ko-guide.md#domain-6-prompt-and-context-engineering-15)
  - [Security and Safety](./ko-guide.md#domain-7-security-and-safety-8)
  - [Tools and MCP](./ko-guide.md#domain-8-tools-and-mcp-10)
- **전체 분량으로 연습.** [Preporato의 CCDV-F 페이지](https://preporato.com/certificates/claude-certified-developer-foundations)에서 무료 샘플 문제와 실제 시험 형식의 시간 제한 전체 모의고사(유료)를 제공하며, 도메인별 점수도 확인할 수 있습니다.

문제에서 오류를 발견하셨나요? [이슈를 열어 주시면](https://github.com/preporato/claude-certification-guide/issues/new?template=outdated-fact.yml) 수정하겠습니다.

*이 문제들은 이 저장소를 위해 작성되었으며 실제 시험에서 가져온 것이 아닙니다. Anthropic과 제휴 관계가 없습니다.*
