"""브랜드 네이밍·슬로건 (김해순 담당) — main.py가 가져다 쓰는 임포트 모듈."""

import json
import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def _strip_code_fence(text: str) -> str:
    text = text.strip()
    if text.startswith("```"):
        text = text.split("\n", 1)[1] if "\n" in text else text
        if text.endswith("```"):
            text = text.rsplit("```", 1)[0]
    return text.strip()


def build_naming_prompt(brief: dict, count: int = 4) -> str:
    keywords_str = ", ".join(brief.get("keywords", []))
    competitors_str = ", ".join(brief.get("competitors", []))
    return f"""
다음 비즈니스 브리프 정보를 바탕으로 브랜드 네이밍 후보 {count}가지를 제안해주세요.

[브랜드 브리프]
- 산업 분야: {brief.get('industry')}
- 타깃 고객: {brief.get('target')}
- 핵심 키워드: {keywords_str}
- 브랜드 톤앤매너: {brief.get('tone')}
- 경쟁사/유사 서비스: {competitors_str}
- 콘셉트 및 상세 메모: {brief.get('notes')}

[요청 사항]
경쟁사와 차별화되면서도 '우주 탐험/항해'와 'AI 기반 협업 학습'의 이미지가 직관적으로 드러나도록 작성해주세요.

아래 JSON 배열 형식으로만 응답하세요. 설명 문장이나 마크다운 코드블록 없이 JSON 그 자체만 출력합니다.
[
  {{"name_ko": "한글명", "name_en": "영문명", "meaning": "네이밍 의미 및 유래"}}
]
""".strip()


def generate_names(brief: dict, count: int = 4) -> list:
    """브랜드명 후보를 생성한다. 실패 시 빈 리스트를 반환한다."""
    try:
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "당신은 스타트업 브랜딩 및 네이밍 전문 크리에이티브 디렉터입니다. "
                        "요청받은 JSON 형식만 정확히 출력합니다."
                    ),
                },
                {"role": "user", "content": build_naming_prompt(brief, count)},
            ],
            temperature=0.7,
        )
        text = _strip_code_fence(response.choices[0].message.content)
        return json.loads(text)
    except Exception as e:
        print(f"오류: 브랜드 네이밍 생성 실패 ({e})")
        return []


def build_slogan_prompt(brief: dict) -> str:
    keywords_str = ", ".join(brief.get("keywords", []))
    return f"""
다음 비즈니스 브리프를 바탕으로 브랜드 슬로건/태그라인 3개를 제안해주세요.

[브랜드 브리프]
- 산업 분야: {brief.get('industry')}
- 핵심 키워드: {keywords_str}
- 브랜드 톤앤매너: {brief.get('tone')}
- 콘셉트 및 상세 메모: {brief.get('notes')}

[요청 사항]
아래 JSON 배열 형식으로만 응답하세요. 설명 문장 없이 JSON 그 자체만 출력합니다.
["슬로건1", "슬로건2", "슬로건3"]
""".strip()


def generate_slogans(brief: dict) -> list:
    """슬로건 3개를 생성한다. 실패 시 빈 리스트를 반환한다."""
    try:
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {
                    "role": "system",
                    "content": "당신은 브랜드 카피라이터입니다. 요청받은 JSON 형식만 정확히 출력합니다.",
                },
                {"role": "user", "content": build_slogan_prompt(brief)},
            ],
            temperature=0.7,
        )
        text = _strip_code_fence(response.choices[0].message.content)
        return json.loads(text)
    except Exception as e:
        print(f"오류: 슬로건 생성 실패 ({e})")
        return []


if __name__ == "__main__":
    with open("brief.json", "r", encoding="utf-8") as f:
        brief_data = json.load(f)

    print("=== 네이밍 ===")
    for item in generate_names(brief_data):
        print(f"- {item.get('name_ko')} ({item.get('name_en')}): {item.get('meaning')}")

    print("\n=== 슬로건 ===")
    for slogan in generate_slogans(brief_data):
        print(f"- {slogan}")
