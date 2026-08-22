"""컬러 팔레트 시각화 + AI 로고 생성 (장상민 담당) — main.py가 가져다 쓰는 임포트 모듈."""

import base64
import os
from io import BytesIO
from pathlib import Path

import matplotlib.pyplot as plt
from dotenv import load_dotenv
from openai import OpenAI
from PIL import Image, ImageDraw, ImageFont

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def draw_palette(colors: dict, out_dir: str) -> str:
    """컬러 팔레트를 matplotlib으로 시각화해 PNG로 저장한다. 실패 시 빈 문자열을 반환한다."""
    try:
        hex_list = []
        labels = []
        main = (colors or {}).get("main") or {}
        if main.get("hex"):
            hex_list.append(main["hex"])
            labels.append("Main Color")
        for i, sub in enumerate((colors or {}).get("sub", []), start=1):
            if sub.get("hex"):
                hex_list.append(sub["hex"])
                labels.append(f"Sub Color {i}")

        if not hex_list:
            print("오류: 팔레트를 그릴 컬러 정보가 없습니다.")
            return ""

        os.makedirs(out_dir, exist_ok=True)
        plt.rcParams["axes.unicode_minus"] = False
        fig, axes = plt.subplots(1, len(hex_list), figsize=(4 * len(hex_list), 5))
        if len(hex_list) == 1:
            axes = [axes]
        for ax, color, label in zip(axes, hex_list, labels):
            ax.add_patch(plt.Rectangle((0, 0), 1, 1, color=color))
            ax.text(0.5, -0.1, label, ha="center", va="top", fontsize=12, fontweight="bold")
            ax.text(0.5, -0.2, color.upper(), ha="center", va="top", fontsize=11)
            ax.axis("off")
        plt.suptitle("Brand Color Palette", fontsize=18, fontweight="bold")
        plt.tight_layout(rect=[0, 0.1, 1, 0.95])

        output_path = os.path.join(out_dir, "color_palette.png")
        plt.savefig(output_path)
        plt.close()
        return output_path
    except Exception as e:
        print(f"오류: 컬러 팔레트 이미지 생성 실패 ({e})")
        return ""


def _build_logo_prompt(brief: dict, colors: dict, brand_name: str, variation: int) -> str:
    keywords = ", ".join(brief.get("keywords", []))
    competitors = ", ".join(brief.get("competitors", [])) or "없음"

    hex_values = [(colors or {}).get("main", {}).get("hex", "")]
    hex_values += [c.get("hex", "") for c in (colors or {}).get("sub", [])]
    hex_values = [h for h in hex_values if h]
    colors_str = ", ".join(hex_values) or "choose a suitable high-contrast palette"

    variation_line = (
        "explore a dynamic orbital path and vivid cyan accent while keeping the mark simple."
        if variation == 1
        else "explore a compact rocket-and-planet geometry and vivid coral accent while keeping the mark simple."
    )

    return f"""
Create a polished, distinctive company logo mark for a Korean {brief.get('industry')}.

Brand context:
- Target audience: {brief.get('target')}
- Core keywords: {keywords}
- Brand tone: {brief.get('tone')}
- Competitors to differentiate from: {competitors}
- Creative direction: {brief.get('notes')}
- Brand name to render in the logo: {brand_name}
- Recommended Hex colors: {colors_str}

Design requirements:
- Create an original symbol combining collaborative learning, self-directed growth,
  and an optimistic space-exploration feeling: a subtle rocket or orbital path,
  a glowing planet, and a forward-moving constellation may be abstracted into one
  memorable mark.
- Modern, energetic, intelligent, and approachable; suitable for a coding education
  platform and usable at small sizes.
- Use a clear silhouette, strong geometry, restrained details, and a professional
  high-contrast palette with one vivid accent color.
- Generate the symbol only; the exact brand name will be typeset programmatically
  below it, so do not render any text, letters, or numbers in this image.
- No extra words, taglines, numbers, UI mockups, mascots, gradients as the main shape,
  photorealism, 3D mockup, watermark, or resemblance to competitor logos.
- Center the symbol on a transparent background, with generous padding.
- Output should look like a finished vector-style brand asset rendered as a clean PNG.
- Variation direction: {variation_line}
""".strip()


def _render_logo_with_wordmark(image_data: bytes, output_path: str, brand_name: str, main_hex: str) -> None:
    symbol = Image.open(BytesIO(image_data)).convert("RGBA")
    alpha_bbox = symbol.getchannel("A").getbbox()
    if alpha_bbox:
        symbol = symbol.crop(alpha_bbox)

    canvas = Image.new("RGBA", (1024, 1024), (0, 0, 0, 0))
    symbol.thumbnail((760, 690), Image.Resampling.LANCZOS)
    symbol_x = (canvas.width - symbol.width) // 2
    canvas.alpha_composite(symbol, (symbol_x, 35))

    font_path = Path("C:/Windows/Fonts/segoeuib.ttf")
    font = ImageFont.truetype(font_path, 92) if font_path.exists() else ImageFont.load_default()
    draw = ImageDraw.Draw(canvas)
    text_bbox = draw.textbbox((0, 0), brand_name, font=font)
    text_x = (canvas.width - (text_bbox[2] - text_bbox[0])) // 2
    draw.text((text_x, 790), brand_name, font=font, fill=main_hex or "#1F4B99")

    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    canvas.save(output_path, format="PNG")


def generate_logos(brief: dict, names: list, colors: dict, out_dir: str, count: int = 2) -> list:
    """로고 시안 PNG를 count개 생성한다. 실패한 시안은 건너뛰고 성공한 경로만 반환한다."""
    if not os.getenv("OPENAI_API_KEY"):
        print("오류: .env에 OPENAI_API_KEY가 설정되어 있지 않습니다.")
        return []

    brand_name = (names[0].get("name_en") if names else None) or brief.get("industry", "Brand")
    main_hex = (colors or {}).get("main", {}).get("hex", "")

    os.makedirs(out_dir, exist_ok=True)
    saved_paths = []
    for variation in range(1, count + 1):
        try:
            result = client.images.generate(
                model="gpt-image-1",
                prompt=_build_logo_prompt(brief, colors or {}, brand_name, variation),
                size="1024x1024",
                quality="high",
                background="transparent",
            )
            image_data = result.data[0].b64_json
            if not image_data:
                raise RuntimeError("이미지 API가 이미지 데이터를 반환하지 않았습니다.")

            output_path = os.path.join(out_dir, f"logo_{variation:02d}.png")
            _render_logo_with_wordmark(base64.b64decode(image_data), output_path, brand_name, main_hex)
            saved_paths.append(output_path)
            print(f"  - 저장: {output_path}")
        except Exception as e:
            print(f"오류: 로고 시안 {variation} 생성 실패 ({e})")
            continue

    return saved_paths


if __name__ == "__main__":
    import json

    with open("brief.json", "r", encoding="utf-8") as f:
        brief_data = json.load(f)

    test_colors = {"main": {"hex": "#1A1A40"}, "sub": [{"hex": "#5B5BE5"}, {"hex": "#FFD166"}]}
    test_names = [{"name_ko": "테스트", "name_en": "StarNet", "meaning": "테스트용 임시 네이밍"}]

    print("팔레트:", draw_palette(test_colors, "output"))
    print("로고:", generate_logos(brief_data, test_names, test_colors, "output"))
