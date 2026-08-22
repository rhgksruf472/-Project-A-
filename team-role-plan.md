# Project A — 팀 역할 분배 & 공통 규약

> 상태: **[실전]** 팀 배정 완료 (2026-08-22). 담당자 실명 반영됨. 아래는 팀원(장상민)이 작성한 `team-role-planV2.txt`를 정식 반영한 V2 구조 — V1(단일 파일 `brand_generator.py`, 컬러 팔레트=스토리컬러 담당)에서 **모듈 분리(main.py/naming.py/content.py/visual.py) + 팔레트 시각화를 비주얼로 이동**하는 방향으로 변경됨.
>
> 과제 원문: [`codyssey.md`](codyssey.md) · 요구사항 대조: `requirements-checklist.md`(비공개)

## 1. 공통 브랜드 브리프 (확정)

과제 통일성을 위해 **팀 전원이 이 브리프 하나만 사용한다.** 각자 다른 브리프로 테스트하면 네이밍·컬러·로고가 서로 다른 브랜드가 되어 통합이 불가능하다.

```json
{
  "industry": "성장 협업 플랫폼",
  "target": "코딩 교육을 희망하는 모든 사람",
  "keywords": ["AI", "자기주도", "협업"],
  "tone": "진취적이고 능동적인",
  "competitors": ["코디세이", "멋사", "EBS"],
  "notes": "협업과 자기주도 학습을 강조. 우주선, 우주 탐험, 빛나는 행성을 탐험하는 이미지"
}
```

컨셉: **코딩 교육 도메인의 성장 협업 플랫폼**. `notes`의 우주 탐험 모티프(우주선·행성·항해)가 로고와 컬러 팔레트의 시각 방향을 결정한다.

이 브리프가 4개 역할을 모두 살리는 방식(평가 때 설명 가능해야 함):

| 기준 | 이 브리프가 만족하는 방식 |
| --- | --- |
| 로고 심볼이 명확한가 | 우주선·행성·별자리·궤도 — 이미지 생성 API가 가장 안정적으로 그려내는 형태군 |
| 메인·서브 컬러가 갈리는가 | 딥스페이스 네이비/퍼플 메인 + 별빛 옐로·시안 포인트 서브 → 팔레트 PNG 대비가 뚜렷함 |
| 한글·영문 네이밍이 둘 다 되는가 | 교육·우주 도메인 모두 영문 표기가 자연스러워 보너스② 다국어 네이밍에 유리 |
| 실존 경쟁사가 있는가 | 코디세이·멋사·EBS — 실제 서비스라 보너스① 차별화 분석이 성립 |
| 원문 예시와 겹치지 않는가 | 원문 예시(친환경 화장품·20-30대 여성·파스텔 그린)와 업종·타겟·톤·컬러가 전부 대비됨 |

### 팀 합의 시 확인할 점 2가지

1. **`competitors`에 "코디세이"가 들어가 있다.** 우리가 만드는 브랜드가 코디세이와 경쟁하는 *새로운* 플랫폼이라는 뜻이면 그대로 두면 된다. 반대로 코디세이 자체의 브랜드 아이덴티티를 만드는 것이라면 자기 자신을 경쟁사로 넣은 셈이 되어 보너스① 차별화 분석이 이상해진다. 팀에서 어느 쪽인지 한 번 못 박을 것.
2. **"멋사"는 축약어라 LLM이 못 알아들을 수 있다.** `"멋쟁이사자처럼(멋사)"`처럼 정식 명칭을 병기하면 경쟁사 분석 품질이 올라간다. 마찬가지로 `industry`를 `"코딩 교육 기반 성장 협업 플랫폼"`으로 쓰면 LLM이 업종을 헷갈리지 않는다. 둘 다 선택 사항이며, 바꾸려면 **팀 전원이 동시에 바꿔야** 한다.

## 2. 역할 분배 (V2 확정 — team-role-planV2.txt 반영)

| 역할 | 담당자 | 담당 기능 (원문 4절 대응) | LLM 활용 포인트 | 산출물 파일 |
| --- | --- | --- | --- | --- |
| **통합·입력** | **고한결 (본인)** | `brief.json` 로드, CLI 입력, 전체 실행 구조, 팀원 함수 통합, README.md 작성, `.env` 보안 관리 | 전체 코드 구조·함수 연결 방법 질문 | `main.py` |
| 네이밍·카피 | 김해순 | 브랜드명 3~5개+의미, 슬로건 3개 (+ 보너스② 한글/영문 네이밍은 여기 흡수 제안) | 프롬프트 작성 → API 호출 코드 생성·수정 | `naming.py` |
| 스토리·컬러 | 정혜미 | 브랜드 스토리(300자 내외), 컬러 추천(메인1+서브2~3, HEX) — **시각화는 제외, HEX 값 생성까지만** | JSON 출력 형식 설계 → 코드 생성·오류 해결 | `content.py` |
| 비주얼 | 장상민 | 컬러 팔레트 시각화(matplotlib, PNG) + AI 로고 시안 2~3개(PNG) | matplotlib·이미지 생성 API 코드 생성·수정 | `visual.py` |

> **보너스① 경쟁사 분석**: 2026-08-22 사용자 지시로 **범위 제외 확정**(선택 보너스, 미구현). 아래 3·4절의 `analyze_competitors()`/`competitor_analysis` 관련 항목은 참고용으로만 남겨두고 실제 구현 대상에서 제외한다.

### 모듈 통합 방식 (통합·입력 담당의 핵심 작업)

`main.py`가 나머지 3개 모듈의 함수를 가져와 하나의 파이프라인으로 실행한다.

```python
from naming import generate_names, generate_slogans
from content import generate_story, generate_colors
from visual import draw_palette, generate_logos
```

이 임포트 구조가 성립하려면 **3명이 각자 파일을 `main.py`와 같은 폴더에 두고, 함수 이름·반환 형태를 아래 3절 규약대로 맞춰야** 한다. 통합 담당은 실제 코드 작성 전에 이 규약을 팀원에게 먼저 공유하는 것이 우선이다.

## 3. 함수 공통 규약 (통합 전 반드시 합의)

팀 작업의 가장 큰 실패 지점은 4명이 각자 만든 함수의 **반환 형태가 안 맞아서 통합 시 깨지는 것**이다. 모듈이 파일로 분리된 V2 구조에서는 이 규약이 곧 "임포트 계약"이므로 더 중요하다. 코드를 짜기 전에 아래를 팀 전원에게 공유한다.

| 파일 | 함수 | 입력 | 반환 | 담당 |
| --- | --- | --- | --- | --- |
| `main.py` | `load_brief(path)` | 브리프 파일 경로 | `dict` (brief.json 그대로) | 고한결 |
| `main.py` | `call_openai(prompt)` | 프롬프트 문자열 | 응답 텍스트 `str` | 고한결 (나머지 3명이 공용으로 임포트해 호출) |
| `main.py` | `check_api_key()` | — | 없으면 안내 출력 후 `exit(1)` | 고한결 |
| `main.py` | `save_result(result, out_dir)` | 통합 결과 `dict` + 출력 폴더 | `brand_result.json` 저장 | 고한결 |
| `naming.py` | `generate_names(brief)` | brief `dict` | `list[dict]` — `{"name_ko", "name_en", "meaning"}` × 3~5 | 김해순 |
| `naming.py` | `generate_slogans(brief)` | brief `dict` | `list[str]` × 3 | 김해순 |
| `content.py` | `generate_story(brief)` | brief `dict` | `str` (300자 내외) | 정혜미 |
| `content.py` | `generate_colors(brief)` | brief `dict` | `dict` — `{"main": {"hex","name"}, "sub": [{"hex","name"}, ...]}` | 정혜미 |
| `visual.py` | `draw_palette(colors, out_dir)` | `generate_colors()` 반환값 + 출력 폴더 | 저장된 PNG 경로 `str` | 장상민 |
| `visual.py` | `generate_logos(brief, names, colors, out_dir)` | 브리프 + 네이밍 + 컬러 + 출력 폴더 | PNG 경로 `list[str]` × 2~3 | 장상민 |

`call_openai()`를 `main.py`에 두고 `naming.py`/`content.py`가 `from main import call_openai`로 가져다 쓰는 구조를 제안한다. (대안: 별도 `utils.py`를 만들어 순환 임포트를 피하는 방법도 있음 — `main.py`가 `naming.py`를 임포트하는데 `naming.py`가 다시 `main.py`를 임포트하면 순환 참조 에러가 날 수 있어, 실제로 에러가 나면 이 방식으로 바꾼다.)

### 에러 처리 규약 (원문 4절 필수 요구사항)

원문: "API 호출 실패 시 에러 메시지를 출력하고 **다음 단계를 계속 진행**한다."

→ 모든 `generate_*` 함수는 **예외를 바깥으로 던지지 않는다.** 내부에서 잡아 메시지를 출력하고, 실패를 나타내는 빈 값(`None` / `[]` / `{}`)을 반환한다. `main()`은 반환값이 비어 있으면 해당 항목을 건너뛰고 다음 단계로 넘어간다. 이 규약이 지켜져야 로고 생성이 실패해도 텍스트 결과는 정상 저장된다.

## 4. 최종 결과 파일 형태 (`output/brand_result.json`)

```json
{
  "brief": { "...입력 브리프 원본..." },
  "names": [ { "name_ko": "", "name_en": "", "meaning": "" } ],
  "slogans": ["", "", ""],
  "story": "",
  "colors": { "main": { "hex": "", "name": "" }, "sub": [ { "hex": "", "name": "" } ] },
  "assets": { "palette": "output/color_palette.png", "logos": ["output/logo_01.png"] }
}
```

## 5. 확정 / 미확정

| 항목 | 상태 |
| --- | --- |
| LLM/이미지 생성 API | ✅ **OpenAI (GPT)** — 코디세이 기관 제공 키, 텍스트(GPT)와 이미지(DALL-E/gpt-image-1) 모두 같은 키로 호출 (2026-08-22 확인). 환경변수명은 기관이 별도 지정하지 않아 `OPENAI_API_KEY`로 통일 제안. 정확한 엔드포인트·모델명은 키 발급 후 실측 확인 필요 |
| 공통 브리프 | ✅ 확정 (위 1절) — 성장 협업 플랫폼(코딩 교육), 우주 탐험 모티프 |
| 역할 분배 | ✅ V2로 확정 (2절) — 고한결(통합)/김해순(네이밍)/정혜미(스토리컬러)/장상민(비주얼), 실명 반영 완료 |
| 산출물 구조 | ✅ 모듈 분리 확정 — `main.py`/`naming.py`/`content.py`/`visual.py` |
| 함수 공통 규약 | ✅ V2 기준 갱신 (3절) / ⬜ 팀 전원 최종 합의 필요 |
| `.env` 보안 | ✅ 고한결이 `OPENAI_API_KEY=...`로 생성 완료 (2026-08-22, 값은 미확인·정상 등록만 확인) |
| 보너스 담당 | ❌ ①경쟁사 분석 — 2026-08-22 범위 제외 확정 / ✅ ②다국어 네이밍은 naming.py에 흡수 |
| 착수 | 🟡 진행 중 — `naming.py`/`content.py` 1차 초안 도착, 통합 계약 불일치 발견(아래 6절) |

## 6. 공식 가이드 핵심 사항 (`team-guide/` PDF, 2026-08-22 확인)

`team-guide/코디세이_브랜드아이덴티티_TermProject A_가이드_배포용.pdf`에서 확인한, 이전에 몰랐던 공식 규칙.

- **시간 제약**: "5시간 안에 AI API와 Python 파이프라인을 구현"이 핵심 — GUI 없이 **CLI로 먼저 완성**하는 것이 목표.
- **작업 5단계**: ①함께 설계(brief.json + 함수 입출력 규격 합의) → ②각자 개발 → ③각자 테스트(단독 실행) → ④중간 통합(main.py에서 하나씩 연결) → ⑤전체 테스트(새 brief.json으로 처음부터 끝까지).
- **가이드 원문 강조**: "중요한 것은 4명이 코드를 나누어 작성하는 것이 아니라, 서로의 결과가 연결될 수 있도록 '입력→처리→출력' 규격을 맞추는 것!"
- **추가 산출물**: `brand_result.json`/`color_palette.png`/`logo_01·02.png` 외에 **"작업 로그·보고서"**(역할별 진행 내용+팀 의사결정 정리)도 명시됨 — README.md에 흡수해 별도 파일을 만들지 않는 것을 제안.
- **결과 저장 체크포인트**: "API 키 등 민감정보가 결과물에 섞이지 않았는가" — `brand_result.json`에 실제 키 값이 안 들어가는지 최종 확인 필요.

## 7. `naming.py` / `content.py` 1차 초안 검토 (2026-08-22, 고한결)

두 파일 모두 **①함께 설계(STEP1) 없이 바로 ②각자 개발로 진행**된 것으로 보이며, 통합 시점에 아래 문제가 발생함.

| 문제 | `naming.py` | `content.py` |
| --- | --- | --- |
| 반환 형태 | `generate_brand_names()`가 3절 규약(`list[dict]`)이 아니라 GPT가 쓴 마크다운 텍스트 `str`을 그대로 반환 | `generate_branding()`이 아무것도 반환하지 않음(print만 함, `None`) |
| 함수명/개수 | 규약은 `generate_names()`+`generate_slogans()` 2개, 실제는 `generate_brand_names(brief_path, count)` 1개 | 규약은 `generate_story()`+`generate_colors()` 2개, 실제는 `generate_branding()` 1개 |
| 입력 형태 | 브리프 `dict`가 아니라 파일 경로(`brief_path`)를 받아 자체적으로 다시 읽음(`load_brief()` 중복 구현) | 동일 |
| 에러 처리 | API 호출 실패 시 예외가 그대로 전파됨 — 원문 필수 요구사항("API 실패해도 다음 단계 진행") 위반 | 동일 |
| 담당 범위 침범 | — | `save_palette_image()`로 컬러 팔레트 PNG 시각화를 이미 구현함. **역할 정의 자체는 문제없음** — 가이드 PDF "팀 역할 분담(LLM 활용 기준)" 페이지에도 팔레트 시각화는 비주얼(장상민) 담당으로 명시돼 있어, `team-role-planV2.txt`가 이를 정확히 따른 것. 다만 정혜미의 `content.py`가 장상민 담당 함수를 먼저 구현해놓은 상태라, `content.py`에서 이 함수를 빼서 `visual.py`로 옮겨야 함 |

**결론**: 보안(키 하드코딩 없음)과 역할 분배(가이드 원문과 일치)는 문제없음. 현재 형태로는 `main.py`가 `brand_result.json`용 구조화 값을 추출할 수 없다는 것과, `save_palette_image()`가 `content.py`에서 `visual.py`로 옮겨져야 한다는 것이 실제 이슈. 팀에 3절 규약(JSON 반환 + 함수 분리 + 예외 처리)을 재전달할 것을 제안함.

## 8. `content.py` 2차 수정본 검토 (2026-08-22) — 요청 미반영 + 범위 확대

1차 검토 후 수정 요청(팔레트를 `visual.py`로 이동)을 전달했으나, 2차 수정본에서 **요청이 반영되지 않았고 오히려 범위가 넓어짐**.

| 항목 | 1차 | 2차 |
| --- | --- | --- |
| 팔레트 PNG | content.py에 있음 | 그대로 있음 — 이동 요청 미반영 |
| 담당 범위 | 스토리+컬러 | **네이밍 3가지까지 새로 생성** — naming.py(김해순) 담당 침범 |
| JSON 저장 | 없음 | **`brand_result.json`을 직접 저장** — main.py(고한결·통합) 담당 침범 |
| 임포트 가능 함수 | `generate_branding()` 1개(비규약이지만 존재) | **없음** — 전부 `main()`에 뭉쳐서 print/파일저장만 함 |
| API 키 검증 | `raise ValueError` 있었음 | 제거됨 |

**문제**: 이 파일이 브리프→네이밍→스토리→컬러→PNG→`brand_result.json`까지 혼자 끝내는 독립 프로그램이 되어, 김해순(naming.py)·장상민(visual.py) 결과가 최종본에 반영될 자리가 없고, `main.py` 통합 시 `brand_result.json` 덮어쓰기 충돌이 발생함. 가이드 원문 "서로의 결과가 연결될 수 있도록 규격을 맞추는 것"과 반대 방향.

**대응**: 텍스트 설명 대신 정확한 함수 스켈레톤(시그니처+에러처리 구조만, 프롬프트 로직은 본인 것 유지)을 전달해 재작업 요청. 핵심 3가지: ①팔레트 PNG 코드는 visual.py로 이동 ②네이밍 생성 제거(naming.py 담당) ③`brand_result.json` 저장 제거(main.py 담당), `generate_story()`/`generate_colors()`는 값만 반환.

## 9. 통합 완료 (2026-08-22) — Claude가 4개 파일 직접 작성

팀원들에게 "산출물 전달 시점에서 역할 종료, 이후 수정·통합은 위임받았다"는 확인을 받아, Claude가 `naming.py`/`content.py`/`visual.py`를 3절 규약대로 재작성하고 `main.py`를 새로 작성함. `visual.py`도 받아서 검토(로고 생성 로직은 완성도 높았으나 `naming.py`/`content.py`를 다시 호출해 자기도 네이밍·스토리·컬러를 재생성하고 `brand_result.json`도 직접 저장하는 동일한 패턴 확인, `draw_palette()`는 아예 없었음).

- 폴더 구조를 `naming/`·`story-color/`·`visual/` 하위 폴더에서 **프로젝트 루트에 4개 파일 나란히** 두는 구조로 통일(가이드 PDF 다이어그램과 일치).
- `naming.py`: `generate_names(brief)`→`list[dict]`, `generate_slogans(brief)`→`list[str]`. 기존 프롬프트 내용은 유지하되 JSON 반환·예외처리로 재작성.
- `content.py`: `generate_story(brief)`→`str`, `generate_colors(brief)`→`dict`. 네이밍 생성·팔레트 PNG·JSON 저장 코드 제거.
- `visual.py`: `draw_palette(colors, out_dir)`(신규 작성, content.py의 matplotlib 로직 이식) + `generate_logos(brief, names, colors, out_dir)`(기존 `gpt-image-1` + PIL 워드마크 합성 로직 재사용, 시그니처만 계약에 맞게 조정). 다른 모듈 재호출 코드 전부 제거.
- `main.py`: 4개 모듈을 import해 브리프 입력→네이밍→슬로건→스토리→컬러+팔레트→로고→`brand_result.json` 저장까지 파이프라인으로 연결. `check_api_key()`로 키 부재 시 안내 후 종료.
- 문법 검증(`ast.parse`) 통과. **실행 검증 완료(2026-08-22)**: venv+패키지 설치 후 `python main.py` 정상 실행. `output/`에 `brand_result.json`(네이밍 4개+슬로건 3개+스토리 약280자+컬러), `color_palette.png`, `logo_01.png`, `logo_02.png` 모두 생성 확인. 로고에 브리프의 우주 탐험 모티프(로켓·궤도·행성)가 실제로 반영됨. `brand_result.json`에 API 키 등 민감정보 없음 확인.
- 사소한 이슈: `assets` 경로가 `os.path.join` 결과라 `"./output\\color_palette.png"`처럼 슬래시가 혼재됨(Windows에서는 정상 동작, 급하지 않음).

## 10. README.md 작성 완료 (2026-08-22)

Claude가 직접 작성(README.md는 CLAUDE.md 예외 대상 — Claude 자신의 진행 보조 기록물). Mission-02 README 템플릿(요약표·목차·결과 이미지 인라인+토글·기능표·과제목표 대응표·저장소 구조·보안 주의사항)을 그대로 따름. 결과 이미지(`output/color_palette.png`, `logo_01.png`, `logo_02.png`)를 `<details>` 토글 안에 인라인 임베드.

추가로 `team-guide/` 폴더(코디세이 기관 제공 PDF)를 루트 `.gitignore`에 추가함 — 기관 저작물이라 공개 저장소에 올라가면 안 된다고 판단, README에는 참조하지 않음.

`requirements.txt`가 PowerShell의 `pip freeze > requirements.txt` 리다이렉트로 UTF-16 인코딩되어 깨져 있던 것을 발견, venv의 pip을 Bash로 직접 호출해 UTF-8로 재생성함.

## 11. GitHub 저장소 생성 및 푸시 (2026-08-22)

사용자가 GitHub에 새 저장소(https://github.com/rhgksruf472/-Project-A-)를 직접 생성. 로컬에 `C2_project-A/` 폴더 자체를 별도 git 저장소로 초기화(cdy 모노레포와 별개, mission-01의 "별도 저장소" 패턴과 동일)하고 `main` 브랜치로 첫 커밋·푸시 완료.

- 포함: `main.py`/`naming.py`/`content.py`/`visual.py`/`brief.json`/`codyssey.md`/`README.md`/`requirements.txt`/`output/`/`team-role-plan.md`(팀원 실명+코드 검토 내용 — 공개 여부 확인 후 포함 결정, 2026-08-22)
- 제외(`.gitignore`): `venv/`, `.env`, `requirements-checklist.md`, `QnA.md`, `team-guide/`(코디세이 기관 저작물), `team-role-planV2.txt`
- cdy 루트 저장소에는 아직 커밋하지 않음(사용자 명시 요청 시에만 커밋 — CLAUDE.md 4절). 루트 `README.md` 인덱스에는 새 저장소 링크를 로컬 파일로만 추가해둔 상태.
