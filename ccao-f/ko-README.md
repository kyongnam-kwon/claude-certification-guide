# CCAO-F: Claude Certified Associate - Foundations

코드, API 지식, 엔지니어링 배경이 전혀 필요 없는 유일한 Claude 자격증입니다. CCAO-F는 실무자가 비즈니스 업무에서 Claude를 핵심 생산성 도구로 활용할 수 있는지를 검증합니다. 즉, 작업을 정확하게 지시하고, 결과물을 활용하기 전에 판단하고, 알맞은 기능과 모델을 고르고, 반복 업무를 위해 Claude를 설정하고, 데이터 보호와 거버넌스 측면에서 올바르게 판단하는 능력입니다.

> **[📖 CCAO-F 완벽 학습 가이드](./ko-guide.md)**: 6개 장(시험 도메인당 1개 장), 도메인별 시험 노트, 풀이 문제, 함정 답안, 시험 당일 전략을 담은 전체 준비 가이드입니다. 이 페이지는 요약이고, 가이드가 실제 학습 자료입니다.
>
> **연습:** [연습 문제 30개](./ko-practice-questions.md) · [Preporato의 CCAO-F 전체 모의고사](https://preporato.com/certificates/claude-certified-associate-foundations)
>
> **다운로드:** [PDF](../downloads/ccao-f-study-guide-ko.pdf) · [EPUB](../downloads/ccao-f-study-guide-ko.epub) (연습 문제 포함)
>
> **한눈에 보기:** 6개 장 · 텍스트 기반 풀이 시나리오(비기술 시험, 코드 없음) · 풀이 문제 12개 · 연습 문제 30개 · 약 8,100단어(영문 기준)

<a id="quick-facts"></a>

## 주요 정보

| | |
|---|---|
| 응시료 | 회당 $99 (프로그램에서 가장 접근하기 쉬운 입문 시험) |
| 문항 수 | 70문항: 채점 60문항, 비채점 10문항 |
| 시험 시간 | 응답 시간 120분, 전체 착석 시간 약 135분 |
| 문항 유형 | 시나리오 기반; 각 문항에 선택해야 할 응답 개수가 명시됨 |
| 합격 점수 | 100~1000 환산 점수 중 720점 |
| 응시 방식 | Pearson VUE, 온라인 감독 또는 시험 센터 |
| 언어 | 영어 또는 일본어 |
| 등록 자격 | Claude Partner Network 소속 조직 근무자(회사 이메일 필요); 결제는 Pearson 결제 페이지에서 진행 |
| 유효 기간 | 12개월, 만료 전 무료 갱신 평가 |
| 시험 가이드 | 버전 1.1, 2026년 12월 7일 시행 |
| 권장 경험 | 업무 환경에서 Claude를 정기적으로 직접 사용한 경험 |
| 파트너 등급 | CCAO-F는 Claude Partner Network 등급 자격 요건에 포함되지 않음 |

<a id="exam-domains"></a>

## 시험 도메인

| 도메인 | 비중 |
|--------|--------|
| 1. 작업 정의 및 프롬프팅 (Task Definition and Prompting) | 15% |
| 2. 결과물 평가 및 품질 관리 (Output Evaluation and Quality Control) | 20% |
| 3. 기능, 모델, 컨텍스트 선택 (Capability, Model, and Context Selection) | 15% |
| 4. 워크플로 설계 및 통합 (Workflow Design and Integration) | 18% |
| 5. 구성 및 지식 관리 (Configuration and Knowledge Management) | 15% |
| 6. 책임 있는 사용, 데이터 보호, 거버넌스 (Responsible Use, Data Protection, and Governance) | 17% |

<a id="what-the-exam-actually-tests"></a>

## 시험이 실제로 다루는 내용

비즈니스 헤비 유저가 매일 다루는 제품 기능:

- **Projects**: 지침(instructions), 지식(knowledge), Skills, 자체 메모리를 갖춘 작업 공간
- 수정하고 공유하는 결과물을 위한 **Artifacts**
- **Research**, 업로드한 파일에 대한 **코드 실행 기반 분석**, Google Drive·Gmail·캘린더와의 **커넥터(connectors)**
- 매번 같은 방식으로 절차나 템플릿을 적용하는 **Skills**
- **메모리와 시크릿(incognito) 채팅**: Claude가 무엇을, 얼마나 오래 보관하는지, 그리고 이를 어떻게 깔끔하게 관리하는지
- **모델 등급과 effort**: 작업에 맞게 비용, 속도, 품질을 맞추는 것

판단력에도 그만큼의 비중이 있습니다. 결과물 평가가 가장 비중이 큰 도메인이고, 거버넌스가 그 뒤를 바짝 따릅니다. 결과물을 출처와 대조해 확인하기, 결과물에 어느 정도의 검토가 필요한지 결정하기, 워크플로의 각 단계를 Claude가 하는 일·사람이 검토하는 일·사람이 직접 맡는 일로 구분하기, 그리고 데이터를 분석에 사용하기 전에 비식별화하기 등입니다. 공식 가이드는 모든 도메인을 Anthropic의 AI Fluency 역량인 Delegation(위임), Description(기술), Discernment(분별), Diligence(성실)를 바탕으로 구성합니다.

CCAO-F는 Claude를 정기적으로 사용하며 이를 증명할 자격증을 원하는 분석가, 프로젝트 매니저, 운영 리드, 컨설턴트, 그리고 마케팅·커뮤니케이션·HR·교육 분야 실무자에게 적합합니다. 비즈니스와 엔지니어링 사이에 있어 이 시험과 개발자 시험 중 무엇이 맞는지 확신이 서지 않는다면, 판단 기준은 하나입니다. 여러분의 업무가 claude.ai 앱 안에서 이루어지는지, 아니면 API를 호출하는 코드에서 이루어지는지입니다.

<a id="study-path-3-weeks-part-time"></a>

## 학습 경로 (파트타임 약 3주)

1. **1주차: 공식 기본 자료.** 소속 회사가 [Claude Partner Network](https://claude.com/partners)에 속해 있는지 확인하고(등록에 회사 이메일 필요), 최신 시험 가이드를 읽고, Partner Academy 준비 과정과 AI Fluency 과정을 이수합니다.
2. **2주차: 의도적인 제품 실습.** 반복 작업을 위해 지침·지식·Skill을 갖춘 Project를 구성하고, 업무용 소스를 연결하고, 리서치 보고서의 인용을 검증하고, 비식별화된 스프레드시트를 코드 실행으로 분석하고, 메모리를 검토·수정·삭제해 봅니다.
3. **3주차: 실력 보정.** 실제 시간 제한의 전체 모의고사, 도메인별 복습, 그리고 결과물 평가와 거버넌스 시나리오를 마지막으로 점검합니다. 기능만 공부한 응시자가 자주 걸려 넘어지는 부분입니다.

<a id="common-mistakes"></a>

## 흔한 실수

- 기능 퀴즈로 생각하는 것. 결과물 평가와 거버넌스를 합치면 시험의 37%입니다.
- 시크릿 채팅을 쓰면 민감한 데이터를 공유해도 안전하다고 여기는 것. 시크릿 채팅은 무엇이 보관되는지를 제어할 뿐, 이미 공개한 내용을 제어하지 않습니다.
- 실제 원인은 오래된 지식이나 예전 메모리의 변화인데, 품질 저하를 지침 재작성이나 모델 업그레이드로 해결하려는 것.
- 60문항과 7개 도메인을 설명하는 2026년 12월 이전 자료로 공부하는 것 ([변경 사항](../ko-README.md#what-changed-in-december-2026)).
- 개발자 플랫폼으로 준비하는 것. 시험은 claude.ai 제품을 다루며, API 지식은 여기서 점수가 되지 않습니다.
- 자격증을 만료시키는 것: 12개월 이전에는 갱신이 무료지만, 이후에는 정가의 감독 시험을 다시 봐야 합니다.

<a id="resources"></a>

## 참고 자료

**공식 (무료):**
- Anthropic Partner Academy의 [Claude Certified Associate - Foundations](https://anthropic-partners.skilljar.com/claude-certified-associate-foundations-certification): 시험 가이드, 준비 과정, 등록
- [Claude Help Center](https://support.claude.com) 및 [Anthropic Usage Policy](https://www.anthropic.com/legal/aup): 이 시험의 1차 출처

**무료 아티클 (영문):**
- [2026년 12월 변경 사항](https://preporato.com/blog/ccao-f-exam-changes-december-2026)
- [CCAO-F 완벽 가이드](https://preporato.com/blog/claude-certified-associate-foundations-complete-guide-2026)
- [3주 학습 계획](https://preporato.com/blog/ccao-f-study-plan-3-week-preparation-2026)
- [CCAO-F vs CCDV-F: 무엇을 응시할까](https://preporato.com/blog/ccao-f-vs-ccdv-f-which-claude-certification-2026)

**연습:**
- 이 저장소의 [해설 포함 연습 문제 30개](./ko-practice-questions.md) (무료)
- [Preporato의 CCAO-F 페이지](https://preporato.com/certificates/claude-certified-associate-foundations): 무료 샘플 문제, 그리고 (유료) 실제 시간 제한의 전체 모의고사와 500장 플래시카드 덱
