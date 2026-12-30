<a id="ccdv-f-claude-certified-developer---foundations"></a>

# CCDV-F: Claude Certified Developer - Foundations

개발자를 위한 자격증입니다. CCDV-F는 엔지니어가 Claude 플랫폼에서 실제 애플리케이션을 구축할 수 있는지를 검증합니다. 워크플로와 에이전트 중 무엇을 선택할지 판단하고, Messages API를 올바르게 호출하고, tool과 MCP를 연결하고, 비용을 통제하고, 문서에 근거한 답변을 만들고, 안전하고 테스트되었으며 디버깅 가능한 시스템을 출시하는 능력이 그 대상입니다.

> **[📖 CCDV-F 완전 학습 가이드](./ko-guide.md)**: 8개의 기술 챕터(시험 도메인당 하나), 도메인별 시험 노트, 풀이 예제, 함정 선택지, 시험 당일 전략을 담은 전체 준비 가이드입니다. 이 페이지는 요약이며, 실제 학습 자료는 가이드입니다.
>
> **연습:** [연습 문제 30개](./ko-practice-questions.md) · [Preporato의 CCDV-F 전체 모의고사](https://preporato.com/certificates/claude-certified-developer-foundations)
>
> **다운로드:** [PDF](../downloads/ccdv-f-study-guide-ko.pdf) · [EPUB](../downloads/ccdv-f-study-guide-ko.epub), 연습 문제 포함
>
> **한눈에 보기:** 8개 챕터 · 코드 예제 12개 · 풀이 문제 15개 · 연습 문제 30개 · 약 11,100단어

<a id="quick-facts"></a>

## 핵심 정보

| | |
|---|---|
| 응시료 | 회당 $125 |
| 문항 수 | 70문항: 채점 60문항, 비채점 10문항 |
| 시간 | 답안 작성 120분, 총 착석 시간 약 135분 |
| 문항 유형 | 시나리오 기반; 각 문항에 선택해야 할 응답 수가 명시됨 |
| 합격 점수 | 100-1000 환산 점수 중 720점 |
| 응시 방식 | Pearson VUE, 온라인 감독 또는 시험 센터 |
| 언어 | 영어 또는 일본어 |
| 등록 자격 | Claude Partner Network 소속 조직 재직자, 회사 이메일 필요; 결제는 Pearson 결제 페이지에서 진행 |
| 유효 기간 | 12개월, 만료 전 무료 갱신 평가 |
| 시험 가이드 | 버전 1.1, 2026년 12월 7일 시행 |
| 권장 경력 | 소프트웨어 엔지니어링 1-5년, Claude 또는 LLM 실무 경험 6개월 이상, Python 또는 TypeScript, REST API, 커맨드 라인에 능숙 |
| 파트너 등급 | Claude Partner Network 등급 자격 요건에 반영됨 |

<a id="exam-domains"></a>

## 시험 도메인

| 도메인 | 비중 |
|--------|--------|
| 1. Agents and Workflows | 17% |
| 2. Applications and Integration | 20% |
| 3. Claude Code | 8% |
| 4. Eval, Testing, and Debugging | 10% |
| 5. Model Selection and Optimization | 12% |
| 6. Prompt and Context Engineering | 15% |
| 7. Security and Safety | 8% |
| 8. Tools and MCP | 10% |

출제 비중은 고르게 분산되어 있습니다. 가장 큰 도메인이 시험의 5분의 1이고, 가장 작은 세 도메인을 합치면 4분의 1이 넘습니다. 문항은 엔지니어링 판단을 묻습니다. trace, 에러 본문, 요청, 사용량 수치를 읽고 원인을 해결하는 변경을 고르는 식입니다. 에이전트는 Claude Agent SDK, 직접 작성한 루프, 또는 Managed Agents로 구축하며, tool은 모델이 외부 tool과 데이터를 발견하고 호출하는 방식을 표준화한 개방형 프로토콜인 Model Context Protocol(MCP)을 통해 연결됩니다.

<a id="study-path-4-weeks-part-time"></a>

## 학습 경로 (파트타임 약 4주)

1. **1주차: 공식 기본기.** 소속 회사가 [Claude Partner Network](https://claude.com/partners)에 속해 있는지 확인하고(등록에 회사 이메일 필요), 최신 시험 가이드를 읽고, Partner Academy 준비 과정을 수료하세요.
2. **2-3주차: 플랫폼 위에서 직접 구축.** 공식 가이드는 custom tool 또는 MCP 서버, structured outputs, prompt caching, golden set 기반 평가, 결정론적 guardrail을 갖춘 tool 사용 에이전트 하나를 실제로 출시해 볼 것을 요구합니다. 정확히 그것을 만든 다음, Rules 파일, Skill, hook, headless 모드를 사용해 Claude Code에서 하루를 보내세요.
3. **4주차: 실력 점검.** 실제 시간 제한을 둔 전체 모의고사를 치른 뒤 도메인별로 복습하세요. 20%를 넘는 도메인이 없으므로 고른 준비가 합격을 좌우합니다.

<a id="common-mistakes"></a>

## 흔한 실수

- 작은 도메인을 선택 사항으로 취급하기. Claude Code, 보안, 평가를 합치면 시험의 4분의 1이 넘습니다. 2026년 12월 이전에 작성된 자료는 그중 두 도메인에 각각 3%만 배정합니다([변경 사항](../ko-README.md#what-changed-in-december-2026)).
- 이전 모델 시절의 습관에 의존하기: 결정론을 위한 temperature 0, thinking을 위한 `budget_tokens`, JSON을 위한 prefill, 강제 tool choice는 모두 최신 모델에서 거부됩니다.
- API는 알지만 비용 구조는 모르기: 변경 주기에 따라 배치한 cache breakpoint, batching, effort가 모델 등급 하향보다 먼저입니다.
- 자격증 만료 방치하기: 12개월이 되기 전에는 갱신이 무료지만, 그 이후에는 정가의 감독 시험을 다시 치러야 합니다.

<a id="resources"></a>

## 자료

**공식 (무료):**
- Anthropic Partner Academy의 [Claude Certified Developer - Foundations](https://anthropic-partners.skilljar.com/claude-certified-developer-foundations-certification): 시험 가이드, 준비 과정, 등록
- [Claude Developer Platform 문서](https://platform.claude.com/docs) 및 [Claude Code 문서](https://code.claude.com/docs)

**무료 아티클:**
- [2026년 12월 변경 사항](https://preporato.com/blog/ccdv-f-exam-changes-december-2026)
- [CCDV-F 완전 가이드](https://preporato.com/blog/claude-certified-developer-foundations-complete-guide-2026)
- [4주 학습 계획](https://preporato.com/blog/ccdv-f-study-plan-4-week-preparation-2026)
- [CCDV-F vs CCAR-F: 무엇을 응시할까](https://preporato.com/blog/ccdv-f-vs-cca-f-which-claude-certification-2026)

**연습:**
- 이 저장소의 [해설이 포함된 연습 문제 30개](./ko-practice-questions.md) (무료)
- [Preporato의 CCDV-F 페이지](https://preporato.com/certificates/claude-certified-developer-foundations): 무료 샘플 문제, 그리고 (유료) 시간 제한이 있는 전체 모의고사, 500장 플래시카드 덱, 자동 채점되는 실습 프로젝트
