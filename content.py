"""브랜드 스토리·컬러 추천 (정혜미 담당) — main.py가 가져다 쓰는 임포트 모듈.

컬러 팔레트 시각화(PNG)와 로고 생성은 visual.py 담당이므로 여기서 다루지 않는다.
"""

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


def build_story_prompt(brief: dict) -> str:
    keywords_str = ", ".join(brief.get("keywords", []))
    return f"""
다음 비즈니스 브리프를 바탕으로 브랜드 스토리를 300자 내외로 작성해주세요.

[브랜드 브리프]
- 산업 분야: {brief.get('industry')}
- 핵심 키워드: {keywords_str}
- 브랜드 톤앤매너: {brief.get('tone')}
- 콘셉트 및 상세 메모: {brief.get('notes')}

[요청 사항]
'우주 탐험'과 'AI 협업'의 이미지를 활용하여, 브랜드의 탄생 배경·철학·비전을 담아
300자 내외의 순수 텍스트로만 작성해주세요. 마크다운, 제목, 따옴표 없이 본문만 출력합니다.
""".strip()


def generate_story(brief: dict) -> str:
    """브랜드 스토리(300자 내외)를 생성한다. 실패 시 빈 문자열을 반환한다."""
    try:
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {"role": "system", "content": "당신은 전문 브랜드 스토리텔러입니다."},
                {"role": "user", "content": build_story_prompt(brief)},
            ],
            temperature=0.8,
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        print(f"오류: 브랜드 스토리 생성 실패 ({e})")
        return ""


def build_color_prompt(brief: dict) -> str:
    keywords_str = ", ".join(brief.get("keywords", []))
    return f"""
다음 비즈니스 브리프를 바탕으로 브랜드 컬러를 추천해주세요.

[브랜드 브리프]
- 산업 분야: {brief.get('industry')}
- 핵심 키워드: {keywords_str}
- 브랜드 톤앤매너: {brief.get('tone')}
- 콘셉트 및 상세 메모: {brief.get('notes')}

[요청 사항]
우주의 신비로움과 미래지향적인 AI 느낌이 조화로운 메인 컬러 1개, 서브 컬러 2개를 추천해주세요.

아래 JSON 형식으로만 응답하세요. 설명 문장이나 마크다운 코드블록 없이 JSON 그 자체만 출력합니다.
{{"main": {{"hex": "#RRGGBB", "name": "컬러 이름"}}, "sub": [{{"hex": "#RRGGBB", "name": "컬러 이름"}}, {{"hex": "#RRGGBB", "name": "컬러 이름"}}]}}
""".strip()


def generate_colors(brief: dict) -> dict:
    """메인/서브 컬러(HEX)를 추천받는다. 실패 시 빈 딕셔너리를 반환한다."""
    try:
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {
                    "role": "system",
                    "content": "당신은 전문 브랜드 비주얼 디자이너입니다. 요청받은 JSON 형식만 정확히 출력합니다.",
                },
                {"role": "user", "content": build_color_prompt(brief)},
            ],
            temperature=0.8,
        )
        text = _strip_code_fence(response.choices[0].message.content)
        return json.loads(text)
    except Exception as e:
        print(f"오류: 컬러 팔레트 생성 실패 ({e})")
        return {}


if __name__ == "__main__":
    with open("brief.json", "r", encoding="utf-8") as f:
        brief_data = json.load(f)

    print("=== 브랜드 스토리 ===")
    print(generate_story(brief_data))

    print("\n=== 컬러 팔레트 ===")
    print(generate_colors(brief_data))
