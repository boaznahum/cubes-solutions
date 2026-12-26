"""Six photos as different phones would give them to the app: is the cube still read?   python3 test/as_phone.py OUT TRUTH.json PHOTO1 .. PHOTO6      then   node test/photo_sets.cjs OUT live
Makes OUT/real/VARIANT/1..6.jpg with TRUTH.json beside them. Take the photos as they came from the phone: an iPhone's photo has a colour profile (Display P3), and the browser changes the colours by it.
A photo saved again without the profile shows the app other, paler colours. For the six photos of issue 134 all these ways are read right (3x3 app 1.6, 2026-12-26)."""
import io, os, shutil, sys  # noqa: E401
from PIL import Image, ImageCms, ImageOps


def plain(im):          # turned upright, the profile kept beside it
    return ImageOps.exif_transpose(im).convert("RGB"), im.info.get("icc_profile")


def srgb(im, icc):      # as iOS or Android does it when it makes another file for the web: the colours are changed, the profile is gone
    return ImageCms.profileToProfile(im, ImageCms.ImageCmsProfile(io.BytesIO(icc)), ImageCms.createProfile("sRGB")) if icc else im


def small(im, side):
    k = side / max(im.size)
    return im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)


VARIANTS = {"no profile": lambda im, icc: (im, None, 90), "changed to sRGB": lambda im, icc: (srgb(im, icc), None, 90), "large, 4032": lambda im, icc: (small(im, 4032), icc, 90), "small, 1280": lambda im, icc: (small(im, 1280), icc, 80),
            "very small, 640": lambda im, icc: (small(im, 640), icc, 70), "WhatsApp, 1600 sRGB": lambda im, icc: (small(srgb(im, icc), 1600), None, 60)}
OTHER = {n: (lambda im, icc, m=m, g=g: (Image.merge("RGB", [c.point([min(255, round(255 * (min(1, v / 255 * k)) ** g)) for v in range(256)]) for c, k in zip(small(im, 1600).split(), m)]), icc, 90))
         for n, m, g in (("other light, warm", (1.12, 1, .78), 1), ("other light, cold", (.86, 1, 1.12), 1), ("other light, dark", (.55, .55, .55), 1), ("other light, bright", (1.3, 1.3, 1.3), 1), ("other light, flat", (1, 1, 1), .75))}      # as in photos.py

if __name__ == "__main__":
    out, truth, photos = sys.argv[1], sys.argv[2], sys.argv[3:9]

    def folder(name):
        d = os.path.join(out, "real", name)
        os.makedirs(d, exist_ok=True)
        shutil.copy(truth, os.path.join(d, "truth.json"))
        return d
    for name, order in {"as sent": range(6), "as sent, other order": (5, 2, 0, 3, 1, 4)}.items():
        d = folder(name)
        for n, k in enumerate(order, 1):
            shutil.copy(photos[k], f"{d}/{n}.jpg")
    for name, f in {**VARIANTS, **OTHER}.items():
        d = folder(name)
        for n, p in enumerate(photos, 1):
            im, icc, q = f(*plain(Image.open(p)))
            im.save(f"{d}/{n}.jpg", quality=q, **({"icc_profile": icc} if icc else {}))
