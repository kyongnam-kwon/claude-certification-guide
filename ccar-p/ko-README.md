<a id="ccar-p-claude-certified-architect---professional"></a>

# CCAR-P: Claude Certified Architect - Professional

> **[📖 CCAR-P 완벽 학습 가이드](./ko-guide.md)**: 8개 챕터, 도메인별 시험 노트, 풀이가 포함된 예제 문제, 12가지 함정 답안, 시험 당일 전략을 담은 전체 준비 가이드입니다. 이 페이지는 요약본이며, 실제 학습 자료는 가이드입니다.
>
> **연습:** [연습 문제 30개](./ko-practice-questions.md) · [Preporato의 CCAR-P 전체 모의고사](https://preporato.com/certificates/claude-certified-architect-professional)
>
> **다운로드:** [PDF](../downloads/ccar-p-study-guide-ko.pdf) · [EPUB](../downloads/ccar-p-study-guide-ko.epub), 연습 문제 포함
>
> **한눈에 보기:** 8개 챕터 · 코드 예제 7개 · 풀이 예제 문제 15개 · 연습 문제 30개 · 약 11,000단어

아키텍트를 위한 Professional 레벨 자격증입니다. CCAR-P는 Claude 솔루션의 전체 수명 주기에 책임을 지는 사람을 인증합니다. 모호한 비즈니스 요청을 아키텍처로 전환하고, 통합 메커니즘을 선택하며, 첫날부터 평가와 거버넌스를 시스템에 설계해 넣고, 이해관계자의 기대치를 관리하며, 결과물을 구축하고 운영하는 팀을 지원하는 역할입니다. 같은 레벨의 자매 자격증인 [CCDV-P](../ccdv-p/ko-README.md)는 이러한 시스템을 프로덕션에서 운영하는 엔지니어를 인증합니다.

<a id="quick-facts"></a>

## 주요 정보

| | |
|---|---|
| 응시료 | 1회 응시당 $175 |
| 문항 수 | 70문항: 채점 60문항, 비채점 10문항 |
| 시험 시간 | 답안 작성 120분, 총 착석 시간 약 135분 |
| 문항 유형 | 시나리오 기반; 각 문항에 선택할 응답 수가 명시됨 |
| 합격 점수 | 100-1000 환산 점수 중 720점 |
| 시험 방식 | Pearson VUE, 시험 센터 또는 온라인 감독 |
| 언어 | 영어 또는 일본어 |
| 응시 자격 | Claude Partner Network 소속 조직 재직자(회사 이메일 필요); 결제는 Pearson 결제 페이지에서 진행 |
| 유효 기간 | 12개월, 만료 전 무료 갱신 평가 |
| 시험 가이드 | 버전 1.1, 2026년 12월 7일부터 적용 |
| 사전 요건 | 공식 요건 없음; CCAR-F는 선택 사항이며, 대부분의 응시자는 Foundations 용어를 먼저 익히는 것이 유리함 |
| 권장 경력 | 시스템 아키텍처 또는 플랫폼 엔지니어링 3년 이상, 프로덕션 Claude 또는 LLM 솔루션 제공 경험 6개월 이상 |
| 파트너 티어 | Claude Partner Network 티어 자격 요건에 반영됨 |

<a id="exam-domains"></a>

## 시험 도메인

| 도메인 | 비중 |
|--------|--------|
| 1. 솔루션 설계 및 아키텍처 | 18% |
| 2. Claude 모델, 프롬프팅, 컨텍스트 엔지니어링 | 13% |
| 3. 통합 | 21% |
| 4. 평가, 테스트, 최적화 | 17% |
| 5. 거버넌스, 안전, 리스크 관리 | 16% |
| 6. 이해관계자 커뮤니케이션 및 수명 주기 관리 | 7% |
| 7. 개발자 생산성 및 운영 지원 | 8% |

<a id="what-the-exam-actually-tests"></a>

## 시험이 실제로 평가하는 것

블루프린트는 엔터프라이즈 프로젝트처럼 구성되어 있습니다.

- **통합(가장 큰 도메인, 21%)**: MCP 대 직접 API 대 agent-to-agent 연결, 최소 권한 도구 접근, retrieval 아키텍처, 그리고 모든 연결을 둘러싼 신뢰성 제어.
- **평가와 거버넌스를 합치면 시험의 3분의 1입니다**: 한쪽에는 커버리지 공백, judge 편향, 실험 설계, 모델 마이그레이션이 있고, 다른 쪽에는 guardrail, human-in-the-loop 배치, injection 공격 표면, 컴플라이언스 제어가 있습니다.
- **이해관계자 커뮤니케이션은 7%에 불과하지만, 여전히 점수를 잃는 영역입니다.** 디스커버리, 확률적 시스템이 실제로 지킬 수 있는 약속, 잔여 리스크를 포함한 의사결정 기록, 시스템을 운영할 팀으로의 인계가 모두 출제되며, 기술적으로 뛰어난 응시자일수록 이를 건너뛰는 경향이 있습니다.

시나리오 문제는 벼락치기로는 얻기 어려운 판단력을 요구합니다. 이는 의도된 것입니다. 이 시험은 구현 능력이 아니라 솔루션 오너십을 인증하며, 구현 능력은 이미 Foundations 티어에서 다룹니다.

<a id="study-path-6-weeks-part-time"></a>

## 학습 경로(파트타임 약 6주)

1. **1-2주차: 공식 기준선과 공백 파악.** 소속 회사가 [Claude Partner Network](https://claude.com/partners)에 가입되어 있는지 확인하고(등록 시 회사 이메일 필요), 최신 시험 가이드를 읽고, Partner Academy 아키텍트 과정을 이수한 뒤, 일곱 개 도메인 전체에 대해 자신의 경험을 대조해 보세요. 대부분의 응시자는 기술보다 거버넌스나 평가에서 공백을 발견합니다.
2. **3-4주차: 엔터프라이즈 도메인 심화.** [Claude Developer Platform 문서](https://platform.claude.com/docs)와 [Claude Code 문서](https://code.claude.com/docs)에서 통합 패턴, 평가 설계, guardrail, 배포 환경을 학습하고, 컴플라이언스 체계가 LLM 시스템에 어떻게 적용되는지 공부하세요. 실제 이해관계자를 대상으로 디스커버리를 진행하거나 아키텍처 의사결정 기록(ADR)을 작성해 본 적이 없다면, 가상의 프로젝트로 처음부터 끝까지 연습해 보세요.
3. **5-6주차: 보정.** 실제 시험과 같은 분량과 시간 제한의 모의고사를 풀어 보세요. 도메인별 분석 결과를 철저히 활용하세요. 도메인이 일곱 개이므로, 전체 평균이 넉넉해 보여도 그 안에 낙제 수준의 도메인이 숨어 있을 수 있습니다.

<a id="common-mistakes"></a>

## 흔한 실수

- 더 어려운 CCAR-F처럼 준비하는 것. Professional 시험은 대부분의 문항을 코드보다 위 수준, 즉 아키텍처, 평가, 거버넌스, 커뮤니케이션 수준에서 출제합니다.
- 2026년 12월 이전에 작성된 자료로 공부하는 것. 그런 자료는 63문항과 이전 비중을 기준으로 합니다. 이후 통합, 평가, 거버넌스의 비중이 커졌고, 이해관계자 커뮤니케이션은 절반으로 줄었습니다([자세히](../ko-README.md#what-changed-in-december-2026)).
- zero data retention을 data residency와 혼동하거나, 모든 기능이 모든 클라우드 플랫폼에서 제공된다고 가정하는 것.
- 자격증을 만료시키는 것: 12개월이 되기 전에는 갱신이 무료지만, 이후에는 정가의 감독 시험을 다시 치러야 합니다.
- 충동적으로 재응시를 예약하는 것: 매 응시마다 전액을 지불해야 하며, 불합격할 때마다 대기 기간이 14일에서 30일, 90일로 늘어납니다.

<a id="resources"></a>

## 자료

**공식(무료):**
- Anthropic Partner Academy의 [Claude Certified Architect - Professional](https://anthropic-partners.skilljar.com/claude-certified-architect-professional-certification): 시험 가이드, 과정, 등록
- [Claude Developer Platform 문서](https://platform.claude.com/docs) 및 [Claude Code 문서](https://code.claude.com/docs)

**무료 아티클:**
- [2026년 12월 변경 사항](https://preporato.com/blog/ccar-p-exam-changes-december-2026)
- [CCAR-P 완벽 가이드](https://preporato.com/blog/claude-certified-architect-professional-complete-guide-2026)
- [6주 학습 계획](https://preporato.com/blog/ccar-p-study-plan-6-week-preparation-2026)
- [CCAR-F vs CCAR-P: 어느 것을 응시할까](https://preporato.com/blog/cca-f-vs-ccar-p-which-claude-certification-2026)
- [Developer - Professional vs Architect - Professional](https://preporato.com/blog/claude-developer-professional-vs-architect-professional-2026)

**연습:**
- 이 저장소의 [해설이 포함된 연습 문제 30개](./ko-practice-questions.md)(무료)
- [Preporato의 CCAR-P 페이지](https://preporato.com/certificates/claude-certified-architect-professional): 무료 샘플 문제, 그리고 (유료) 실전 분량의 시간 제한 모의고사, 500장 플래시카드 덱, 자동 채점되는 build-and-submit 프로젝트
