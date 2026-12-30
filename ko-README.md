<p align="center">
  <img src="./assets/banner.png" alt="Claude Certification Guide: CCAO-F, CCDV-F, CCDV-P, CCAR-F, CCAR-P 학습 가이드, 연습 문제, 모의고사" width="100%">
</p>

<a id="claude-certification-guide"></a>

# Claude Certification Guide (Claude 자격증 가이드)

Anthropic Claude 자격증 5종 전체를 위한 무료 학습 가이드와 연습 문제: **CCAO-F**, **CCDV-F**, **CCDV-P**, **CCAR-F**, **CCAR-P**.

- **완전한 학습 가이드 5종** (영문 기준 약 52,600단어): 모든 시험 도메인별 장, 도메인별 노트, 풀이 문제, 함정 답안, 학습 계획, 시험 전 체크리스트
- **연습 문제 150개**: 모든 선택지에 해설 포함, 시험당 30문항, 공식 비중에 맞춰 각 시험 도메인에 배분
- **모의고사**: HTML 파일 하나([`docs/index.html`](./docs/index.html))로, 내려받아 아무 브라우저에서나 열어 자유롭게 또는 시간 제한으로 풀 수 있으며 도메인별 점수 제공 (영문)
- 모든 가이드의 **PDF 및 EPUB 한국어판**: 연습 문제와 해설 포함 (영문판은 [English README](./en-README.md) 참고)

*2026년 12월 업데이트: 다섯 가이드 모두 Anthropic의 최신 시험 가이드를 따릅니다. 여기에는 enforced configuration, 실행 제한, 컨텍스트에 관한 새 내용이 들어간 CCAR-F 버전 1.2가 포함됩니다. Claude API, Claude Code, MCP, Claude 앱에 관한 사실은 최신 문서와 대조해 확인했으며, 연습 문제·PDF·EPUB도 이에 맞게 다시 만들었습니다. [변경 사항](#what-changed-in-december-2026)을 참고하세요.*

이 저장소가 준비에 도움이 된다면, star를 눌러 다음 응시자가 찾을 수 있게 도와주세요.

> 🌐 [English](./en-README.md) · **한국어**

<a id="contents"></a>

## 목차

- [시작하기](#start-here)
- [자격증 5종 비교](#the-five-certifications-compared)
- [2026년 12월 변경 사항](#what-changed-in-december-2026)
- [어떤 시험을 봐야 할까?](#which-one-should-you-take)
- [프로그램 운영 방식](#how-the-program-works)
- [일반적인 준비 기간](#typical-preparation-timelines)
- [저장소 구성](#in-this-repo)
- [무료 자료](#free-resources)
- [기여하기](#contributing)
- [소개](#about)

<a id="start-here"></a>

## 시작하기

| 시험 | 학습 가이드 | 연습 문제 | 다운로드 | 전체 모의고사가 있는 시험 페이지 |
|------|-------------|--------------------|----------|------------------------------------|
| [**CCAO-F**](./ccao-f/ko-README.md) Associate - Foundations | [가이드](./ccao-f/ko-guide.md) | [30문항](./ccao-f/ko-practice-questions.md) | [PDF](./downloads/ccao-f-study-guide-ko.pdf) · [EPUB](./downloads/ccao-f-study-guide-ko.epub) | [preporato.com](https://preporato.com/certificates/claude-certified-associate-foundations) |
| [**CCDV-F**](./ccdv-f/ko-README.md) Developer - Foundations | [가이드](./ccdv-f/ko-guide.md) | [30문항](./ccdv-f/ko-practice-questions.md) | [PDF](./downloads/ccdv-f-study-guide-ko.pdf) · [EPUB](./downloads/ccdv-f-study-guide-ko.epub) | [preporato.com](https://preporato.com/certificates/claude-certified-developer-foundations) |
| [**CCDV-P**](./ccdv-p/ko-README.md) Developer - Professional | [가이드](./ccdv-p/ko-guide.md) | [30문항](./ccdv-p/ko-practice-questions.md) | [PDF](./downloads/ccdv-p-study-guide-ko.pdf) · [EPUB](./downloads/ccdv-p-study-guide-ko.epub) | [preporato.com](https://preporato.com/certificates/claude-certified-developer-professional) |
| [**CCAR-F**](ccar-f/ko-README.md) Architect - Foundations | [가이드](ccar-f/ko-guide.md) | [30문항](ccar-f/ko-practice-questions.md) | [PDF](./downloads/ccar-f-study-guide-ko.pdf) · [EPUB](./downloads/ccar-f-study-guide-ko.epub) | [preporato.com](https://preporato.com/certificates/claude-certified-architect) |
| [**CCAR-P**](./ccar-p/ko-README.md) Architect - Professional | [가이드](./ccar-p/ko-guide.md) | [30문항](./ccar-p/ko-practice-questions.md) | [PDF](./downloads/ccar-p-study-guide-ko.pdf) · [EPUB](./downloads/ccar-p-study-guide-ko.epub) | [preporato.com](https://preporato.com/certificates/claude-certified-architect-professional) |

마지막 열은 이 저장소를 관리하는 Preporato의 각 시험 페이지로 연결됩니다. 무료 샘플 문제와, 시험 형식 그대로의 실제 시간 제한 전체 모의고사(유료)가 있습니다.

<a id="the-five-certifications-compared"></a>

## 자격증 5종 비교

| 코드 | 자격증 | 응시료 | 문항 수 | 대상 | 레벨 |
|------|---------------|-------|-----------|----------|-------|
| [CCAO-F](./ccao-f/ko-README.md) | Claude Certified Associate - Foundations | $99 | 70, 채점 60 | Claude를 생산성 도구로 사용하는 비즈니스 실무자 | Foundations |
| [CCDV-F](./ccdv-f/ko-README.md) | Claude Certified Developer - Foundations | $125 | 70, 채점 60 | Claude API와 SDK로 애플리케이션을 만드는 엔지니어 | Foundations |
| [CCAR-F](ccar-f/ko-README.md) | Claude Certified Architect - Foundations | $125 | 60 | 프로덕션급 Claude 및 에이전트 시스템을 만드는 빌더 | Foundations |
| [CCDV-P](./ccdv-p/ko-README.md) | Claude Certified Developer - Professional | $175 | 70, 채점 60 | 대규모 프로덕션에서 Claude 시스템을 운영하는 엔지니어 | Professional |
| [CCAR-P](./ccar-p/ko-README.md) | Claude Certified Architect - Professional | $175 | 70, 채점 60 | Claude 솔루션 전체 수명 주기를 책임지는 솔루션 아키텍트 | Professional |

모든 시험은 같은 골격을 공유합니다. 응답 시간 **120분**(착석 시간은 약 135분으로 계획), **Pearson VUE**를 통한 응시(시험 센터 또는 온라인 감독), 100~1000 환산 점수에 **합격선 720점**, **영어와 일본어** 제공, 시나리오 기반 문항입니다. CCAR-F는 객관식 단일 선택만 있고, 나머지 네 시험은 각 문항에 선택해야 할 응답 개수가 명시됩니다. 70문항 시험에서 10문항은 다른 문항과 구별할 수 없는 비채점 시험 문항입니다.

**CCAR-F**는 최신 시험 가이드(버전 1.2, 2026년 12월)의 시험 코드입니다. 예전 자료와 이 저장소의 이전 버전에서는 **CCA-F**로 불렀습니다.

이 표는 공통 입문점을 가진 두 개의 트랙으로 보면 가장 깔끔합니다:

- **개발자 트랙:** CCDV-F는 Claude 플랫폼 위에서 만들 수 있음을, CCDV-P는 만든 것을 관측성, 장애 대응, 릴리스 평가, 비용 관리, 보안을 갖추고 프로덕션에서 운영할 수 있음을 인증합니다.
- **아키텍트 트랙:** CCAR-F는 시스템을 올바르게 구축할 수 있음을, CCAR-P는 디스커버리부터 거버넌스와 이해관계자 승인까지 솔루션 전체를 책임질 수 있음을 인증합니다.
- **CCAO-F**는 두 트랙 옆에 있습니다. Claude로 무언가를 만드는 사람이 아니라 업무에서 Claude를 사용하는 사람을 위한 유일한 시험입니다.

<a id="what-changed-in-december-2026"></a>

## 2026년 12월 변경 사항

2026년 12월 이전에 만든 노트가 있다면 이 표와 비교하세요. 세 시험은 2026년 12월 7일 이후 모든 응시에 새 출제 기준(blueprint)이 적용되고, CCAR-F는 가이드의 새 버전이 나왔습니다.

| 시험 | 예전 노트 내용 | 현재 시험 가이드 |
|------|-----------------|--------------------|
| CCAO-F | 60문항, 7개 도메인 | 70문항(채점 60), 6개 도메인; 트러블슈팅은 다른 도메인에 흡수됨 |
| CCDV-F | 53문항, Applications and Integration 33%, Claude Code와 평가 각 3% | 70문항(채점 60), 동일한 8개 도메인: Applications and Integration 20%, Claude Code 8%, 평가 10% |
| CCAR-P | 63문항, 이해관계자 커뮤니케이션 14%, 통합 19% | 70문항(채점 60), 동일한 7개 도메인: 이해관계자 커뮤니케이션 7%, 통합 21% |
| CCAR-F | 버전 1.1, 일부 문항은 정답이 둘 이상 | 버전 1.2: 길이·도메인·비중 동일; 객관식 단일 선택만; [enforced configuration](ccar-f/ko-guide.md#54-permission-rules-and-hooks-enforced-configuration), [파이프라인 실행의 제한과 프롬프트 플래그](ccar-f/ko-guide.md#58-cicd-and-headless-mode), [슬라이딩 윈도우와 도구 정의](ccar-f/ko-guide.md#72-keeping-context-lean)에 관한 새 내용 |

CCDV-P는 여전히 2026년 11월에 나온 가이드 버전 1.0을 사용합니다. Anthropic의 공개 강좌는 anthropic.skilljar.com에서 [Claude Academy](https://academy.claude.com/courses)로 이전했으며, 이 저장소의 강좌 링크는 그곳을 가리킵니다.

<a id="which-one-should-you-take"></a>

## 어떤 시험을 봐야 할까?

역할에 맞는 시험을 고르세요. 선수 조건이나 정해진 응시 순서는 없습니다.

```mermaid
flowchart TD
    A{"Claude를 호출하는<br/>코드를 작성하나요?"} -->|"아니요, 업무에서 Claude를 사용합니다"| B["CCAO-F<br/>Associate - Foundations"]
    A -->|예| C{"어떤 일을 하나요?"}
    C -->|"API, SDK, Claude Code로<br/>애플리케이션 개발"| D{"대규모 프로덕션에서<br/>운영도 하나요?"}
    D -->|"아직 아니요"| E["CCDV-F<br/>Developer - Foundations"]
    D -->|"예: 온콜, 평가,<br/>비용, 보안"| F["CCDV-P<br/>Developer - Professional"]
    C -->|"프로덕션 시스템 설계:<br/>에이전트, MCP, 오케스트레이션"| G{"디스커버리, 거버넌스,<br/>이해관계자까지 책임지나요?"}
    G -->|"아직 아니요"| H["CCAR-F<br/>Architect - Foundations"]
    G -->|"예, 전체 수명 주기"| I["CCAR-P<br/>Architect - Professional"]
```

| 이런 분이라면... | 응시 | 이유 | 시작하기 |
|---|---|---|---|
| Claude를 사용하는 비즈니스 실무자: 마케팅, 운영, PM, 커뮤니케이션, 분석 | [CCAO-F](./ccao-f/ko-README.md) | 코드가 없는 유일한 시험; 실제로 사용하는 제품을 다룸 | [학습 가이드](./ccao-f/ko-guide.md) |
| Claude API, SDK, Claude Code로 애플리케이션을 만드는 엔지니어 | [CCDV-F](./ccdv-f/ko-README.md) | 플랫폼 깊이를 인증: API 동작, 에이전트, 도구, 평가 | [학습 가이드](./ccdv-f/ko-guide.md) |
| 프로덕션에서 Claude 시스템을 건강하게 유지하는 시니어 또는 플랫폼 엔지니어 | [CCDV-P](./ccdv-p/ko-README.md) | 대규모 운영: 신뢰성, 관측성, 장애, 평가 게이트, 가드레일, 코딩 에이전트 플릿 | [학습 가이드](./ccdv-p/ko-guide.md) |
| 프로덕션 Claude 시스템 빌더: 에이전트 아키텍처, MCP 서버 | [CCAR-F](ccar-f/ko-README.md) | 구현 수준의 아키텍처, 시나리오 기반 형식 | [학습 가이드](ccar-f/ko-guide.md) |
| 솔루션 전체 수명 주기를 책임지는 아키텍트, 3년 이상 경력 | [CCAR-P](./ccar-p/ko-README.md) | 디스커버리, 거버넌스, 평가, 이해관계자 책임이 추가됨 | [학습 가이드](./ccar-p/ko-guide.md) |

**복수 취득:** 한 직무의 서로 다른 부분을 인증할 때 조합이 의미가 있습니다. CCDV-F + CCDV-P와 CCAR-F + CCAR-P는 Foundations에서 Professional로 가는 두 경로이고, CCDV-F + CCAR-F는 애플리케이션 개발과 시스템 설계를 모두 하는 엔지니어에게 맞습니다. 출제 기준이 충분히 겹쳐서(MCP, 프롬프팅, Claude Code) 두 번째 시험의 학습 시간이 상당히 줄어듭니다. CCDV-P 가이드는 CCDV-F의 범위를 이미 아는 지식으로 전제합니다.

**파트너 조직이라면:** CCDV-F, CCDV-P, CCAR-F, CCAR-P는 Claude Partner Network에서 조직의 등급 산정에 포함됩니다. CCAO-F는 등급 자격 요건에 포함되지 않습니다.

<a id="how-the-program-works"></a>

## 프로그램 운영 방식

- **등록 자격.** 등록은 Anthropic Partner Academy를 통해 이루어지며 Claude Partner Network 소속 조직의 직원에게 열려 있습니다. 조직의 파트너 기록에 등록된 도메인의 회사 이메일로 로그인해야 하며, 개인 주소는 사용할 수 없고 네트워크 외부인은 등록할 수 없습니다. 2026년 11월 12일부터는 Partner Academy에서 등록하고 Pearson 결제 페이지에서 결제합니다. Anthropic의 공개 강좌 사이트인 [Claude Academy](https://academy.claude.com/courses)는 같은 내용의 상당 부분을 누구에게나 가르칩니다. 이 강좌들은 수료 배지로 끝나며, 이는 자격증과는 별개입니다.
- **응시료.** 회당 CCAO-F $99, CCDV-F와 CCAR-F $125, CCDV-P와 CCAR-P $175. Select, Preferred, Global Premier 파트너는 50% 할인을 받습니다. 2026년 12월 31일까지 Global Premier 파트너는 모든 시험을 무료로 응시합니다.
- **응시 방식과 언어.** 모든 시험은 Pearson VUE가 감독하며, 시험 센터 또는 집에서 온라인(OnVUE)으로 응시하고 어느 쪽이든 신원 확인을 거칩니다. 다섯 시험 모두 영어와 일본어로 제공되며, 한 번의 등록으로 두 언어 모두 가능하고 일정 예약 시 언어를 고릅니다. 응시자는 만 18세 이상이어야 합니다.
- **채점.** 100~1000 환산 점수이며, 다섯 시험 모두 720점이 합격선입니다. 환산 점수는 시험지 간 난이도 차이를 보정하므로 720점은 어느 시험지에서나 같은 기준을 뜻합니다. 성적표에는 도메인별 정답률이 포함됩니다.
- **일정 변경과 재응시.** OnVUE 시험은 예약 1시간 전까지, 시험 센터 시험은 48시간 전까지 일정 변경이나 취소가 가능하며, 그 이후에는 응시료가 몰수됩니다. 시험 센터와 온라인 간에 바꾸려면 취소 후 다시 예약해야 합니다. 매 응시마다 전액을 내야 하며, 파트너 할인은 재응시에도 똑같이 적용됩니다. 첫 불합격 후 14일, 두 번째 후 30일, 세 번째 후 90일을 기다려야 합니다. 같은 시험은 12개월 동안 최대 4번까지 응시할 수 있습니다.
- **연습 시험.** 시험이 Pearson VUE로 이전하면서 Anthropic은 공식 연습 시험을 종료했고, 각 공식 시험 가이드의 샘플 문제만 남아 있습니다. 이 저장소에는 [시험당 30개의 연습 문제](#start-here)가 있습니다.
- **자격 증명과 갱신.** 합격하면 고용주가 확인할 수 있는 Credly 배지를 받으며 12개월간 유효합니다. 만료 전에 Partner Academy의 오픈북 온라인 평가를 통과하면 무료로 갱신되며, 현재 만료일로부터 12개월이 연장됩니다. 자격이 만료되면 다시 얻기 위해 정가의 감독 시험을 처음부터 봐야 하므로, 합격한 날 10개월 차에 갱신 알림을 설정해 두세요.

<a id="typical-preparation-timelines"></a>

## 일반적인 준비 기간

| 자격증 | 일반적인 준비 기간 | 이 기간이 전제하는 기본 역량 |
|---------------|-------------|-------------------------------|
| CCAO-F | 약 3주 | 업무에서 Claude를 정기적으로 직접 사용 |
| CCDV-F | 약 4주 | 엔지니어링 1~5년, Claude 또는 LLM 작업 6개월 이상 |
| CCAR-F | 약 30일 | Claude API, Agent SDK, Claude Code, MCP로 6개월 이상 개발 |
| CCDV-P | 약 6주 | CCDV-F 수준의 지식, 그리고 프로덕션에 배포한 도구 사용 에이전트 최소 1개 |
| CCAR-P | 약 6주 | 아키텍처 3년 이상, 프로덕션 Claude 또는 LLM 솔루션 6개월 이상 |

어떤 시험을 고르든 준비 패턴은 같은 네 단계입니다:

1. Anthropic Partner Academy의 **공식 강좌와 시험 가이드**가 시험에서 쓰는 용어를 정의합니다.
2. **1차 출처**: 기술 시험은 [Claude Developer Platform 문서](https://platform.claude.com/docs)와 [Claude Code 문서](https://code.claude.com/docs), CCAO-F는 Claude Help Center.
3. **실제로 만들거나 써 보세요.** 모든 시험은 단순 암기가 아니라 프로덕션 판단력을 바탕으로 문항을 만듭니다.
4. **시간 제한 조건에서 연습 문제로 실력을 보정**하고, 도메인별 결과에 따라 남은 학습 시간을 배분하세요. 이 저장소의 시험당 30문항으로 시작하고, 각 시험의 전체 시간 제한 모의고사는 preporato.com의 시험 페이지에 있습니다: [CCAO-F](https://preporato.com/certificates/claude-certified-associate-foundations) · [CCDV-F](https://preporato.com/certificates/claude-certified-developer-foundations) · [CCDV-P](https://preporato.com/certificates/claude-certified-developer-professional) · [CCAR-F](https://preporato.com/certificates/claude-certified-architect) · [CCAR-P](https://preporato.com/certificates/claude-certified-architect-professional).

<a id="in-this-repo"></a>

## 저장소 구성

각 시험 폴더에는 요약 README, **완전한 학습 가이드**(모든 시험 도메인별 장, 도메인별 시험 노트, 해설이 있는 풀이 문제, 함정 답안 패턴, 학습 계획, 시험 전 체크리스트), **연습 문제 30개**가 영문(`en-`)과 한국어(`ko-`)로 들어 있습니다:

| 시험 | 가이드 | 코드 예제 | 풀이 문제 | 연습 문제 | 분량 (영문 기준) |
|------|-------|---------------|------------------|--------------------|--------|
| [CCAO-F](./ccao-f/ko-guide.md) | 6개 장 | 없음 (비기술 시험; 대신 텍스트 풀이 시나리오) | 12 | [30](./ccao-f/ko-practice-questions.md) | 약 8,100단어 |
| [CCDV-F](./ccdv-f/ko-guide.md) | 8개 장 | 12 | 15 | [30](./ccdv-f/ko-practice-questions.md) | 약 11,100단어 |
| [CCDV-P](./ccdv-p/ko-guide.md) | 8개 장 | 없음 (운영 시험; 표와 근거 기반 시나리오) | 12 | [30](./ccdv-p/ko-practice-questions.md) | 약 9,600단어 |
| [CCAR-F](ccar-f/ko-guide.md) | 8개 장 | 18 | 12 | [30](ccar-f/ko-practice-questions.md) | 약 12,800단어 |
| [CCAR-P](./ccar-p/ko-guide.md) | 8개 장 | 7 | 15 | [30](./ccar-p/ko-practice-questions.md) | 약 11,000단어 |

저장소의 나머지 구성:

- [`downloads/`](./downloads/): 모든 가이드의 PDF 및 EPUB 판, 뒷부분에 연습 문제와 정답표 수록, 한국어판은 파일명 끝에 `-ko`
- [`practice/`](./practice/): JSON 형식의 문제 은행, 연습 문제 페이지와 모의고사의 단일 원본
- [`docs/`](./docs/): 모의고사, 독립 실행형 HTML 파일 하나; 내려받아 아무 브라우저에서나 열 수 있으며 오프라인도 가능
- [`scripts/`](./scripts/): 연습 문제 페이지, 모의고사, 다운로드 파일의 빌드 스크립트(한국어판은 `build_books_ko.py`)와 배너 원본
- [`PASSED.md`](./PASSED.md): 이 저장소의 도움으로 합격한 사람들

<a id="free-resources"></a>

## 무료 자료

- 파트너 직원을 위한 공식 시험 가이드, 준비 강좌, 등록: Anthropic Partner Academy의 [CCAO-F](https://anthropic-partners.skilljar.com/claude-certified-associate-foundations-certification) · [CCDV-F](https://anthropic-partners.skilljar.com/claude-certified-developer-foundations-certification) · [CCDV-P](https://anthropic-partners.skilljar.com/claude-certified-developer-professional-certification) · [CCAR-F](https://anthropic-partners.skilljar.com/claude-certified-architect-foundations-certification) · [CCAR-P](https://anthropic-partners.skilljar.com/claude-certified-architect-professional-certification) 페이지
- 누구나 들을 수 있는 공식 Claude Academy 강좌([전체 목록](https://academy.claude.com/courses)): [Claude 101](https://academy.claude.com/courses/claude-101), [Building with the Claude API](https://academy.claude.com/courses/building-with-the-claude-api), [Claude Code 101](https://academy.claude.com/courses/claude-code-101), [Introduction to MCP](https://academy.claude.com/courses/introduction-to-model-context-protocol), [AI Fluency](https://academy.claude.com/courses/ai-fluency-framework-foundations) 등; 각 시험 가이드가 관련 강좌를 도메인에 매핑해 둡니다
- 연습 문제: 이 저장소의 시험당 30문항, 그리고 preporato.com 각 시험 페이지의 무료 샘플 문제: [CCAO-F](https://preporato.com/certificates/claude-certified-associate-foundations) · [CCDV-F](https://preporato.com/certificates/claude-certified-developer-foundations) · [CCDV-P](https://preporato.com/certificates/claude-certified-developer-professional) · [CCAR-F](https://preporato.com/certificates/claude-certified-architect) · [CCAR-P](https://preporato.com/certificates/claude-certified-architect-professional)
- 심층 아티클 (영문): [Claude 자격증 비교](https://preporato.com/blog/claude-certifications-complete-guide-2026), 그리고 시험별 완벽 가이드, 학습 계획, 치트 시트, 도메인 분석 (각 폴더에 링크)

<a id="contributing"></a>

## 기여하기

시험 출제 기준은 바뀌고 이 프로그램은 아직 초기 단계입니다. 오래되었거나 틀린 내용을 발견하면 [신고하거나](https://github.com/preporato/claude-certification-guide/issues/new?template=outdated-fact.yml) pull request를 열어 주세요. 연습 문제는 [`practice/`](./practice/)에 있으며, 그 README에 형식이 설명되어 있습니다. 직접 겪은 시험 경험(NDA 대상 문항 내용은 제외)은 가이드에 환영받는 추가 자료입니다.

이 저장소의 도움으로 시험에 합격하셨나요? [PASSED.md에 이름을 추가하세요](./PASSED.md).

<a id="about"></a>

## 소개

[Preporato](https://preporato.com)가 관리합니다. Preporato는 이 자격증들을 위한 실제 길이의 모의고사, 500장 플래시카드 덱, 자동 채점 실습 프로젝트를 만듭니다.

라이선스: [MIT](./LICENSE). 이 프로젝트는 Anthropic과 제휴, 보증, 후원 관계가 없습니다. Claude는 Anthropic, PBC의 상표입니다. 시험 관련 사실(응시료, 문항 수, 도메인, 정책)은 2026년 12월 기준이며 바뀔 수 있습니다. Partner Academy가 공식 기준입니다. 연습 문제는 이 저장소를 위해 작성되었으며 어떤 시험에서도 가져오지 않았습니다.
