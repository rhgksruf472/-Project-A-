# 🚀 Project A — 브랜드 아이덴티티 생성기

브랜드 브리프(업종·타겟·키워드·톤앤매너)를 JSON으로 입력받아, LLM API로 **네이밍·슬로건·브랜드 스토리·컬러 팔레트**를 생성하고 이미지 생성 API로 **로고 시안**까지 뽑아주는 CLI 기반 Python 프로그램입니다. 4인 1팀 Term Project로, 각자 담당 모듈을 만들고 `main.py`에서 하나의 파이프라인으로 통합했습니다.

## 요약

| 항목 | 내용 |
|---|---|
| 프로그램 저장소 | https://github.com/rhgksruf472/-Project-A- |
| 실행 파일 | `main.py` |
| 실행 명령 | `python main.py` (대화형으로 브리프 경로·출력 폴더 입력) |
| LLM API | OpenAI GPT-4o (`chat.completions`) |
| 이미지 생성 API | OpenAI `gpt-image-1` (`images.generate`) |
| 결과물 | `output/brand_result.json`, `output/color_palette.png`, `output/logo_01.png`, `output/logo_02.png` |
| 팀 구성 | 4인 1팀 (역할별 모듈 분담) |
| 보너스 구현 | 다국어 네이밍(한글+영문 동시 생성) |

## 목차

- [프로그램 개요](#프로그램-개요)
- [팀 구성 및 역할](#팀-구성-및-역할)
- [실행 방법](#실행-방법)
- [API 키 설정 방법](#api-키-설정-방법)
- [결과물 확인 방법](#결과물-확인-방법)
- [기능 요약](#기능-요약)
- [에러 처리 정책](#에러-처리-정책)
- [과제 목표 대응표](#과제-목표-대응표)
- [저장소 구조](#저장소-구조)
- [보안 주의사항](#보안-주의사항)

## 프로그램 개요

브리프 파일 경로를 입력하면 아래 5단계가 순서대로 실행됩니다.

1. **브랜드 네이밍 생성** — GPT-4o에 브리프를 보내 네이밍 후보 3~5개와 각각의 의미를 JSON으로 받습니다.
2. **슬로건 생성** — 브랜드 톤앤매너에 맞는 슬로건/태그라인 3개를 생성합니다.
3. **브랜드 스토리 생성** — 탄생 배경·철학·비전을 담은 300자 내외 스토리를 생성합니다.
4. **컬러 팔레트 생성 + 시각화** — 메인 1개·서브 2개 컬러(HEX)를 추천받고, matplotlib으로 시각화해 PNG로 저장합니다.
5. **로고 시안 생성** — `gpt-image-1`로 투명 배경 심볼을 생성한 뒤, 브랜드명 워드마크를 합성해 PNG 2개로 저장합니다.

각 단계 결과는 `main.py`가 모아서 `output/brand_result.json` 하나로 저장합니다.

## 팀 구성 및 역할

브랜드 요소별로 4개 모듈을 나누어 각자 작업한 뒤, 통합 담당이 `main.py`에서 하나로 연결하는 구조입니다.

| 역할 | 담당 기능 | 산출물 |
|---|---|---|
| 통합·입력 | 브리프 로드, CLI 입력, 파이프라인 통합, 결과 저장, API 키 관리, README | `main.py` |
| 네이밍·카피 | 브랜드명 3~5개(+의미), 슬로건 3개 | `naming.py` |
| 스토리·컬러 | 브랜드 스토리, 컬러 추천(HEX) | `content.py` |
| 비주얼 | 컬러 팔레트 시각화, AI 로고 시안 | `visual.py` |

`main.py`는 각 모듈에서 함수만 임포트해 순서대로 호출합니다.

```python
from naming import generate_names, generate_slogans
from content import generate_story, generate_colors
from visual import draw_palette, generate_logos
```

## 실행 방법

1. 가상환경 생성 및 활성화 (Windows PowerShell 기준)

   ```
   python -m venv venv
   venv\Scripts\activate
   ```

2. 패키지 설치

   ```
   pip install -r requirements.txt
   ```

3. `.env` 파일 준비 — [API 키 설정 방법](#api-키-설정-방법) 참고

4. 실행

   ```
   python main.py
   ```

   실행하면 브리프 파일 경로와 출력 폴더를 물어보고, `[1/5]`~`[5/5]` 진행 로그가 출력된 뒤 완료 메시지와 함께 결과 폴더 경로가 안내됩니다.

## API 키 설정 방법

이 프로젝트 폴더(`C2_project-A/`)에 `.env` 파일을 만들고 아래 한 줄을 작성합니다.

```
OPENAI_API_KEY=발급받은_OpenAI_API_키
```

이 프로젝트는 코디세이 기관에서 제공한 OpenAI API 키를 사용했으며, 텍스트 생성(GPT-4o)과 이미지 생성(`gpt-image-1`) 모두 같은 키로 호출합니다.

`.env` 파일이 없거나 키가 비어있으면, 프로그램은 API를 전혀 호출하지 않고 즉시 안내 메시지를 출력한 뒤 종료합니다.

## 결과물 확인 방법

실행하면 지정한 출력 폴더(기본 `./output`)에 아래 파일이 생성됩니다.

| 파일 | 내용 |
|---|---|
| `brand_result.json` | 브리프 원본, 네이밍(한글+영문+의미), 슬로건 3개, 스토리, 컬러 팔레트, 생성된 이미지 경로 |
| `color_palette.png` | 메인·서브 컬러를 시각화한 이미지 |
| `logo_01.png`, `logo_02.png` | AI가 생성한 로고 시안 2개 |

<details>
<summary>실행 예시 결과 보기 (컬러 팔레트 + 로고 2종)</summary>

브리프: "성장 협업 플랫폼(코딩 교육) — 우주 탐험 모티프"로 실행한 결과입니다. 생성된 브랜드명은 `CosmoVoyage`(코스모항해)였습니다.

![컬러 팔레트](output/color_palette.png)

![로고 시안 1](output/logo_01.png)

![로고 시안 2](output/logo_02.png)

로켓·궤도·행성 모티프가 브리프의 "우주 탐험" 콘셉트를 반영해 생성되었고, 두 시안이 서로 다른 구도로 나왔습니다.

</details>

## 기능 요약

| 기능 | 설명 |
|---|---|
| 대화형 CLI | `input()`으로 브리프 경로(필수)·출력 폴더(선택, 기본 `./output`) 입력 |
| 브리프 검증 | JSON 파일에서 업종·타겟·키워드 등을 읽어 프롬프트에 반영 |
| 다국어 네이밍 (보너스) | `generate_names()`가 한글명(`name_ko`)과 영문명(`name_en`)을 동시에 생성 |
| 컬러 시각화 | `draw_palette()`가 matplotlib으로 메인·서브 컬러를 PNG로 렌더링 |
| 로고 생성 | `generate_logos()`가 `gpt-image-1`로 심볼을 만들고 PIL로 브랜드명 워드마크를 합성 |
| 에러 처리 | 각 `generate_*` 함수가 실패해도 프로그램이 중단되지 않고 다음 단계로 진행 |

## 에러 처리 정책

| 상황 | 처리 방식 |
|---|---|
| API 키 미설정 | `check_api_key()`가 즉시 안내 메시지를 출력하고 프로그램 종료 |
| 네이밍/슬로건/스토리/컬러 생성 실패 | 해당 함수가 오류 메시지를 출력하고 빈 값(`[]`/`""`/`{}`)을 반환, 다음 단계 계속 진행 |
| 로고 생성 실패 | 실패한 시안만 건너뛰고 나머지 시안 생성을 계속 진행, 성공한 경로만 저장 |
| 컬러 정보 없음 | 팔레트 시각화를 건너뛰고 빈 경로 저장 |

## 과제 목표 대응표

| 과제 목표 | 저장소 내 근거 |
|---|---|
| 브랜드 브리프 입력 → AI 브랜드 요소 생성 파이프라인 설명 | `main.py`의 `main()` — 브리프 로드 → 네이밍 → 슬로건 → 스토리 → 컬러 → 로고 → 저장 순서로 구성 |
| LLM API + 이미지 생성 API 조합 | `content.py`/`naming.py`는 `chat.completions.create()`, `visual.py`는 `images.generate()`(`gpt-image-1`) 사용, 로고 프롬프트에 네이밍·컬러 결과를 반영 |
| 컬러 팔레트 시각화 저장 방법 | `visual.py`의 `draw_palette()` — matplotlib으로 사각형 색상 패치를 그려 PNG로 저장 |
| API 오류 상황과 대응 방법 | 위 [에러 처리 정책](#에러-처리-정책) 참고 — 모든 `generate_*` 함수가 `try/except`로 예외를 잡아 빈 값 반환 |

## 저장소 구조

```
C2_project-A/
├── codyssey.md         # 과제 원문
├── README.md           # 이 문서
├── requirements.txt    # openai, python-dotenv, matplotlib, pillow 등
├── brief.json           # 팀 공통 브랜드 브리프
├── main.py              # 통합·입력 (파이프라인 실행)
├── naming.py             # 네이밍·카피
├── content.py            # 스토리·컬러
├── visual.py             # 컬러 팔레트 시각화 + 로고 생성
└── output/               # 실행 결과 (JSON + PNG 3종)
```

`.env`, `venv/`, `requirements-checklist.md`, `QnA.md`는 저장소 루트 `.gitignore`에 등록되어 있어 GitHub에 올라가지 않습니다.

## 보안 주의사항

- API 키는 코드에 직접 작성하지 않고 `.env` → `os.environ.get()`/`os.getenv()`로만 읽습니다.
- `.env`는 `.gitignore`에 등록되어 git에 커밋되지 않습니다.
- `brand_result.json`을 포함한 모든 결과 파일에는 실제 API 키 값이 포함되어 있지 않음을 확인했습니다.
