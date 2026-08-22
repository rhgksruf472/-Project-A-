"""AI 브랜드 아이덴티티 생성기 — 통합·입력 (고한결 담당) 메인 파이프라인.

naming.py / content.py / visual.py의 함수를 순서대로 호출해 결과를 모으고,
output 폴더에 brand_result.json과 이미지 파일들을 저장한다.
"""

import json
import os
import sys

from dotenv import load_dotenv

from naming import generate_names, generate_slogans
from content import generate_story, generate_colors
from visual import draw_palette, generate_logos

load_dotenv()


def check_api_key() -> None:
    """API 키가 없으면 안내 메시지를 출력하고 프로그램을 종료한다."""
    if not os.environ.get("OPENAI_API_KEY"):
        print("오류: API 키가 설정되지 않았습니다.")
        print(".env 파일에 OPENAI_API_KEY를 설정해주세요.")
        sys.exit(1)


def load_brief(path: str) -> dict:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def save_result(result: dict, out_dir: str) -> str:
    os.makedirs(out_dir, exist_ok=True)
    output_path = os.path.join(out_dir, "brand_result.json")
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)
    return output_path


def main() -> None:
    print("\n🎨 AI 브랜드 아이덴티티 생성기\n")
    check_api_key()

    brief_path = input("브리프 파일 경로를 입력하세요: ").strip()
    out_dir = input("출력 폴더 경로를 입력하세요 (엔터 시 ./output): ").strip() or "./output"

    brief = load_brief(brief_path)

    print("\n[1/5] 브랜드 네이밍 생성 중...")
    names = generate_names(brief)
    for item in names:
        print(f"  - {item.get('name_ko')} ({item.get('name_en')}): {item.get('meaning')}")

    print("[2/5] 슬로건 생성 중...")
    slogans = generate_slogans(brief)
    for slogan in slogans:
        print(f"  - {slogan}")

    print("[3/5] 브랜드 스토리 생성 중...")
    story = generate_story(brief)
    print(f"  - 스토리 생성 완료 ({len(story)}자)" if story else "  - 스토리 생성 실패, 다음 단계로 진행합니다.")

    print("[4/5] 컬러 팔레트 생성 중...")
    colors = generate_colors(brief)
    palette_path = ""
    if colors:
        print(f"  - 메인: {colors.get('main', {}).get('hex', '?')}")
        sub_hex = ", ".join(c.get("hex", "?") for c in colors.get("sub", []))
        print(f"  - 서브: {sub_hex}")
        palette_path = draw_palette(colors, out_dir)
        if palette_path:
            print(f"  - 저장: {palette_path}")
    else:
        print("  - 컬러 생성 실패, 다음 단계로 진행합니다.")

    print("[5/5] 로고 시안 생성 중...")
    logo_paths = generate_logos(brief, names, colors, out_dir)

    result = {
        "brief": brief,
        "names": names,
        "slogans": slogans,
        "story": story,
        "colors": colors,
        "assets": {"palette": palette_path, "logos": logo_paths},
    }
    result_path = save_result(result, out_dir)

    print(f"\n✅ 완료! {out_dir} 폴더를 확인하세요. (결과: {result_path})")


if __name__ == "__main__":
    main()
