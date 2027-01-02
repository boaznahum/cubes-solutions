"""The Hebrew YouTube thumbnails, made from the finished English ones: nothing is drawn in 3D again.

    python3 tools/thumb_he.py                # every video of every guide in WORDS
    python3 tools/thumb_he.py bandaged-5x5   # one guide

Reads tools/<guide>/video/thumbnails/NAME.png and writes NAME-he.png beside it. Hebrew runs from right to left, so the cube
before the step moves to the right side, the one after it to the left, and the arrow points left. A new or changed English
thumbnail: run this again (its words are in WORDS). Font: Heebo (open licence, tools/fonts).
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFont

import logo_on

HERE = os.path.dirname(os.path.abspath(__file__))
W, H, WHITE, ORANGE, YELLOW = 1280, 720, "#ffffff", "#ff8a00", "#ffd54a"
CUBE_TOP, HALF, LEFT, RIGHT = 262, 238, 330, 950        # where thumb.py puts the two cubes: from this line down, this far around x
WORDS = {  # guide: (the puzzle's name, {thumbnail: (label, words)})
    "bandaged-5x5": ("קוביית 5×5 חסומה", {
        "0-full-video": ("הסרטון המלא", "כל שלב, לאט"),
        "1-story": ("הסיפור", "כל התוכנית ב-3 דקות"),
        "2-step1": ("שלב 1", "השכבה הצהובה"),
        "3-step2": ("שלב 2", "האריחים הארוכים למעלה"),
        "4-step3": ("שלב 3", "האריחים הארוכים למקומם"),
        "5-step4": ("שלב 4", "המרכזים הצהובים"),
        "6-step5": ("שלב 5", "מסיימים את ה-3×3"),
        "7-step6a": ("שלב 6a", "הקצוות הצדדיים"),
        "8-step6b": ("שלב 6b", "הקצוות הלבנים"),
        "9-step6c": ("שלב 6c", "המרכזים האחרונים"),
        "10-step2-advanced-1": ("מקרי שלב 2", "מתקדמים 1: שש קוביות אמיתיות")}),
    "beginner-3x3": ("קובייה 3×3", {
        "0-full-video": ("הסרטון המלא", "כל שלב, לאט"),
        "1-story": ("הסיפור", "כל השלבים ב-2.5 דקות"),
        "2-step1": ("שלב 1", "הצלב הלבן"),
        "3-step2": ("שלב 2", "הפינות הלבנות"),
        "4-step3": ("שלב 3", "השכבה השנייה"),
        "5-step4": ("שלב 4", "הצלב הצהוב"),
        "6-step5": ("שלב 5", "הפינות הצהובות למקומן"),
        "7-step6": ("שלב 6", "מסובבים את הפינות הצהובות")}),
    "2x2": ("קובייה 2×2", {
        "0-full-video": ("הסרטון המלא", "כל שלב, לאט"),
        "1-story": ("הסיפור", "כל השלבים ב-2 דקות"),
        "2-step1": ("שלב 1", "השכבה הראשונה"),
        "3-step2": ("שלב 2", "הפינות הצהובות למקומן"),
        "4-step3": ("שלב 3", "מסובבים את הפינות הצהובות")}),
    "skewb": ("סקיוב", {
        "0-full-video": ("הסרטון המלא", "כל שלב, לאט"),
        "1-story": ("הסיפור", "כל השלבים ב-2.5 דקות"),
        "2-step1": ("שלב 1", "הפאה הלבנה"),
        "3-step2": ("שלב 2", "הפינות הצהובות"),
        "4-step3": ("שלב 3", "המרכז הצהוב"),
        "5-step4": ("שלב 4", "המרכזים האחרונים")}),
    "2x2x3": ("קובייה \u202a2×2×3\u202c", {        # the marks: without them it reads 3×2×2
        "0-full-video": ("הסרטון המלא", "כל שלב, לאט"),
        "1-story": ("הסיפור", "כל השלבים ב-2.5 דקות"),
        "2-step1": ("שלב 1", "הלבן למעלה"),
        "3-step2": ("שלב 2", "הפינות בסדר הנכון"),
        "4-step3": ("שלב 3", "השכבה האמצעית")}),
    "bandaged-3x3-tiles": ("Bicube", {
        "0-full-video": ("הסרטון המלא", "כל שלב, לאט"),
        "1-story": ("הסיפור", "כל השלבים ב-3 דקות"),
        "2-step1": ("שלב 1", "הצורה"),
        "3-loop": ("הלולאה", "רצף אחד לרוב הדרך"),
        "4-step21": ("שלב 2.1", "אל עמדת הזינוק, והביתה"),
        "5-step22": ("שלב 2.2", "הפינה השנייה"),
        "6-step23": ("שלב 2.3", "הפינה השלישית"),
        "7-step24": ("שלב 2.4", "השכבה התחתונה מוכנה"),
        "8-step3": ("שלב 3", "שלוש הפינות האחרונות")}),
}


def font(size):
    f = ImageFont.truetype(os.path.join(HERE, "fonts", "Heebo.ttf"), size, layout_engine=ImageFont.Layout.RAQM)
    f.set_variation_by_axes([800])
    return f


def fitted(text, size, width):
    while font(size).getlength(text, direction="rtl") > width:
        size -= 2
    return font(size)


def shape(im, kind, *points, **more):
    m = Image.new("L", (W * 3, H * 3), 0)
    getattr(ImageDraw.Draw(m), kind)([(a * 3, b * 3) for a, b in points], fill=255, **more)
    im.paste(ORANGE, (0, 0), m.resize((W, H), Image.LANCZOS))


def thumbnail(english, puzzle, label, words):
    old = Image.open(english).convert("RGB")
    assert old.size == (W, H), english
    im = Image.new("RGB", (W, H))
    for y in range(H):
        im.paste(old.getpixel((2, y)), (0, y, W, y + 1))                         # the background: one colour a line
    for a, b in ((LEFT, RIGHT), (RIGHT, LEFT)):
        im.paste(old.crop((a - HALF, CUBE_TOP, a + HALF, H)), (b - HALF, CUBE_TOP))
    d, f = ImageDraw.Draw(im), font(88)
    wide = f.getlength(label, direction="rtl") + 70
    shape(im, "rounded_rectangle", (W - 50 - wide, 34), (W - 50, 146), radius=84)
    d.text((W - 50 - wide / 2, 90), label, font=f, fill=WHITE, anchor="mm", direction="rtl")
    left = logo_on.thumbnail(im) if logo_on.there(old) else 50                   # as in the English one: a finished one stays without the logo
    d.text((W - 86 - wide, 90), puzzle, font=fitted(puzzle, 88, W - wide - 86 - left), fill=WHITE, anchor="rm", direction="rtl")
    d.text((W - 52, 206), words, font=fitted(words, 100, W - 104), fill=YELLOW, anchor="rm", direction="rtl")
    shape(im, "polygon", (709, 472), (639, 472), (639, 434), (571, 492), (639, 550), (639, 512), (709, 512))
    return im


if __name__ == "__main__":
    for guide in sys.argv[1:] or WORDS:
        puzzle, videos = WORDS[guide]
        folder = os.path.join(HERE, guide, "video", "thumbnails")
        lost = {f[:-4] for f in os.listdir(folder) if f.endswith(".png") and not f.endswith("-he.png")} ^ set(videos)
        assert not lost, f"{guide}: thumbnails and WORDS differ: {lost}"
        for name, (label, words) in videos.items():
            thumbnail(os.path.join(folder, name + ".png"), puzzle, label, words).save(os.path.join(folder, name + "-he.png"))
            print("made", guide, name)
