<a id="ccar-f-claude-certified-architect---foundations"></a>

# CCAR-F: Claude Certified Architect - Foundations

Anthropic의 최초 자격증(2026년 3월 12일 출시)이자, 프로덕션 수준의 Claude 시스템을 처음부터 끝까지 구축하는 사람들을 위한 자격증입니다. 다루는 범위는 agentic 아키텍처, multi-agent orchestration, 신뢰성을 위한 prompt 및 context engineering, 그리고 에이전트가 의존하는 도구와 MCP 서버입니다. Anthropic의 최신 시험 가이드(버전 1.2, 2026년 12월)는 시험 코드를 **CCAR-F**로 표기하지만, 예전 자료에서는 CCA-F로 부릅니다.

[CCDV-F](../ccdv-f/ko-README.md)가 플랫폼의 작동 방식을 인증한다면, CCAR-F는 그 작동 방식들을 조합해 실제로 동작하는 시스템을 만드는 능력을 인증합니다.

> **[📖 CCAR-F 완벽 학습 가이드](./ko-guide.md)**: 8개의 기술 챕터, 도메인별 시험 노트, 풀이가 포함된 문제, 안티패턴, 시험 당일 전략을 담은 전체 준비 가이드입니다. 이 페이지는 요약이며, 실제 학습 자료는 가이드입니다.
>
> **연습:** [연습 문제 30개](./ko-practice-questions.md) · [Preporato의 CCAR-F 전체 모의고사](https://preporato.com/certificates/claude-certified-architect)
>
> **다운로드:** [PDF](../downloads/ccar-f-study-guide-ko.pdf) · [EPUB](../downloads/ccar-f-study-guide-ko.epub), 연습 문제 포함
>
> **한눈에 보기:** 8개 챕터 · 코드 예제 18개 · 풀이 문제 12개 · 연습 문제 30개 · 약 12,800단어

<a id="quick-facts"></a>

## 주요 정보

| | |
|---|---|
| 시험 코드 | 공식 가이드(버전 1.2, 2026년 12월) 기준 CCAR-F |
| 응시료 | 1회 응시당 $125 |
| 문항 수 | 60 |
| 시험 시간 | 답안 작성 120분, 총 착석 시간 약 135분 |
| 문항 유형 | 시나리오 기반 객관식 |
| 구성 | 공개된 6개 시나리오 중 4개, 응시할 때마다 무작위 선택 |
| 합격 점수 | 100-1000 환산 점수 기준 720점 |
| 시험 방식 | Pearson VUE, 시험 센터 또는 온라인 감독 |
| 언어 | 영어 또는 일본어 |
| 등록 자격 | Claude Partner Network 소속 조직 재직자, 회사 이메일 필요. 결제는 Pearson 결제 페이지에서 진행 |
| 유효 기간 | 12개월, 만료 전 무료 갱신 평가 |
| 권장 경력 | Claude API, Agent SDK, Claude Code, MCP를 활용한 6개월 이상의 개발 경험 |
| 파트너 등급 | Claude Partner Network 등급 자격 요건에 반영 |

<a id="exam-domains"></a>

## 시험 도메인

| 도메인 | 비중 |
|--------|--------|
| 1. Agentic Architecture & Orchestration | 27% |
| 2. Tool Design & MCP Integration | 18% |
| 3. Claude Code Configuration & Workflows | 20% |
| 4. Prompt Engineering & Structured Output | 20% |
| 5. Context Management & Reliability | 15% |

**버전 1.2의 변경 사항.** 도메인, 비중, 시험 길이, 합격 점수는 그대로입니다. 이제 가이드는 모든 문항을 객관식으로 명시하며, 세 가지 과제에 내용을 추가했습니다. 모두 학습 가이드에서 다룹니다.

- **3.1:** 강제되는 설정으로서의 permission rules와 hooks, 그리고 이들과 CLAUDE.md 중 무엇을 선택할지 ([5.4절](./ko-guide.md#54-permission-rules-and-hooks-enforced-configuration))
- **3.6:** `--max-turns`, `--max-budget-usd`, `--system-prompt`, `--append-system-prompt`, `REVIEW.md` ([5.8절](./ko-guide.md#58-cicd-and-headless-mode))
- **5.1:** sliding window, 그리고 도구 정의가 소비하는 context ([7.2절](./ko-guide.md#72-keeping-context-lean))

이 블루프린트에서 두드러지는 점은 두 가지입니다.

- **Claude Code 비중 20%로 인해 CCAR-F는 프로그램 전체에서 Claude Code 비중이 가장 높은 시험 중 하나입니다.** 설정 계층 구조, subagents, hooks, Skills를 "한 번 써 봤다" 수준을 훨씬 넘어 실무에서 능숙하게 다룰 수 있어야 합니다.
- **Agentic 아키텍처가 무게중심입니다.** 모델이 도구를 사용해 여러 단계의 작업을 계획하고 실행하는 시스템, 그리고 여러 에이전트의 orchestration이 시험의 4분의 1 이상을 차지합니다.

<a id="the-scenario-format"></a>

## 시나리오 형식

공식 가이드는 6개의 시나리오를 공개하며, 응시할 때마다 그중 4개가 무작위로 출제됩니다. 고객 지원 해결 에이전트, Claude Code를 활용한 코드 생성, multi-agent 리서치 시스템, 개발자 생산성 도구, 지속적 통합(CI) 환경의 Claude Code, 구조화된 데이터 추출이 그것입니다. 문제는 이렇게 실행 중인 시스템 안에서 제시되므로, context 관리 실패나 도구 설계 결함에 관한 문제에는 구체적인 아키텍처가 함께 주어집니다. [가이드](./ko-guide.md#the-six-production-scenarios)에서 각 시나리오와 주로 평가하는 내용을 설명합니다.

시나리오는 선택할 수 없으므로 6개 모두 준비하세요. 플래시카드식의 고립된 문제로만 연습하면 실행 중인 시스템 안에서 추론하는 데 대비가 되지 않습니다. 연습의 일부는 반드시 시나리오 형식을 따르도록 하세요.

<a id="study-path-30-days-part-time"></a>

## 학습 경로 (파트타임 약 30일)

1. **1주차: 공식 기본기.** 재직 중인 회사가 [Claude Partner Network](https://claude.com/partners)에 속해 있는지 확인하고(등록에는 회사 이메일이 필요합니다), Partner Academy의 architect 트랙 과정을 이수한 뒤, 6개 시나리오와 샘플 문제를 포함한 공식 시험 가이드를 읽습니다.
2. **2-3주차: 직접 구축.** [Claude Developer Platform 문서](https://platform.claude.com/docs)와 [Claude Code 문서](https://code.claude.com/docs)를 공부하면서 실제로 무언가를 만들어 봅니다. 도구를 갖춘 에이전트, MCP 서버, subagents와 hooks를 사용하는 Claude Code 워크플로 등입니다. 시험 문제는 프로덕션 판단력을 바탕으로 출제되며, 그 판단력은 직접 만들어 보면서 얻게 됩니다.
3. **4주차: 실력 점검.** 시나리오 형식의 실전 길이 시간제 모의고사를 풀고, 도메인별 결과를 검토한 뒤, 남은 기간은 가장 약한 두 도메인에 집중합니다.

<a id="common-mistakes"></a>

## 흔한 실수

- Claude Code 도메인을 과소평가하는 것. API로만 에이전트를 만들어 온 엔지니어는 시험의 5분의 1에 해당하는 이 영역에서 대부분의 점수를 잃는 경우가 많습니다.
- 시스템이 아닌 정의 위주로 준비하는 것. 시나리오 형식은 암기 위주의 준비를 불리하게 만듭니다.
- 시험이 평가하는 내용과 최신 모델이 허용하는 내용을 혼동하는 것. 가이드는 구조화된 추출을 위해 `"any"` 같은 `tool_choice` 값을 평가하지만, 현재 Opus, Sonnet, Fable 모델은 강제 tool choice를 거부합니다. 둘 다 알아 두세요. 학습 가이드에 차이가 나는 부분을 표시해 두었습니다.
- 합격 후 자격을 만료시키는 것. 12개월이 되기 전에는 갱신 평가가 무료이지만, 그 이후에는 정가의 감독 시험을 다시 치러야 합니다.
- 충동적으로 재응시를 예약하는 것. 매 응시마다 전액을 내야 하며, 불합격할 때마다 대기 기간이 14일에서 30일, 90일로 늘어납니다.

<a id="resources"></a>

## 자료

**공식 (무료):**
- Anthropic Partner Academy의 [Claude Certified Architect - Foundations](https://anthropic-partners.skilljar.com/claude-certified-architect-foundations-certification): 시험 가이드, 과정, 등록
- [Claude Developer Platform 문서](https://platform.claude.com/docs) 및 [Claude Code 문서](https://code.claude.com/docs)

**무료 아티클:**
- [CCAR-F 완벽 가이드](https://preporato.com/blog/claude-certified-architect-complete-guide-2026)
- [30일 학습 계획](https://preporato.com/blog/cca-f-study-plan-30-day-preparation)
- [CCAR-F vs CCAR-P: 무엇을 응시할까](https://preporato.com/blog/cca-f-vs-ccar-p-which-claude-certification-2026)

**연습:**
- 이 저장소의 [해설이 포함된 연습 문제 30개](./ko-practice-questions.md) (무료)
- [Preporato의 CCAR-F 페이지](https://preporato.com/certificates/claude-certified-architect): 무료 샘플 문제로 시작한 뒤 아래의 전체 모의고사로
- (유료) 정확한 도메인 비중에 맞춰 구성된 [시나리오 형식의 실전 길이 모의고사 6회분과 500장 플래시카드 덱](https://preporato.com/certificates/claude-certified-architect)
- (유료) [12개의 실습 프로젝트](https://preporato.com/certificates/claude-certified-architect): 직접 만들어 제출하는 과제(agentic loop, hub-and-spoke 시스템, MCP 서버, 추출 파이프라인)를 루브릭에 따라 자동 채점
