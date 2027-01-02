"""What YouTube needs beside the films of film.py: title, description with links and chapters, tags, subtitles, thumbnails; English and Hebrew.

    python3 film_youtube.py OUT                # the texts and subtitles of the five videos, with the names they get in Drive
    python3 film_youtube.py OUT --no-sound     # the same without the sounds: nothing is spoken; for new times after move_voice.py
    python3 film_youtube.py thumbs FOLDER OUT  # the thumbnails, from the pictures that film.py drew into FOLDER

Nothing is uploaded from here. The times come from film.py, in frames. The source of the method is credited in every description.
"""
import os
import subprocess
import sys

import film as F
import film_voice as W

TOOLS = os.path.join(F.HERE, "..", "..")
sys.path.insert(0, TOOLS)
import contact  # noqa: E402

URL = "https://boaznahum.github.io/cubes-solutions/guides/polaris-cube/"
APP = "https://boaznahum.github.io/cubes-solutions/apps/polaris-cube/"
SOURCE = "How To Solve A Polaris Cube by Simply Bailey: https://youtu.be/-k71Fdnp2j4"
HASH = "#polariscube #twistypuzzle #cube"
TAGS = {"English": "polaris cube, how to solve a polaris cube, polaris cube tutorial, polaris cube solution, twisty puzzle, skewb, star puzzle, puzzle tutorial",
        "Hebrew": "פולאריס קיוב, איך פותרים פולאריס קיוב, פתרון פולאריס, קובייה הונגרית, פאזל מסתובב, מדריך קוביות"}
VIDEOS = [  # label = file name; anchor in the guide; English title, about; Hebrew title, about
    ("0 The full video", "", "the full solution, step by step", "The whole solution of the Polaris Cube in three steps: first the story in short, then every step slowly.",
     "הפתרון המלא, שלב אחרי שלב", "כל הפתרון של הפולאריס קיוב בשלושה שלבים: קודם הסיפור בקצרה, ואחר כך כל שלב לאט."),
    ("1 The story", "story", "the whole solution in short", "The three steps, the goal of each, and one puzzle solved from start to end. The next videos go slowly through each step.",
     "כל הפתרון בקצרה", "שלושת השלבים, המטרה של כל אחד, ופאזל אחד שנפתר מההתחלה ועד הסוף. הסרטונים הבאים עוברים לאט על כל שלב."),
    ("2 Step 1, the corners", "corners", "step 1, the corners", "How to bring all eight corners to their places, with one corner to turn and a simple cube as the map.",
     "שלב 1, הפינות", "איך מביאים את כל שמונה הפינות למקומות שלהן, כשמסובבים סביב פינה אחת וקובייה פשוטה היא המפה."),
    ("3 Step 2, the stars", "stars", "step 2, the stars", "One sequence, the star moves, brings all six stars home: the first star, the opposite one, and the last four.",
     "שלב 2, הכוכבים", "רצף אחד, מהלכי הכוכבים, מביא הביתה את כל ששת הכוכבים: הכוכב הראשון, זה שמולו, וארבעת האחרונים."),
    ("4 Step 3, the leaves", "leaves", "step 3, the leaves", "Three moves, the elevator, bring every leaf to its corner. At the end the puzzle is closed, and solved.",
     "שלב 3, העלים", "שלושה מהלכים, המעלית, מביאים כל עלה לפינה שלו. בסוף סוגרים את הפאזל, והוא פתור."),
]
WORDS = {
    "English": dict(how="How to solve the Polaris Cube: ", i=2, app="The app: it reads your own puzzle from six photos and shows every move: ", guide="The written guide, with every picture: ",
                    sheet="Cheat sheet to print: ", step="This step in the guide: ", source="The method comes from the video ", chapters="Chapters", others="The other videos in this series"),
    "Hebrew": dict(how="איך פותרים פולאריס קיוב: ", i=4, app="האפליקציה: קוראת את הפאזל שלכם משש תמונות ומראה כל מהלך: ", guide="המדריך הכתוב (באנגלית), עם כל התמונות: ",
                   sheet="דף מהלכים להדפסה: ", step="השלב הזה במדריך: ", source="השיטה היא מהסרטון ", chapters="פרקים", others="הסרטונים האחרים בסדרה")}
TITLES = {  # the headings of the films that are chapters, in Hebrew
    "Welcome": "ברוכים הבאים", "The pieces": "החלקים", "It doesn't turn yet": "עוד לא מסתובב", "The plan": "התוכנית", "Step 1: the corners": "שלב 1: הפינות",
    "Step 2: the stars": "שלב 2: הכוכבים", "Step 3: the leaves": "שלב 3: העלים", "Close the puzzle": "סוגרים את הפאזל", "Solved": "פתור", "The moves": "המהלכים",
    "Which corner comes next?": "איזו פינה באה עכשיו?", "The first corner": "הפינה הראשונה", "The second corner": "הפינה השנייה", "The third corner": "הפינה השלישית",
    "The fourth corner": "הפינה הרביעית", "All eight": "כל השמונה", "One more case": "עוד מקרה אחד", "Step 1 is done": "שלב 1 גמור", "One sequence": "רצף אחד",
    "What it does": "מה הוא עושה", "Is a star in place?": "האם הכוכב במקום?", "The first star": "הכוכב הראשון", "The opposite star": "הכוכב שממול",
    "The last four": "ארבעת האחרונים", "None of the four?": "אף אחד מהארבעה?", "Step 2 is done": "שלב 2 גמור", "When is a leaf right?": "מתי עלה במקום הנכון?",
    "Three corners": "שלוש פינות", "Find the leaf": "מחפשים את העלה", "The first leaf": "העלה הראשון", "The second leaf": "העלה השני", "The third leaf": "העלה השלישי",
    "The next corner": "הפינה הבאה", "Two at once": "שתיים בבת אחת", "The last corner": "הפינה האחרונה", "Two leaves swapped?": "שני עלים התחלפו?"}
THUMBS = {  # file: (label, words, Hebrew label, Hebrew words, before, after): which pose, which pieces are in colour
    "0-full-video": ("FULL VIDEO", "Every step, slowly", "הסרטון המלא", "כל שלב, לאט", ("after-mix", "", 1), ("solved", "", 1)),
    "1-story": ("THE STORY", "All the steps in 2.5 minutes", "הסיפור", "כל השלבים ב-2.5 דקות", ("after-mix", "", 1), ("solved", "", 1)),
    "2-step1": ("STEP 1", "The corners", "שלב 1", "הפינות", ("after-mix", "1", 0), ("after-1", "1", 0)),
    "3-step2": ("STEP 2", "The stars", "שלב 2", "הכוכבים", ("after-1", "2", 0), ("after-2", "2", 0)),
    "4-step3": ("STEP 3", "The leaves", "שלב 3", "העלים", ("after-2", "3", 0), ("solved", "", 1)),
}


def clock(t):
    return f"{int(t + 0.01) // 60}:{int(t + 0.01) % 60:02}"


def chapters(film, lang):
    out, old, length = [], "", len(film.line) / F.FPS
    for i, (a, _, _, _) in enumerate(film.line):
        if a[5] and a[5] != old:
            old, t = a[5], i / F.FPS
            if not out or t - out[-1][0] >= 10 and length - t >= 10:
                out.append((t if out else 0, old if lang == "English" else TITLES[old]))
    assert len(out) >= 3
    return [f"{clock(t)} {w}" for t, w in out]


def texts(out, sounds=True):
    page = open(os.path.join(TOOLS, "..", "guides", "polaris-cube", "index.html"), encoding="utf-8").read()
    os.makedirs(out, exist_ok=True)
    films = [F.Film(p) for p in W.PARTS]
    for lang, w in WORDS.items():
        he = lang == "Hebrew"
        for n, v in enumerate(VIDEOS):
            assert not v[1] or f'id="{v[1]}"' in page, v
            title, t, when = w["how"] + v[w["i"]], 0, []
            if n:
                when = chapters(films[n - 1], lang)
            else:
                for f, x in zip(films, VIDEOS[1:]):
                    when.append(f"{clock(t)} {x[w['i']]}")
                    t += len(f.line) / F.FPS
            body = "\n".join([v[w["i"] + 1], "", w["app"] + APP, w["guide"] + URL, w["sheet"] + URL + "cheat-sheet.html", *([w["step"] + URL + "#" + v[1]] if n else []), "",
                              w["source"] + SOURCE, "", contact.ALL_HE if he else contact.ALL, "", contact.LINE_HE if he else contact.LINE, "", w["chapters"], *when, "", w["others"],
                              *[x[w["i"]] for x in VIDEOS if x is not v], "", HASH])
            assert len(title) <= 100 and len(body) <= 5000 and not set("<>") & set(title + body)
            with open(os.path.join(out, f"{v[0]}, {lang} title, description, tags.txt"), "w", encoding="utf-8", newline="\r\n") as f:
                f.write(f"TITLE\n{title}\n\nDESCRIPTION\n{body}\n\nTAGS\n{TAGS[lang]}\n")
    assert sum(map(len, TAGS.values())) <= 500
    for n, v in enumerate(VIDEOS):
        base = os.path.join(out, v[0])
        W.make(W.PARTS if n == 0 else [W.PARTS[n - 1]], "-", base, sounds)
        os.replace(base + ".en.srt", base + ", English subtitles.srt")
        subprocess.run([sys.executable, os.path.join(TOOLS, "srt_to_ytt.py"), base + ".he.srt", base + ", Hebrew subtitles.ytt"], check=True)
        if sounds:
            os.replace(base + ".he.m4a", base + ", Hebrew voice.m4a")
            os.replace(base + ".en.m4a", base + ", English voice.m4a")
        os.remove(base + ".he.srt")


def thumb_film():
    """A film whose pictures are those of the thumbnails: {(pose, colours, closed): picture}."""
    film, names = F.Film("part1-story"), {}
    film.pics = {}
    for row in THUMBS.values():
        for what in row[4:]:
            pose, step, shut = what
            film.pose, film.closed, film.step = F.POSES["solved open" if pose == "solved" else pose], bool(shut), ""
            film.colours(step)
            names[what] = film.look()[0]
    return film, names


def thumbs(folder, out):
    import importlib.util
    from PIL import Image, ImageDraw, ImageEnhance, ImageFilter
    import logo_on
    kept = dict(sys.modules)
    shared = os.path.join(TOOLS, "beginner-3x3", "video")
    sys.path.insert(0, shared)
    for k in ("make", "realistic", "model", "figures", "solve"):
        sys.modules.pop(k, None)
    spec = importlib.util.spec_from_file_location("thumb_3x3", os.path.join(shared, "thumb.py"))
    T = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(T)
    sys.path.remove(shared)
    sys.modules.update(kept)
    import thumb_he as H
    film, names = thumb_film()
    missing = [n for n in names.values() if not os.path.exists(os.path.join(folder, n + ".id.png"))]
    if missing:
        film.line = [((n, "", (), None, (), "", ()),) * 2 + (0, None) for n in missing]
        F.draw([film], folder, 720, 48, (1, 1), False)

    def put(im, name, cx, bottom=694, height=440):
        c = Image.open(os.path.join(folder, name + ".png")).convert("RGBA")
        c = c.crop(c.getchannel("A").point(lambda a: 255 * (a > 20)).getbbox())
        alpha, c = c.getchannel("A"), ImageEnhance.Brightness(c.convert("RGB")).enhance(1.08)
        c.putalpha(alpha)
        c = c.resize((round(c.width * height / c.height), height), Image.LANCZOS)
        shade = Image.new("L", im.size, 0)
        ImageDraw.Draw(shade).ellipse((cx - c.width * 0.5, bottom - height * 0.2, cx + c.width * 0.5, bottom + 14), fill=170)
        im.paste((2, 18, 28), (0, 0), shade.filter(ImageFilter.GaussianBlur(18)))
        im.paste(c, (round(cx - c.width / 2), bottom - height), c)

    os.makedirs(out, exist_ok=True)
    for file, (label, words, hlabel, hwords, before, after) in THUMBS.items():
        for he in (False, True):
            im = Image.new("RGB", (T.W, T.H))
            d = ImageDraw.Draw(im)
            for y in range(T.H):
                d.line([(0, y), (T.W, y)], fill=tuple(round(a + (b - a) * y / T.H) for a, b in zip(T.TOP, T.LOW)))
            a, b = (names[after], names[before]) if he else (names[before], names[after])
            put(im, a, 330)
            put(im, b, 950)
            x0 = logo_on.thumbnail(im)
            if he:
                f = H.font(76)
                wide = f.getlength(hlabel, direction="rtl") + 70
                right = T.W - 52
                T.shape(im, "rounded_rectangle", T.ORANGE, (right - wide, 34), (right, 146), radius=168)
                d.text((right - wide / 2, 90), hlabel, font=f, fill=T.WHITE, anchor="mm", direction="rtl")
                d.text((right - wide - 36, 90), "פולאריס קיוב", font=H.fitted("פולאריס קיוב", 76, right - wide - 36 - x0), fill=T.WHITE, anchor="rm", direction="rtl")
                d.text((right, 200), hwords, font=H.fitted(hwords, 84, T.W - 100), fill="#ffd54a", anchor="rm", direction="rtl")
                arrow = [(709, 472), (639, 472), (639, 434), (571, 492), (639, 550), (639, 512), (709, 512)]
            else:
                f = T.font(42, True)
                wide = f.getlength(label) + 70
                T.shape(im, "rounded_rectangle", T.ORANGE, (x0, 34), (x0 + wide, 146), radius=168)
                d.text((x0 + wide / 2, 90), label, font=f, fill=T.WHITE, anchor="mm")
                d.text((x0 + wide + 36, 90), "Polaris Cube", font=T.fitted("Polaris Cube", 42, T.W - x0 - wide - 86), fill=T.WHITE, anchor="lm")
                d.text((52, 200), words, font=T.fitted(words, 48, T.W - 100), fill="#ffd54a", anchor="lm")
                arrow = [(571, 472), (641, 472), (641, 434), (709, 492), (641, 550), (641, 512), (571, 512)]
            T.shape(im, "polygon", T.ORANGE, *arrow)
            im.save(os.path.join(out, file + ("-he" if he else "") + ".png"))
    print("made", 2 * len(THUMBS), "thumbnails")


if __name__ == "__main__":
    F.P.check()
    thumbs(*sys.argv[2:]) if sys.argv[1] == "thumbs" else texts(sys.argv[1], "--no-sound" not in sys.argv)
