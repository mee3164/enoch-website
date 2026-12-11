# 원래 포스터(src_original.png)에서 그림만 잘라 icons/*.png로 (3배 확대 + 약한 샤픈, 흰 배경은 흰색으로 정리)
import sys
from PIL import Image, ImageFilter
im = Image.open(sys.argv[1] if len(sys.argv) > 1 else "src_original.png").convert("RGB")
B = {
 "bag": (98, 392, 188, 478), "tissue": (238, 396, 374, 482), "diaper": (98, 522, 184, 594),
 "vinyl": (238, 512, 376, 598), "receipt": (102, 632, 174, 718), "ceramic": (238, 628, 378, 718),
 "bone": (150, 756, 306, 818), "pet": (476, 398, 608, 497), "glass": (472, 595, 608, 692),
 "plastic": (472, 782, 610, 888),
 "p_empty": (70, 1003, 132, 1065), "p_rinse": (250, 1003, 312, 1065), "p_sort": (433, 1003, 495, 1065), "p_mix": (614, 1003, 676, 1065),
}
for k, b in B.items():
    c = im.crop(b)
    c = c.point(lambda v: v)  # 그대로
    px = c.load()
    for y in range(c.height):
        for x in range(c.width):
            r, g, bb = px[x, y]
            if r > 238 and g > 238 and bb > 238: px[x, y] = (255, 255, 255)
    c = c.resize((c.width * 3, c.height * 3), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 70, 2))
    c.save(f"icons/{k}.png")
