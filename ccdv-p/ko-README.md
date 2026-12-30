# CCDV-P: Claude Certified Developer - Professional

2026년 11월 17일부터 응시가 가능해진 운영자를 위한 자격증입니다. CCDV-P는 엔지니어가 Claude 애플리케이션과 에이전트를 대규모 프로덕션 환경에서 운영할 수 있는지를 검증합니다. 부하 상황에서도 안정성을 유지하고, 계측과 모니터링을 수행하며, 장애를 진단하고 인시던트 대응을 이끌고, 평가(evaluation)로 릴리스를 통제하고, 전체 fleet에 걸쳐 비용과 지연 시간을 관리하며, 도구를 사용하는 에이전트를 악의적인 입력으로부터 강화하고, 코딩 에이전트 fleet을 감독하는 능력이 그 대상입니다.

> **[📖 CCDV-P 완전 학습 가이드](./ko-guide.md)**: 8개 장(시험 도메인별 1장), 도메인별 시험 노트, 풀이가 포함된 예제 문제, 함정 선택지, 시험 당일 전략을 담은 전체 준비 가이드입니다. 이 페이지는 요약이며, 실제 학습 자료는 가이드입니다.
>
> **연습:** [연습 문제 30개](./ko-practice-questions.md) · [Preporato의 CCDV-P 전체 모의고사](https://preporato.com/certificates/claude-certified-developer-professional)
>
> **다운로드:** [PDF](../downloads/ccdv-p-study-guide-ko.pdf) · [EPUB](../downloads/ccdv-p-study-guide-ko.epub), 연습 문제 포함
>
> **한눈에 보기:** 8개 장 · 풀이 예제 12개 · 연습 문제 30개 · 약 9,600 단어

<a id="quick-facts"></a>

## 핵심 정보

| | |
|---|---|
| 응시료 | 회당 $175 |
| 문항 수 | 70문항: 채점 60문항, 비채점 10문항 |
| 시험 시간 | 답안 작성 120분, 총 착석 시간 약 135분 |
| 문항 유형 | 시나리오 기반 객관식 및 복수 응답형; 각 문항에 선택해야 할 응답 수가 명시됨 |
| 합격 점수 | 100-1000 환산 점수 기준 720점, 성적표에 도메인별 정답률 표시 |
| 시험 방식 | Pearson VUE, 온라인 감독 또는 시험 센터 |
| 언어 | 영어 또는 일본어 |
| 등록 자격 | Claude Partner Network 소속 조직 재직자(회사 이메일 필요); 결제는 Pearson 결제 페이지에서 진행 |
| 선수 조건 | 없음; CCDV-F 준비를 권장하며 그 범위는 기본 지식으로 간주됨 |
| 유효 기간 | 12개월, 만료 전 무료 갱신 평가 |
| 시험 가이드 | 버전 1.0, 2026년 11월 |
| 파트너 등급 | Claude Partner Network 등급 자격 요건에 반영됨 |

<a id="exam-domains"></a>

## 시험 도메인

| 도메인 | 비중 |
|--------|--------|
| 1. Advanced Agent Architecture and Orchestration (고급 에이전트 아키텍처 및 오케스트레이션) | 17% |
| 2. Production Integration, Reliability, and Knowledge Grounding (프로덕션 통합, 신뢰성, 지식 grounding) | 20% |
| 3. Observability and Production Monitoring (관측성 및 프로덕션 모니터링) | 12% |
| 4. Advanced Debugging and Incident Response (고급 디버깅 및 인시던트 대응) | 10% |
| 5. Evaluation Engineering and Quality Assurance (평가 엔지니어링 및 품질 보증) | 12% |
| 6. Cost and Latency Optimization at Scale (대규모 비용 및 지연 시간 최적화) | 8% |
| 7. Runtime Guardrails and Production Security (런타임 가드레일 및 프로덕션 보안) | 11% |
| 8. Agent Fleet Operations for Software Delivery (소프트웨어 딜리버리를 위한 에이전트 fleet 운영) | 10% |

대부분의 문항은 실행 중인 시스템에서 나온 증거(오류 구성, 사용량 수치, trace 코호트, judge의 일치율, red-team 발견 사항)를 제시하고, 무엇이 그 원인이며 무엇이 해결책인지를 묻습니다. 공식 가이드의 샘플 문제 세 개가 그 기조를 보여 줍니다. 모든 것을 재시도하는 대신 stop 조건에 따라 재시도를 분기하고, 위치 편향이 있는 judge는 사람과 일치할 때까지 게이트 역할을 맡기지 않으며, 데이터 유출 경로는 더 강한 프롬프트가 아니라 결정론적(deterministic) 통제로 차단합니다.

<a id="ccdv-p-or-ccar-p"></a>

## CCDV-P인가, CCAR-P인가?

두 시험 모두 통합, 평가, 안전성을 다루는 $175짜리 프로페셔널 시험입니다. 아키텍트 시험([CCAR-P](../ccar-p/ko-README.md))은 어떤 설계를 선택할지, 이해관계자에게 무엇을 약속할지, 어떻게 거버넌스할지를 묻습니다. 개발자 시험은 시스템이 가동된 이후 어떻게 운영할지를 묻습니다. 즉 측정하고, 디버깅하고, 변경 사항을 안전하게 릴리스하며, 보안과 비용 효율을 유지하는 방법입니다. Claude 시스템의 온콜(on-call)이 업무라면 이 시험이 맞습니다.

<a id="study-path-6-weeks-part-time"></a>

## 학습 경로 (파트타임 약 6주)

1. **1주차: 공식 기본기.** 소속 회사가 [Claude Partner Network](https://claude.com/partners)에 속해 있는지 확인하고(등록에 회사 이메일 필요), 시험 가이드를 전부 읽고, 무료 Developer - Professional 준비 과정을 수강하고, CCDV-F 범위를 복습합니다.
2. **2-5주차: 직접 운영해 보기.** 공식 가이드는 분산 tracing과 비용 telemetry, SLI와 SLO, 릴리스를 통제하는 평가 스위트, 계층형 가드레일, 인시던트 및 포스트모템 관행을 갖춘, 도구를 사용하는 에이전트를 최소 하나 프로덕션에서 운영해 볼 것을 요구합니다. 바로 그런 시스템을 구축하거나 도입하고, red-team 테스트를 하고, 그 시스템을 대상으로 병렬 및 무인(unattended) Claude Code 작업을 실행해 보세요.
3. **6주차: 보정하기.** 실전 길이의 시간 제한 모의고사를 치르고 도메인별로 복습합니다. 가장 큰 도메인이 20%이므로 고른 대비가 결과를 좌우합니다.

<a id="common-mistakes"></a>

## 흔한 실수

- 증거가 아니라 기능 위주로 준비하는 것. 거의 모든 문항이 "시스템이 이렇게 동작했다. 원인은 무엇인가?"입니다.
- 모든 경우에 하나의 재시도 경로를 쓰는 것. rate limit, 길이 제한 stop, 거부(refusal), context window stop은 각각 별도의 처리가 필요합니다.
- judge, 게이트, AI 리뷰어를 사람 기준으로 보정하기 전에 신뢰하는 것.
- 결정론적 차단이 필요한 곳에서 프롬프트 지시나 로깅을 보안 통제로 취급하는 것.
- permission mode, 도구 목록, 턴 제한, 예산 없이 무인 실행을 돌리는 것: 중간에 멈추거나 비용이 불어납니다.
- 자격증을 만료시키는 것: 12개월이 되기 전에는 무료로 갱신할 수 있지만, 그 이후에는 정가의 감독 시험을 다시 치러야 합니다.

<a id="resources"></a>

## 자료

**공식 (무료):**
- Anthropic Partner Academy의 [Claude Certified Developer - Professional](https://anthropic-partners.skilljar.com/claude-certified-developer-professional-certification): 시험 가이드, 무료 준비 과정, 등록
- [Claude Developer Platform 문서](https://platform.claude.com/docs) 및 [Claude Code 문서](https://code.claude.com/docs)

**무료 아티클:**
- [CCDV-P란 무엇인가?](https://preporato.com/blog/what-is-claude-developer-professional-ccdv-p)
- [시험 가이드 해설](https://preporato.com/blog/claude-certified-developer-professional-exam-guide-2026)
- [치트 시트](https://preporato.com/blog/claude-developer-professional-cheat-sheet-2026)
- [6주 학습 계획](https://preporato.com/blog/claude-developer-professional-study-plan-2026)
- [CCDV-F vs CCDV-P](https://preporato.com/blog/ccdv-f-vs-claude-certified-developer-professional-2026)

**연습:**
- 이 저장소의 [해설 포함 연습 문제 30개](./ko-practice-questions.md) (무료)
- [Preporato의 CCDV-P 페이지](https://preporato.com/certificates/claude-certified-developer-professional): 무료 샘플 문제와 (유료) 실전 길이의 시간 제한 모의고사, 500장 플래시카드 덱
