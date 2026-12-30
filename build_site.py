import base64
import hashlib
import io
import os
from PIL import Image, ImageFilter

IMG_DIR = "/home/antigravity/roots-cheer/images"
# WEB mode (ROOTS_WEB=1): build for GitHub Pages into docs/ with separate
# high-resolution JPEG files instead of small embedded data URIs.
WEB_MODE = os.environ.get("ROOTS_WEB") == "1"
OUT_DIR = "/home/antigravity/roots-cheer/docs" if WEB_MODE else "/home/antigravity/roots-cheer"
IG_URL = "https://www.instagram.com/roots_dance/"
TRANSPARENT_1PX = "data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7"

# Sizes used in WEB mode (sharp on high-DPI phones), keyed by role prefix.
WEB_SIZES = {"slide": (1200, 88), "koyori_main": (1000, 90), "koyori_avatar": (240, 88),
             "card": (1000, 86), "thumb": (1000, 88), "col": (900, 86), "bg": (1400, 74)}
_WEB_KEY = [None]

def b64_jpeg(filename, max_w, quality, blur_radius=0):
    path = os.path.join(IMG_DIR, filename)
    key = _WEB_KEY[0]
    if WEB_MODE:
        role = next((r for r in WEB_SIZES if key.startswith(r)), None)
        max_w, quality = WEB_SIZES[role]
        blur_radius = 0  # CSS already softens backgrounds; keep the file crisp
    with Image.open(path) as im:
        im = im.convert("RGB")
        if im.width > max_w:
            new_h = max(1, round(im.height * (max_w / im.width)))
            im = im.resize((max_w, new_h), Image.Resampling.LANCZOS)
        if blur_radius > 0:
            im = im.filter(ImageFilter.GaussianBlur(radius=blur_radius))
        if WEB_MODE:
            os.makedirs(os.path.join(OUT_DIR, "img"), exist_ok=True)
            out_path = os.path.join(OUT_DIR, "img", key + ".jpg")
            im.save(out_path, format="JPEG",
                    quality=quality, optimize=True, progressive=True, subsampling=0)
            with open(out_path, "rb") as f:
                ver = hashlib.sha1(f.read()).hexdigest()[:8]
            return f"img/{key}.jpg?v={ver}"
        buf = io.BytesIO()
        im.save(buf, format="JPEG", quality=quality, optimize=True, progressive=True)
        return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode("ascii")

def _img(key, *args, **kw):
    _WEB_KEY[0] = key
    return b64_jpeg(*args, **kw)

IMG = {
    # Crisp foreground Hero slider photos
    "slide_sakura": _img("slide_sakura", "real_sakura.jpg", 460, 56),
    "slide_stage": _img("slide_stage", "real_stage.jpg", 460, 56),
    "slide_plaza": _img("slide_plaza", "real_plaza.jpg", 440, 50),
    # Coach koyori main portrait & small circular avatar
    "koyori_main": _img("koyori_main", "koyori_profile.jpg", 360, 66),
    "koyori_avatar": _img("koyori_avatar", "koyori_profile.jpg", 88, 62),
    # Foreground feature cards (4 Reasons & Trial Guide)
    "card_lesson": _img("card_lesson", "lesson.jpg", 350, 52),
    "card_circle": _img("card_circle", "circle.jpg", 350, 52),
    "card_sakura": _img("card_sakura", "real_sakura.jpg", 350, 52),
    "card_arrival": _img("card_arrival", "arrival.jpg", 350, 50),
    "card_trial": _img("card_trial", "trial.jpg", 350, 52),
    # Gallery & Column thumbnails
    "thumb_sakura": _img("thumb_sakura", "real_sakura.jpg", 330, 50),
    "thumb_stage": _img("thumb_stage", "real_stage.jpg", 330, 50),
    "thumb_plaza": _img("thumb_plaza", "real_plaza.jpg", 320, 46),
    "thumb_yanaka": _img("thumb_yanaka", "real_yanaka.jpg", 330, 52),
    "col_lesson": _img("col_lesson", "lesson.jpg", 300, 48),
    "col_circle": _img("col_circle", "circle.jpg", 300, 48),
    "col_trial": _img("col_trial", "trial.jpg", 300, 48),
    "col_sakura": _img("col_sakura", "real_sakura.jpg", 300, 48),
    # Veiled / blurred section & header backgrounds (sit under 82-91% color overlay)
    "bg_stage": _img("bg_stage", "real_stage.jpg", 200, 38, blur_radius=1.6),
    "bg_sakura": _img("bg_sakura", "real_sakura.jpg", 200, 38, blur_radius=1.6),
    "bg_studio": _img("bg_studio", "studiobg.jpg", 180, 36, blur_radius=1.6),
    "bg_lesson": _img("bg_lesson", "lesson.jpg", 180, 36, blur_radius=1.4),
    "bg_hero": _img("bg_hero", "hero.jpg", 180, 36, blur_radius=1.4),
}

IG_ICON_SVG = """<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="2" y="2" width="20" height="20" rx="5" ry="5"></rect><path d="M16 11.37A4 4 0 1 1 12.63 8 4 4 0 0 1 16 11.37z"></path><line x1="17.5" y1="6.5" x2="17.51" y2="6.5"></line></svg>"""

SHARED_CSS = r"""
    :root {
      --pink-700: #9C1B49;
      --pink-600: #C2255C;
      --pink-500: #E03673;
      --pink-400: #F06595;
      --pink-100: #FFE4EE;
      --pink-50: #FFF5F8;
      --yellow-600: #D97706;
      --yellow-500: #F5B82E;
      --yellow-400: #FFD43B;
      --yellow-200: #FDE68A;
      --yellow-100: #FEF3C7;
      --yellow-50: #FFFBEB;
      --ink-900: #241B25;
      --ink-700: #4A3E4C;
      --ink-500: #756778;
      --line: #EFE1E8;
      --bg-white: #FFFFFF;
      --bg-warm: #FFFDFB;
      --radius-xl: 28px;
      --radius-lg: 22px;
      --radius-md: 15px;
      --shadow-sm: 0 6px 20px rgba(36, 27, 37, 0.06);
      --shadow-md: 0 16px 38px rgba(194, 37, 92, 0.11);
      --shadow-lg: 0 24px 56px rgba(24, 14, 23, 0.24);
      --max-w: 1120px;
    }

    *, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }
    html { scroll-behavior: smooth; font-size: 16px; }
    body {
      font-family: "Noto Sans JP", "Hiragino Kaku Gothic ProN", "Yu Gothic", sans-serif;
      color: var(--ink-900);
      background: var(--bg-warm);
      line-height: 1.85;
      -webkit-font-smoothing: antialiased;
      font-kerning: normal;
      line-break: strict;
      word-break: auto-phrase;
      overflow-wrap: anywhere;
      overflow-x: hidden;
    }
    h1, h2, h3, h4, .font-round {
      font-family: "Zen Maru Gothic", "Noto Sans JP", sans-serif;
      letter-spacing: 0.02em;
      text-wrap: balance;
    }
    p, li, td, dd {
      text-wrap: pretty;
    }
    /* Atomic compound-word protection (short words <= 8 chars only!) */
    .nw { white-space: nowrap; }
    .ib { display: inline-block; }
    .pc-br { display: inline; }
    .sp-br { display: none; }

    .font-en { font-family: "Plus Jakarta Sans", "Zen Maru Gothic", sans-serif; }
    a { color: inherit; text-decoration: none; }
    img, svg { display: block; max-width: 100%; }
    button { font-family: inherit; }

    .container {
      width: 100%;
      max-width: var(--max-w);
      margin: 0 auto;
      padding: 0 24px;
      position: relative;
      z-index: 2;
    }

    /* Background Photo Layer System */
    .has-bg-photo {
      position: relative;
      overflow: hidden;
    }
    .sec-bg-img {
      position: absolute;
      inset: 0;
      width: 100%;
      height: 100%;
      object-fit: cover;
      z-index: 0;
      pointer-events: none;
      transition: opacity 0.6s ease;
    }
    .sec-bg-veil {
      position: absolute;
      inset: 0;
      z-index: 1;
      pointer-events: none;
    }

    /* Top Announcement Bar */
    .top-bar {
      background: linear-gradient(90deg, #2C1526 0%, var(--pink-600) 50%, #D9487D 100%);
      color: #FFFFFF;
      font-size: 0.79rem;
      font-weight: 700;
      text-align: center;
      padding: 9px 14px;
      letter-spacing: 0.02em;
      line-height: 1.55;
    }
    .top-pill {
      display: inline-block;
      background: var(--yellow-400);
      color: var(--ink-900);
      font-size: 0.69rem;
      font-weight: 800;
      padding: 2px 9px;
      border-radius: 999px;
      margin-right: 6px;
      vertical-align: middle;
    }

    /* Sticky Glass Header */
    .site-header {
      position: sticky;
      top: 0;
      z-index: 120;
      background: rgba(255, 255, 255, 0.93);
      backdrop-filter: blur(14px);
      -webkit-backdrop-filter: blur(14px);
      border-bottom: 1px solid rgba(239, 225, 232, 0.9);
      box-shadow: 0 4px 20px rgba(36, 27, 37, 0.04);
    }
    .header-inner {
      display: flex;
      align-items: center;
      justify-content: space-between;
      height: 74px;
      gap: 14px;
    }
    .brand {
      display: flex;
      align-items: center;
      gap: 11px;
      flex-shrink: 0;
    }
    .brand-mark {
      width: 42px;
      height: 42px;
      border-radius: 13px;
      background: linear-gradient(135deg, var(--pink-500), var(--yellow-500));
      display: flex;
      align-items: center;
      justify-content: center;
      box-shadow: 0 6px 16px rgba(224, 54, 115, 0.28);
    }
    .brand-text { display: flex; flex-direction: column; line-height: 1.15; }
    .brand-name {
      font-family: "Plus Jakarta Sans", "Zen Maru Gothic", sans-serif;
      font-weight: 800;
      font-size: 1.36rem;
      color: var(--ink-900);
      letter-spacing: 0.08em;
    }
    .brand-sub {
      font-size: 0.67rem;
      font-weight: 700;
      color: var(--pink-600);
      letter-spacing: 0.06em;
    }

    .nav-links {
      display: flex;
      align-items: center;
      gap: 18px;
      list-style: none;
    }
    .nav-links a {
      font-size: 0.86rem;
      font-weight: 700;
      color: var(--ink-700);
      position: relative;
      padding: 4px 0;
      transition: color 0.2s ease;
      white-space: nowrap;
    }
    .nav-links a:hover { color: var(--pink-500); }
    .nav-links a::after {
      content: "";
      position: absolute;
      left: 0;
      bottom: -2px;
      width: 0;
      height: 2px;
      background: var(--pink-500);
      transition: width 0.2s ease;
    }
    .nav-links a:hover::after { width: 100%; }

    .header-actions {
      display: flex;
      align-items: center;
      gap: 10px;
      flex-shrink: 0;
    }
    .header-ig-link {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      padding: 9px 14px;
      border-radius: 999px;
      border: 1.5px solid var(--pink-100);
      background: var(--pink-50);
      color: var(--pink-600);
      font-family: "Plus Jakarta Sans", "Noto Sans JP", sans-serif;
      font-size: 0.8rem;
      font-weight: 800;
      transition: transform 0.2s ease, background-color 0.2s ease;
      white-space: nowrap;
    }
    .header-ig-link:hover {
      transform: translateY(-2px);
      background: var(--pink-100);
    }

    /* Buttons */
    .btn {
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 8px;
      font-family: "Zen Maru Gothic", "Noto Sans JP", sans-serif;
      font-weight: 900;
      border-radius: 999px;
      border: none;
      cursor: pointer;
      transition: transform 0.22s ease, box-shadow 0.22s ease, background-color 0.22s ease;
      text-align: center;
      line-height: 1.35;
      white-space: nowrap;
    }
    .btn:hover { transform: translateY(-2px); }
    .btn-primary {
      background: linear-gradient(135deg, var(--pink-500), var(--pink-600));
      color: #FFFFFF;
      padding: 15px 30px;
      font-size: 0.96rem;
      box-shadow: 0 10px 26px rgba(224, 54, 115, 0.34);
    }
    .btn-primary:hover {
      box-shadow: 0 14px 32px rgba(224, 54, 115, 0.45);
    }
    .btn-ig {
      background: linear-gradient(135deg, #F58529 0%, #DD2A7B 52%, #8134AF 100%);
      color: #FFFFFF;
      padding: 14px 26px;
      font-size: 0.94rem;
      box-shadow: 0 10px 26px rgba(221, 42, 123, 0.30);
    }
    .btn-ig:hover {
      box-shadow: 0 14px 32px rgba(221, 42, 123, 0.42);
    }
    .btn-yellow {
      background: linear-gradient(135deg, #FFE066, var(--yellow-400));
      color: var(--ink-900);
      padding: 15px 30px;
      font-size: 0.96rem;
      box-shadow: 0 10px 26px rgba(245, 184, 46, 0.35);
    }
    .btn-yellow:hover { background: #FCC419; }
    .btn-glass-light {
      background: rgba(255, 255, 255, 0.16);
      backdrop-filter: blur(10px);
      -webkit-backdrop-filter: blur(10px);
      color: #FFFFFF;
      border: 1.5px solid rgba(255, 255, 255, 0.55);
      padding: 14px 24px;
      font-size: 0.92rem;
    }
    .btn-glass-light:hover { background: rgba(255, 255, 255, 0.26); }
    .btn-outline {
      background: #FFFFFF;
      color: var(--pink-600);
      border: 1.5px solid var(--pink-400);
      padding: 13px 24px;
      font-size: 0.92rem;
    }
    .btn-outline:hover { background: var(--pink-50); }
    .header-cta { padding: 10px 20px; font-size: 0.84rem; }

    .menu-toggle {
      display: none;
      width: 44px;
      height: 44px;
      border-radius: 12px;
      border: 1px solid var(--line);
      background: #FFFFFF;
      color: var(--ink-900);
      align-items: center;
      justify-content: center;
      cursor: pointer;
    }
    .mobile-drawer {
      display: none;
      background: #FFFFFF;
      border-top: 1px solid var(--line);
      padding: 16px 22px 24px;
      box-shadow: 0 16px 32px rgba(36, 27, 37, 0.1);
    }
    .mobile-drawer.open { display: block; }
    .mobile-drawer ul { list-style: none; margin-bottom: 16px; }
    .mobile-drawer li a {
      display: block;
      padding: 11px 4px;
      font-weight: 700;
      font-size: 0.95rem;
      border-bottom: 1px solid var(--line);
    }

    /* =========================================================
       REAL RECITAL PHOTO-BACKGROUND HERO + CLEAN UNOBSTRUCTED SLIDER
       ========================================================= */
    .hero {
      padding: 68px 0 80px;
      color: #FFFFFF;
    }
    .hero .sec-bg-img {
      object-position: center 35%;
      filter: blur(2.5px);
      transform: scale(1.05);
    }
    .hero .sec-bg-veil {
      background:
        radial-gradient(circle at 80% 24%, rgba(255, 212, 59, 0.22) 0%, transparent 45%),
        linear-gradient(100deg, rgba(24, 11, 22, 0.90) 0%, rgba(56, 17, 43, 0.82) 48%, rgba(146, 24, 68, 0.56) 100%);
    }
    .hero-grid {
      display: grid;
      grid-template-columns: 1.02fr 0.98fr;
      align-items: center;
      gap: 42px;
    }
    .hero-eyebrow {
      display: inline-flex;
      align-items: center;
      gap: 9px;
      background: rgba(255, 212, 59, 0.96);
      color: var(--ink-900);
      font-size: 0.8rem;
      font-weight: 800;
      padding: 7px 16px;
      border-radius: 999px;
      margin-bottom: 20px;
      letter-spacing: 0.03em;
      line-height: 1.45;
      box-shadow: 0 6px 18px rgba(0, 0, 0, 0.2);
    }
    .hero-eyebrow::before {
      content: "";
      width: 8px;
      height: 8px;
      border-radius: 50%;
      background: var(--pink-600);
      flex-shrink: 0;
    }
    .eyebrow-sep { margin: 0 4px; opacity: 0.55; }
    .hero h1 {
      font-size: clamp(1.88rem, 3.25vw, 2.62rem);
      font-weight: 900;
      line-height: 1.35;
      color: #FFFFFF;
      margin-bottom: 20px;
      text-shadow: 0 4px 22px rgba(20, 8, 18, 0.38);
    }
    .hero h1 .yellow { color: var(--yellow-400); }
    .hero h1 .pink-underline {
      background: linear-gradient(transparent 65%, rgba(240, 101, 149, 0.88) 65%);
      padding: 0 4px;
    }
    .hero-lead {
      font-size: 0.96rem;
      color: rgba(255, 248, 251, 0.95);
      margin-bottom: 26px;
      line-height: 1.9;
    }
    .hero-lead strong {
      color: var(--yellow-400);
      font-weight: 800;
    }
    .hero-metrics {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 12px;
      margin-bottom: 28px;
    }
    .hero-metric {
      background: rgba(255, 255, 255, 0.14);
      backdrop-filter: blur(12px);
      -webkit-backdrop-filter: blur(12px);
      border: 1px solid rgba(255, 255, 255, 0.30);
      border-top: 3px solid var(--yellow-400);
      border-radius: var(--radius-md);
      padding: 13px 10px;
      text-align: center;
      box-shadow: 0 10px 24px rgba(15, 6, 14, 0.2);
    }
    .hero-metric:nth-child(2) { border-top-color: #FF85AD; }
    .hero-metric small {
      display: block;
      font-size: 0.72rem;
      font-weight: 700;
      color: rgba(255, 245, 249, 0.88);
      margin-bottom: 2px;
    }
    .hero-metric strong {
      font-family: "Zen Maru Gothic", sans-serif;
      font-size: 1.08rem;
      font-weight: 900;
      color: var(--yellow-400);
      white-space: nowrap;
    }
    .hero-actions {
      display: flex;
      flex-wrap: wrap;
      gap: 12px;
    }

    /* Hero Photo Frame — ZERO text inside the photo! */
    .hero-photo-frame {
      display: flex;
      flex-direction: column;
      gap: 12px;
    }
    .hero-photo-card {
      border-radius: var(--radius-xl);
      overflow: hidden;
      box-shadow: 0 26px 60px rgba(14, 5, 13, 0.50);
      border: 4px solid rgba(255, 255, 255, 0.92);
      aspect-ratio: 4 / 3;
      position: relative;
      background: #2A1524;
    }
    .hero-slide-img {
      position: absolute;
      inset: 0;
      width: 100%;
      height: 100%;
      object-fit: cover;
      opacity: 0;
      transition: opacity 0.65s ease, transform 0.65s ease;
      transform: scale(1.02);
    }
    .hero-slide-img.active {
      opacity: 1;
      transform: scale(1);
    }
    /* Minimalist dots placed OUTSIDE below the photo so nothing covers faces */
    .hero-slide-dots {
      display: flex;
      justify-content: center;
      gap: 8px;
    }
    .hero-dot {
      width: 22px;
      height: 6px;
      border-radius: 999px;
      border: none;
      background: rgba(255, 255, 255, 0.36);
      cursor: pointer;
      transition: background-color 0.25s ease, width 0.25s ease;
    }
    .hero-dot.active {
      background: var(--yellow-400);
      width: 34px;
    }

    .hero-float-badge {
      background: rgba(255, 255, 255, 0.96);
      backdrop-filter: blur(12px);
      -webkit-backdrop-filter: blur(12px);
      border: 1px solid rgba(255, 228, 238, 0.95);
      border-radius: 18px;
      padding: 12px 16px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
      box-shadow: 0 16px 36px rgba(24, 12, 22, 0.24);
      color: var(--ink-900);
    }
    .hero-float-left {
      display: flex;
      align-items: center;
      gap: 11px;
    }
    .hero-float-avatar {
      width: 44px;
      height: 44px;
      border-radius: 50%;
      object-fit: cover;
      object-position: center top;
      border: 2.5px solid var(--pink-500);
      flex-shrink: 0;
    }
    .hero-float-left p {
      font-size: 0.77rem;
      line-height: 1.45;
      color: var(--ink-700);
    }
    .hero-float-left strong {
      display: block;
      font-size: 0.85rem;
      color: var(--ink-900);
    }
    .hero-ig-chip {
      display: inline-flex;
      align-items: center;
      gap: 5px;
      background: linear-gradient(135deg, #F58529 0%, #DD2A7B 55%, #8134AF 100%);
      color: #FFFFFF;
      font-family: "Plus Jakarta Sans", "Noto Sans JP", sans-serif;
      font-size: 0.73rem;
      font-weight: 800;
      padding: 6px 12px;
      border-radius: 999px;
      white-space: nowrap;
      box-shadow: 0 4px 12px rgba(221, 42, 123, 0.26);
      transition: transform 0.2s ease;
    }
    .hero-ig-chip:hover { transform: translateY(-1px); }

    /* Section Commons */
    section { padding: 88px 0; }
    .bg-white { background: #FFFFFF; }
    .bg-soft-pink { background: linear-gradient(180deg, #FFF5F8 0%, #FFFBFD 100%); }
    .bg-soft-yellow { background: linear-gradient(180deg, #FFFBEB 0%, #FFFDF7 100%); }

    .section-head {
      text-align: center;
      max-width: 760px;
      margin: 0 auto 52px;
    }
    .section-kicker {
      display: inline-block;
      font-family: "Plus Jakarta Sans", sans-serif;
      font-size: 0.76rem;
      font-weight: 800;
      letter-spacing: 0.2em;
      color: var(--pink-500);
      text-transform: uppercase;
      background: var(--pink-50);
      border: 1px solid var(--pink-100);
      padding: 4px 14px;
      border-radius: 999px;
      margin-bottom: 12px;
    }
    .section-head.on-dark .section-kicker {
      background: rgba(255, 212, 59, 0.2);
      border-color: rgba(255, 212, 59, 0.45);
      color: var(--yellow-400);
    }
    .section-head h2 {
      font-size: clamp(1.52rem, 3.1vw, 2.25rem);
      font-weight: 900;
      color: var(--ink-900);
      line-height: 1.4;
      margin-bottom: 14px;
    }
    .section-head.on-dark h2 {
      color: #FFFFFF;
      text-shadow: 0 4px 18px rgba(0, 0, 0, 0.3);
    }
    .section-head p {
      font-size: 0.95rem;
      color: var(--ink-700);
      line-height: 1.9;
    }
    .section-head.on-dark p {
      color: rgba(255, 248, 251, 0.92);
    }

    /* 4 REASONS */
    .reasons-grid {
      display: grid;
      grid-template-columns: repeat(2, 1fr);
      gap: 28px;
    }
    .reason-card {
      background: #FFFFFF;
      border: 1px solid var(--line);
      border-radius: var(--radius-lg);
      overflow: hidden;
      box-shadow: var(--shadow-sm);
      display: flex;
      flex-direction: column;
      transition: transform 0.28s ease, box-shadow 0.28s ease;
    }
    .reason-card:hover {
      transform: translateY(-5px);
      box-shadow: var(--shadow-md);
    }
    .reason-photo {
      position: relative;
      width: 100%;
      aspect-ratio: 16 / 9.8;
      overflow: hidden;
      background: var(--pink-50);
    }
    .reason-photo img {
      width: 100%;
      height: 100%;
      object-fit: cover;
      transition: transform 0.45s ease;
    }
    .reason-card:hover .reason-photo img { transform: scale(1.04); }
    .reason-photo::after {
      content: "";
      position: absolute;
      inset: 0;
      background: linear-gradient(180deg, rgba(24, 14, 22, 0.04) 55%, rgba(24, 14, 22, 0.38) 100%);
      pointer-events: none;
    }
    .reason-num {
      position: absolute;
      top: 14px;
      left: 14px;
      z-index: 2;
      font-family: "Plus Jakarta Sans", sans-serif;
      font-size: 0.75rem;
      font-weight: 800;
      letter-spacing: 0.12em;
      color: #FFFFFF;
      background: linear-gradient(135deg, var(--pink-500), var(--pink-600));
      padding: 5px 13px;
      border-radius: 999px;
      box-shadow: 0 6px 16px rgba(0, 0, 0, 0.2);
    }
    .reason-card:nth-child(even) .reason-num {
      background: linear-gradient(135deg, #FFD43B, #F59E0B);
      color: var(--ink-900);
    }
    .reason-body {
      padding: 24px 26px 28px;
      flex: 1;
      display: flex;
      flex-direction: column;
    }
    .reason-body h3 {
      font-size: 1.18rem;
      font-weight: 900;
      line-height: 1.46;
      margin-bottom: 12px;
      color: var(--ink-900);
    }
    .reason-body p {
      font-size: 0.92rem;
      color: var(--ink-700);
      line-height: 1.88;
    }

    /* SUPERVISOR KOYORI */
    .coach-section .sec-bg-img {
      object-position: center center;
      filter: blur(2px);
      transform: scale(1.04);
    }
    .coach-section .sec-bg-veil {
      background: linear-gradient(135deg, rgba(255, 243, 248, 0.91) 0%, rgba(255, 250, 240, 0.89) 100%);
    }
    .coach-panel {
      background: rgba(255, 255, 255, 0.95);
      backdrop-filter: blur(12px);
      -webkit-backdrop-filter: blur(12px);
      border-radius: var(--radius-xl);
      padding: 44px 42px;
      box-shadow: 0 20px 50px rgba(194, 37, 92, 0.12);
      border: 1px solid rgba(255, 255, 255, 0.95);
      display: grid;
      grid-template-columns: 310px 1fr;
      gap: 44px;
      align-items: center;
    }
    .coach-photo-wrap { position: relative; }
    .coach-photo-wrap::before {
      content: "";
      position: absolute;
      inset: -10px -10px 10px 10px;
      border-radius: 26px;
      background: linear-gradient(135deg, var(--pink-100), var(--yellow-200));
      z-index: 0;
    }
    .coach-photo-box {
      position: relative;
      z-index: 1;
      border-radius: 22px;
      overflow: hidden;
      aspect-ratio: 4 / 5;
      box-shadow: var(--shadow-md);
      border: 4px solid #FFFFFF;
      background: var(--pink-50);
    }
    .coach-photo-box img {
      width: 100%;
      height: 100%;
      object-fit: cover;
      object-position: center top;
    }
    .coach-photo-caption {
      position: absolute;
      z-index: 2;
      bottom: 14px;
      left: 14px;
      right: 14px;
      background: rgba(36, 27, 37, 0.82);
      backdrop-filter: blur(8px);
      color: #FFFFFF;
      padding: 9px 15px;
      border-radius: 12px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      font-size: 0.78rem;
      font-weight: 700;
    }
    .coach-photo-caption span:last-child {
      color: var(--yellow-400);
      font-family: "Plus Jakarta Sans", sans-serif;
      font-weight: 800;
      font-size: 0.9rem;
    }
    .coach-role-pill {
      display: inline-block;
      background: var(--yellow-400);
      color: var(--ink-900);
      font-size: 0.78rem;
      font-weight: 800;
      padding: 5px 14px;
      border-radius: 999px;
      margin-bottom: 12px;
    }
    .coach-title-row {
      display: flex;
      align-items: baseline;
      gap: 14px;
      margin-bottom: 18px;
      flex-wrap: wrap;
    }
    .coach-name {
      font-family: "Plus Jakarta Sans", "Zen Maru Gothic", sans-serif;
      font-size: 2.1rem;
      font-weight: 800;
      color: var(--pink-600);
      line-height: 1.1;
    }
    .coach-sub { font-size: 0.86rem; font-weight: 700; color: var(--ink-500); }
    .career-box {
      background: linear-gradient(90deg, var(--pink-50), #FFFDF9);
      border-left: 4px solid var(--pink-500);
      border-radius: 0 14px 14px 0;
      padding: 16px 20px;
      margin-bottom: 20px;
      list-style: none;
      display: flex;
      flex-direction: column;
      gap: 8px;
    }
    .career-box li {
      display: flex;
      align-items: flex-start;
      gap: 10px;
      font-size: 0.94rem;
      font-weight: 800;
      color: var(--ink-900);
      line-height: 1.55;
    }
    .career-box li svg { margin-top: 3px; }
    .coach-msg {
      font-size: 0.94rem;
      color: var(--ink-700);
      line-height: 1.92;
      margin-bottom: 14px;
    }
    .coach-quality-note {
      background: var(--yellow-50);
      border: 1px solid var(--yellow-200);
      border-radius: 14px;
      padding: 15px 18px;
      font-size: 0.87rem;
      color: var(--ink-700);
      margin-top: 18px;
      line-height: 1.78;
    }
    .coach-quality-note strong {
      color: var(--ink-900);
      display: block;
      margin-bottom: 4px;
    }

    /* Lesson Flow & Yearly Growth Steps */
    .flow-grid {
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 18px;
      margin-bottom: 48px;
    }
    .flow-card {
      background: #FFFFFF;
      border: 1px solid var(--line);
      border-top: 4px solid var(--pink-500);
      border-radius: var(--radius-md);
      padding: 24px 20px;
      box-shadow: var(--shadow-sm);
    }
    .flow-card:nth-child(even) { border-top-color: var(--yellow-500); }
    .flow-time {
      display: inline-block;
      font-family: "Plus Jakarta Sans", sans-serif;
      font-size: 0.74rem;
      font-weight: 800;
      background: var(--pink-50);
      color: var(--pink-600);
      padding: 3px 11px;
      border-radius: 999px;
      margin-bottom: 10px;
    }
    .flow-card:nth-child(even) .flow-time {
      background: var(--yellow-100);
      color: #9A5500;
    }
    .flow-card h3 { font-size: 1.03rem; font-weight: 900; margin-bottom: 8px; }
    .flow-card p { font-size: 0.87rem; color: var(--ink-700); line-height: 1.78; }

    .roadmap-box {
      background: linear-gradient(135deg, #FFFBEB 0%, #FFF5F8 100%);
      border: 1px solid var(--yellow-200);
      border-radius: var(--radius-lg);
      padding: 30px 28px;
    }
    .roadmap-head {
      display: flex;
      align-items: center;
      justify-content: space-between;
      flex-wrap: wrap;
      gap: 8px;
      margin-bottom: 20px;
    }
    .roadmap-head h3 { font-size: 1.16rem; font-weight: 900; }
    .roadmap-head span { font-size: 0.83rem; font-weight: 700; color: var(--pink-600); }
    .roadmap-grid {
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 16px;
    }
    .season-card {
      background: #FFFFFF;
      border-radius: 15px;
      padding: 18px;
      box-shadow: var(--shadow-sm);
    }
    .season-tag {
      display: inline-block;
      font-size: 0.74rem;
      font-weight: 800;
      padding: 3px 11px;
      border-radius: 999px;
      margin-bottom: 8px;
      background: var(--pink-100);
      color: var(--pink-600);
    }
    .season-card:nth-child(2) .season-tag { background: var(--yellow-400); color: var(--ink-900); }
    .season-card:nth-child(3) .season-tag { background: #FFEDD5; color: #B45309; }
    .season-card:nth-child(4) .season-tag { background: #FCE7F3; color: var(--pink-600); }
    .season-card h4 { font-size: 0.96rem; font-weight: 900; margin-bottom: 6px; }
    .season-card p { font-size: 0.85rem; color: var(--ink-700); line-height: 1.75; }

    /* =========================================================
       POSITIVE STAGE OPPORTUNITY & GALLERY + INSTAGRAM
       ========================================================= */
    .stage-hero-sec {
      padding: 88px 0 84px;
      color: #FFFFFF;
    }
    .stage-hero-sec .sec-bg-img {
      object-position: center 22%;
    }
    .stage-hero-sec .sec-bg-veil {
      background: linear-gradient(95deg, rgba(24, 11, 22, 0.90) 0%, rgba(124, 20, 62, 0.78) 55%, rgba(24, 11, 22, 0.44) 100%);
    }
    .stage-glass-panel {
      max-width: 680px;
      background: rgba(30, 14, 26, 0.62);
      backdrop-filter: blur(14px);
      -webkit-backdrop-filter: blur(14px);
      border: 1px solid rgba(255, 255, 255, 0.28);
      border-radius: var(--radius-xl);
      padding: 40px 40px;
      box-shadow: var(--shadow-lg);
      margin-bottom: 38px;
    }
    .stage-pill {
      display: inline-block;
      background: var(--yellow-400);
      color: var(--ink-900);
      font-size: 0.76rem;
      font-weight: 800;
      padding: 5px 14px;
      border-radius: 999px;
      margin-bottom: 14px;
      letter-spacing: 0.06em;
    }
    .stage-glass-panel h2 {
      font-size: clamp(1.42rem, 2.5vw, 1.96rem);
      font-weight: 900;
      line-height: 1.44;
      margin-bottom: 16px;
      color: #FFFFFF;
    }
    .stage-glass-panel h2 .yellow { color: var(--yellow-400); }
    .stage-glass-panel p {
      font-size: 0.94rem;
      color: rgba(255, 247, 250, 0.95);
      margin-bottom: 22px;
      line-height: 1.9;
    }
    .festival-list {
      list-style: none;
      display: flex;
      flex-direction: column;
      gap: 10px;
      font-size: 0.9rem;
      font-weight: 700;
      color: #FFFFFF;
    }
    .festival-list li {
      display: flex;
      align-items: flex-start;
      gap: 10px;
      background: rgba(255, 255, 255, 0.11);
      padding: 11px 15px;
      border-radius: 12px;
      border: 1px solid rgba(255, 255, 255, 0.16);
      line-height: 1.65;
    }
    .festival-list li::before {
      content: "★";
      color: var(--yellow-400);
      flex-shrink: 0;
      margin-top: 1px;
    }

    /* 4 Real Photos Gallery + Instagram @roots_dance Card */
    .real-gallery-grid {
      display: grid;
      grid-template-columns: repeat(2, 1fr);
      gap: 20px;
      margin-bottom: 26px;
    }
    .real-gallery-card {
      background: rgba(255, 255, 255, 0.96);
      border-radius: 20px;
      overflow: hidden;
      border: 2px solid rgba(255, 255, 255, 0.92);
      box-shadow: 0 18px 40px rgba(14, 5, 13, 0.28);
      color: var(--ink-900);
    }
    .real-gallery-img {
      width: 100%;
      aspect-ratio: 4 / 3;
      overflow: hidden;
      background: var(--pink-50);
    }
    .real-gallery-img img {
      width: 100%;
      height: 100%;
      object-fit: cover;
      transition: transform 0.4s ease;
    }
    .real-gallery-card:hover .real-gallery-img img { transform: scale(1.04); }
    .real-gallery-caption {
      padding: 13px 16px 15px;
      font-size: 0.84rem;
      font-weight: 800;
      color: var(--ink-900);
      display: flex;
      align-items: center;
      gap: 8px;
      line-height: 1.45;
    }
    .real-gallery-caption span.dot {
      width: 8px;
      height: 8px;
      border-radius: 50%;
      background: var(--pink-500);
      flex-shrink: 0;
    }

    .ig-banner-card {
      background: rgba(255, 255, 255, 0.97);
      backdrop-filter: blur(12px);
      -webkit-backdrop-filter: blur(12px);
      border-radius: 22px;
      padding: 24px 30px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 24px;
      box-shadow: 0 18px 44px rgba(14, 5, 13, 0.26);
      color: var(--ink-900);
      border: 2px solid rgba(255, 228, 238, 0.95);
    }
    .ig-banner-left {
      display: flex;
      align-items: center;
      gap: 18px;
    }
    .ig-gradient-orb {
      width: 56px;
      height: 56px;
      border-radius: 16px;
      background: linear-gradient(135deg, #F58529 0%, #DD2A7B 52%, #8134AF 100%);
      color: #FFFFFF;
      display: flex;
      align-items: center;
      justify-content: center;
      flex-shrink: 0;
      box-shadow: 0 8px 20px rgba(221, 42, 123, 0.28);
    }
    .ig-banner-left h3 {
      font-size: 1.1rem;
      font-weight: 900;
      color: var(--ink-900);
      margin-bottom: 4px;
      line-height: 1.45;
    }
    .ig-handle-badge {
      display: inline-block;
      font-family: "Plus Jakarta Sans", sans-serif;
      font-size: 0.78rem;
      font-weight: 800;
      color: var(--pink-600);
      background: var(--pink-50);
      padding: 2px 10px;
      border-radius: 999px;
      margin-left: 6px;
      vertical-align: middle;
    }
    .ig-banner-left p {
      font-size: 0.87rem;
      color: var(--ink-700);
      line-height: 1.72;
    }

    /* =========================================================
       SCHOOLS GRID (WITH CAPACITY HIGHLIGHT)
       ========================================================= */
    .schools-grid {
      display: grid;
      grid-template-columns: repeat(2, 1fr);
      gap: 28px;
    }
    .school-card {
      background: #FFFFFF;
      border-radius: var(--radius-lg);
      overflow: hidden;
      box-shadow: var(--shadow-md);
      border: 1px solid var(--line);
      display: flex;
      flex-direction: column;
    }
    .school-head {
      position: relative;
      overflow: hidden;
      padding: 34px 26px 24px;
      color: #FFFFFF;
      display: flex;
      align-items: flex-end;
      justify-content: space-between;
      gap: 12px;
      min-height: 132px;
    }
    .school-head-img {
      position: absolute;
      inset: 0;
      width: 100%;
      height: 100%;
      object-fit: cover;
      object-position: center 30%;
      z-index: 0;
    }
    .school-head-veil {
      position: absolute;
      inset: 0;
      z-index: 1;
      background: linear-gradient(135deg, rgba(194, 37, 92, 0.86), rgba(224, 54, 115, 0.72));
    }
    .school-card.takenotsuka .school-head-veil {
      background: linear-gradient(135deg, rgba(180, 83, 9, 0.86), rgba(234, 138, 12, 0.74));
    }
    .school-head-title, .school-day-pill {
      position: relative;
      z-index: 2;
    }
    .school-head-title small {
      display: block;
      font-size: 0.75rem;
      font-weight: 700;
      opacity: 0.92;
      letter-spacing: 0.08em;
      margin-bottom: 2px;
    }
    .school-head h3 { font-size: 1.52rem; font-weight: 900; line-height: 1.2; }
    .school-day-pill {
      background: rgba(255, 255, 255, 0.94);
      color: var(--pink-600);
      padding: 6px 14px;
      border-radius: 999px;
      font-size: 0.8rem;
      font-weight: 800;
      white-space: nowrap;
      box-shadow: 0 4px 12px rgba(0, 0, 0, 0.14);
    }
    .school-card.takenotsuka .school-day-pill { color: #B45309; }
    .school-body {
      padding: 24px 26px 28px;
      display: flex;
      flex-direction: column;
      gap: 13px;
      flex: 1;
    }
    .info-row {
      display: grid;
      grid-template-columns: 82px 1fr;
      gap: 12px;
      font-size: 0.91rem;
      padding-bottom: 12px;
      border-bottom: 1px dashed var(--line);
    }
    .info-row:last-of-type { border-bottom: none; padding-bottom: 0; }
    .info-label { font-weight: 800; color: var(--pink-600); }
    .school-card.takenotsuka .info-label { color: #B45309; }
    .info-val { line-height: 1.7; }
    .info-val strong { font-weight: 800; color: var(--ink-900); }
    .capacity-badge {
      display: inline-block;
      background: var(--pink-50);
      color: var(--pink-600);
      border: 1px solid var(--pink-100);
      font-size: 0.77rem;
      font-weight: 800;
      padding: 2px 9px;
      border-radius: 999px;
      margin-left: 6px;
      vertical-align: middle;
    }
    .school-card.takenotsuka .capacity-badge {
      background: var(--yellow-100);
      color: #9A5500;
      border-color: var(--yellow-200);
    }
    .map-btn {
      margin-top: auto;
      padding-top: 8px;
      display: inline-flex;
      align-items: center;
      gap: 6px;
      font-size: 0.89rem;
      font-weight: 800;
      color: var(--pink-600);
    }
    .map-btn:hover { text-decoration: underline; }

    /* PRICING & PROMISES */
    .pricing-grid {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 22px;
      margin-bottom: 24px;
    }
    .price-card {
      background: #FFFFFF;
      border: 1.5px solid var(--line);
      border-radius: var(--radius-lg);
      padding: 30px 24px;
      text-align: center;
      box-shadow: var(--shadow-sm);
    }
    .price-card.featured {
      background: linear-gradient(180deg, var(--pink-50) 0%, #FFFFFF 100%);
      border: 2.5px solid var(--pink-500);
      box-shadow: var(--shadow-md);
      transform: translateY(-4px);
    }
    .price-badge {
      display: inline-block;
      background: var(--yellow-400);
      color: var(--ink-900);
      font-size: 0.76rem;
      font-weight: 800;
      padding: 4px 13px;
      border-radius: 999px;
      margin-bottom: 12px;
    }
    .price-name { font-size: 1.05rem; font-weight: 900; margin-bottom: 6px; }
    .price-strike {
      display: block;
      font-size: 0.84rem;
      color: var(--ink-500);
      text-decoration: line-through;
      font-weight: 700;
    }
    .price-num {
      font-family: "Plus Jakarta Sans", "Zen Maru Gothic", sans-serif;
      font-size: 2.4rem;
      font-weight: 800;
      color: var(--pink-600);
      line-height: 1.2;
    }
    .price-num small { font-size: 0.88rem; font-weight: 700; color: var(--ink-700); }
    .price-desc { font-size: 0.86rem; color: var(--ink-700); margin-top: 10px; line-height: 1.7; }

    .pompom-bar {
      background: var(--yellow-50);
      border: 1px solid var(--yellow-200);
      border-radius: var(--radius-md);
      padding: 20px 26px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      flex-wrap: wrap;
      gap: 14px;
      margin-bottom: 40px;
    }
    .pompom-bar strong { color: var(--ink-900); font-size: 0.98rem; display: block; margin-bottom: 2px; }
    .pompom-bar span { color: var(--ink-700); font-size: 0.88rem; }

    .promises-box {
      background: linear-gradient(135deg, var(--pink-50) 0%, #FFF9FB 100%);
      border: 1px solid var(--pink-100);
      border-radius: var(--radius-xl);
      padding: 36px 32px;
    }
    .promises-box h3 {
      text-align: center;
      font-size: 1.24rem;
      font-weight: 900;
      margin-bottom: 24px;
      color: var(--ink-900);
    }
    .promises-grid {
      display: flex;
      flex-wrap: wrap;
      justify-content: center;
      gap: 16px;
    }
    .promise-item {
      flex: 1 1 290px;
      max-width: 330px;
      background: #FFFFFF;
      border-radius: 16px;
      padding: 20px 20px;
      box-shadow: var(--shadow-sm);
      display: flex;
      align-items: flex-start;
      gap: 14px;
      text-align: left;
    }
    .promise-no {
      display: inline-flex;
      width: 32px;
      height: 32px;
      border-radius: 50%;
      background: linear-gradient(135deg, var(--pink-500), var(--pink-600));
      color: #FFFFFF;
      font-family: "Plus Jakarta Sans", sans-serif;
      font-size: 0.82rem;
      font-weight: 800;
      align-items: center;
      justify-content: center;
      flex-shrink: 0;
      margin-top: 2px;
    }
    .promise-item h4 { font-size: 0.98rem; font-weight: 900; margin-bottom: 4px; line-height: 1.35; }
    .promise-item p { font-size: 0.84rem; color: var(--ink-700); line-height: 1.68; }

    /* Trial Steps & What to Bring */
    .trial-guide-grid {
      display: grid;
      grid-template-columns: 0.95fr 1.05fr;
      gap: 40px;
      align-items: center;
    }
    .trial-photo-card {
      border-radius: var(--radius-xl);
      overflow: hidden;
      box-shadow: var(--shadow-md);
      border: 5px solid #FFFFFF;
      aspect-ratio: 4 / 3;
    }
    .trial-photo-card img { width: 100%; height: 100%; object-fit: cover; }

    .steps-list {
      display: flex;
      flex-direction: column;
      gap: 14px;
      margin-bottom: 22px;
    }
    .step-row {
      background: #FFFFFF;
      border: 1px solid var(--line);
      border-radius: var(--radius-md);
      padding: 18px 20px;
      display: flex;
      gap: 14px;
      align-items: flex-start;
      box-shadow: var(--shadow-sm);
    }
    .step-badge {
      background: var(--pink-500);
      color: #FFFFFF;
      font-family: "Plus Jakarta Sans", sans-serif;
      font-size: 0.75rem;
      font-weight: 800;
      padding: 4px 10px;
      border-radius: 8px;
      white-space: nowrap;
      margin-top: 2px;
    }
    .step-row h4 { font-size: 0.99rem; font-weight: 900; margin-bottom: 4px; line-height: 1.4; }
    .step-row p { font-size: 0.86rem; color: var(--ink-700); line-height: 1.72; }

    .bring-box {
      background: #FFFFFF;
      border: 1.5px dashed var(--yellow-500);
      border-radius: var(--radius-md);
      padding: 18px 20px;
    }
    .bring-box h4 { font-size: 0.93rem; font-weight: 900; color: var(--ink-900); margin-bottom: 10px; }
    .bring-tags { display: flex; flex-wrap: wrap; gap: 8px; }
    .bring-tag {
      background: var(--yellow-50);
      border: 1px solid var(--yellow-200);
      color: var(--ink-900);
      font-size: 0.82rem;
      font-weight: 700;
      padding: 5px 12px;
      border-radius: 999px;
    }

    /* Column Section */
    .column-filters {
      display: flex;
      justify-content: center;
      flex-wrap: wrap;
      gap: 8px;
      margin-bottom: 32px;
    }
    .filter-btn {
      background: #FFFFFF;
      border: 1.5px solid var(--line);
      color: var(--ink-700);
      font-size: 0.84rem;
      font-weight: 700;
      padding: 8px 18px;
      border-radius: 999px;
      cursor: pointer;
      transition: all 0.2s ease;
    }
    .filter-btn:hover, .filter-btn.active {
      background: var(--pink-500);
      border-color: var(--pink-500);
      color: #FFFFFF;
    }
    .column-grid {
      display: grid;
      grid-template-columns: repeat(2, 1fr);
      gap: 26px;
    }
    .column-card {
      background: #FFFFFF;
      border: 1px solid var(--line);
      border-radius: var(--radius-lg);
      overflow: hidden;
      box-shadow: var(--shadow-sm);
      display: flex;
      flex-direction: column;
      cursor: pointer;
      transition: transform 0.24s ease, box-shadow 0.24s ease;
    }
    .column-card:hover {
      transform: translateY(-4px);
      box-shadow: var(--shadow-md);
    }
    .column-card.hidden { display: none; }
    .column-thumb {
      position: relative;
      aspect-ratio: 16 / 9;
      overflow: hidden;
      background: var(--pink-50);
    }
    .column-thumb img {
      width: 100%;
      height: 100%;
      object-fit: cover;
      transition: transform 0.4s ease;
    }
    .column-card:hover .column-thumb img { transform: scale(1.04); }
    .column-cat {
      position: absolute;
      top: 12px;
      left: 12px;
      background: rgba(255, 255, 255, 0.95);
      color: var(--pink-600);
      font-size: 0.74rem;
      font-weight: 800;
      padding: 4px 12px;
      border-radius: 999px;
    }
    .column-body {
      padding: 22px 24px 26px;
      display: flex;
      flex-direction: column;
      flex: 1;
    }
    .column-meta {
      font-size: 0.76rem;
      color: var(--ink-500);
      font-weight: 700;
      margin-bottom: 8px;
      display: flex;
      gap: 12px;
    }
    .column-body h3 {
      font-size: 1.07rem;
      font-weight: 900;
      line-height: 1.48;
      margin-bottom: 10px;
      color: var(--ink-900);
    }
    .column-body p {
      font-size: 0.88rem;
      color: var(--ink-700);
      margin-bottom: 16px;
      line-height: 1.8;
      flex: 1;
    }
    .column-read-more {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      font-size: 0.86rem;
      font-weight: 800;
      color: var(--pink-600);
    }

    /* Full Article Reader Modal */
    .article-modal-backdrop {
      position: fixed;
      inset: 0;
      background: rgba(28, 18, 26, 0.68);
      backdrop-filter: blur(5px);
      z-index: 300;
      display: none;
      align-items: flex-start;
      justify-content: center;
      padding: 28px 16px;
      overflow-y: auto;
    }
    .article-modal-backdrop.open { display: flex; }
    .article-modal {
      background: #FFFFFF;
      width: 100%;
      max-width: 780px;
      border-radius: var(--radius-xl);
      overflow: hidden;
      box-shadow: 0 24px 60px rgba(0, 0, 0, 0.28);
      margin: auto 0;
    }
    .article-modal-top {
      position: sticky;
      top: 0;
      background: rgba(255, 255, 255, 0.96);
      border-bottom: 1px solid var(--line);
      padding: 14px 22px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      z-index: 10;
    }
    .article-modal-close {
      background: var(--pink-50);
      color: var(--pink-600);
      border: none;
      font-weight: 800;
      font-size: 0.86rem;
      padding: 7px 14px;
      border-radius: 999px;
      cursor: pointer;
    }
    .article-hero-img { width: 100%; aspect-ratio: 16 / 9; object-fit: cover; }
    .article-content { padding: 30px 32px 38px; }
    .article-content .article-tag {
      display: inline-block;
      background: var(--yellow-100);
      color: #9A5500;
      font-size: 0.76rem;
      font-weight: 800;
      padding: 4px 12px;
      border-radius: 999px;
      margin-bottom: 12px;
    }
    .article-content h2 {
      font-size: clamp(1.28rem, 2.5vw, 1.7rem);
      font-weight: 900;
      line-height: 1.42;
      margin-bottom: 12px;
    }
    .article-author-bar {
      display: flex;
      align-items: center;
      gap: 10px;
      padding: 12px 0 20px;
      margin-bottom: 22px;
      border-bottom: 1px solid var(--line);
      font-size: 0.82rem;
      color: var(--ink-500);
    }
    .article-author-bar img {
      width: 38px;
      height: 38px;
      border-radius: 50%;
      object-fit: cover;
      object-position: center top;
    }
    .article-body h3 {
      font-size: 1.08rem;
      font-weight: 900;
      color: var(--ink-900);
      border-left: 4px solid var(--pink-500);
      padding-left: 12px;
      margin: 26px 0 12px;
    }
    .article-body p {
      font-size: 0.94rem;
      color: var(--ink-700);
      margin-bottom: 14px;
      line-height: 1.9;
    }
    .article-body ul {
      background: var(--bg-warm);
      border: 1px solid var(--line);
      border-radius: 14px;
      padding: 16px 20px 16px 36px;
      margin: 14px 0 18px;
      font-size: 0.91rem;
      color: var(--ink-700);
    }
    .article-body li { margin-bottom: 6px; }
    .article-koyori-tip {
      background: var(--pink-50);
      border-radius: 16px;
      padding: 18px 20px;
      margin: 24px 0;
      display: flex;
      gap: 14px;
      align-items: flex-start;
    }
    .article-koyori-tip img {
      width: 52px;
      height: 52px;
      border-radius: 50%;
      object-fit: cover;
      object-position: center top;
      border: 2px solid var(--pink-500);
      flex-shrink: 0;
    }
    .article-koyori-tip strong {
      display: block;
      color: var(--pink-600);
      font-size: 0.86rem;
      margin-bottom: 4px;
    }
    .article-koyori-tip p { font-size: 0.87rem; margin-bottom: 0; }
    .article-cta-box {
      background: linear-gradient(135deg, var(--yellow-50), var(--pink-50));
      border: 1.5px solid var(--pink-100);
      border-radius: 18px;
      padding: 22px;
      text-align: center;
      margin-top: 26px;
    }
    .article-cta-box p { font-size: 0.9rem; font-weight: 700; margin-bottom: 12px; }

    /* FAQ */
    .faq-list {
      max-width: 820px;
      margin: 0 auto;
      display: flex;
      flex-direction: column;
      gap: 12px;
    }
    .faq-item {
      background: #FFFFFF;
      border: 1px solid var(--line);
      border-radius: var(--radius-md);
      overflow: hidden;
      box-shadow: var(--shadow-sm);
    }
    .faq-btn {
      width: 100%;
      background: none;
      border: none;
      padding: 20px 22px;
      text-align: left;
      font-size: 0.95rem;
      font-weight: 800;
      color: var(--ink-900);
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 14px;
      cursor: pointer;
    }
    .faq-q-wrap { display: flex; align-items: center; gap: 12px; line-height: 1.52; }
    .faq-q {
      width: 28px;
      height: 28px;
      border-radius: 50%;
      background: var(--pink-500);
      color: #FFFFFF;
      font-family: "Plus Jakarta Sans", sans-serif;
      font-size: 0.82rem;
      font-weight: 800;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      flex-shrink: 0;
    }
    .faq-chevron { color: var(--pink-500); transition: transform 0.25s ease; flex-shrink: 0; }
    .faq-item.open .faq-chevron { transform: rotate(180deg); }
    .faq-answer {
      display: none;
      padding: 0 24px 22px 62px;
      font-size: 0.91rem;
      color: var(--ink-700);
      line-height: 1.85;
    }
    .faq-item.open .faq-answer { display: block; }

    /* PHOTO-BACKED FREE TRIAL SECTION */
    .contact-photo-sec .sec-bg-img { object-position: center 45%; }
    .contact-photo-sec .sec-bg-veil {
      background: linear-gradient(180deg, rgba(34, 16, 29, 0.84) 0%, rgba(96, 22, 55, 0.88) 100%);
    }
    .form-card {
      max-width: 760px;
      margin: 0 auto;
      background: rgba(255, 255, 255, 0.98);
      border-radius: var(--radius-xl);
      padding: 42px 38px;
      box-shadow: 0 26px 64px rgba(12, 5, 11, 0.35);
      border: 1px solid rgba(255, 255, 255, 0.9);
    }
    .form-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 18px; }
    .form-group { display: flex; flex-direction: column; gap: 6px; }
    .form-group.full { grid-column: 1 / -1; }
    .form-group label { font-size: 0.86rem; font-weight: 800; }
    .req {
      background: var(--pink-500);
      color: #FFFFFF;
      font-size: 0.66rem;
      padding: 1px 6px;
      border-radius: 4px;
      margin-left: 6px;
    }
    .form-control {
      width: 100%;
      padding: 12px 14px;
      border: 1.5px solid #E5D7DE;
      border-radius: 12px;
      font-family: inherit;
      font-size: 0.94rem;
      color: var(--ink-900);
      background: #FFFDFE;
    }
    .form-control:focus { outline: none; border-color: var(--pink-500); background: #FFFFFF; }
    .form-submit { margin-top: 24px; text-align: center; }
    .form-result {
      display: none;
      margin-top: 24px;
      background: var(--yellow-50);
      border: 1.5px solid var(--yellow-500);
      border-radius: var(--radius-md);
      padding: 20px;
    }
    .form-result.show { display: block; }
    .copy-preview {
      background: #FFFFFF;
      border: 1px solid var(--yellow-200);
      border-radius: 10px;
      padding: 14px;
      font-size: 0.87rem;
      white-space: pre-wrap;
      margin: 12px 0;
    }

    /* Recruit & School Overview Table */
    .recruit-box {
      background: linear-gradient(135deg, #FFFFFF 0%, var(--pink-50) 100%);
      border: 1.5px dashed var(--pink-400);
      border-radius: var(--radius-lg);
      padding: 34px 32px;
      display: grid;
      grid-template-columns: 1.35fr 0.65fr;
      gap: 24px;
      align-items: center;
      margin-bottom: 42px;
    }
    .recruit-tags { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 14px; }
    .recruit-tag {
      background: #FFFFFF;
      border: 1px solid var(--pink-100);
      color: var(--pink-600);
      font-size: 0.79rem;
      font-weight: 800;
      padding: 5px 13px;
      border-radius: 999px;
    }

    .summary-table-wrap {
      background: #FFFFFF;
      border: 1px solid var(--line);
      border-radius: var(--radius-lg);
      overflow: hidden;
      box-shadow: var(--shadow-sm);
    }
    .summary-table {
      width: 100%;
      border-collapse: collapse;
      font-size: 0.91rem;
    }
    .summary-table th, .summary-table td {
      padding: 16px 24px;
      text-align: left;
      border-bottom: 1px solid var(--line);
    }
    .summary-table tr:last-child th, .summary-table tr:last-child td { border-bottom: none; }
    .summary-table th {
      width: 210px;
      background: var(--pink-50);
      color: var(--pink-600);
      font-weight: 800;
    }
    .table-ig-link {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      color: var(--pink-600);
      font-weight: 800;
    }
    .table-ig-link:hover { text-decoration: underline; }

    /* Footer */
    .site-footer {
      background: #1D141E;
      color: #F4EAF0;
      padding: 52px 0 38px;
      text-align: center;
    }
    .footer-ig-btn {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      margin-top: 16px;
      padding: 10px 22px;
      border-radius: 999px;
      background: rgba(255, 255, 255, 0.1);
      border: 1px solid rgba(255, 255, 255, 0.22);
      color: #FFFFFF;
      font-size: 0.85rem;
      font-weight: 800;
      transition: background-color 0.2s ease, transform 0.2s ease;
    }
    .footer-ig-btn:hover {
      background: rgba(255, 255, 255, 0.2);
      transform: translateY(-2px);
    }
    .footer-nav {
      display: flex;
      justify-content: center;
      flex-wrap: wrap;
      gap: 18px;
      list-style: none;
      margin: 20px 0 22px;
      font-size: 0.84rem;
      color: #D6C7D0;
    }
    .footer-nav a:hover { color: var(--yellow-400); }
    .footer-copy { font-size: 0.76rem; color: #9F8E98; }

    /* Sticky Mobile CTA Bar */
    .mobile-sticky-bar {
      display: none;
      position: fixed;
      bottom: 0;
      left: 0;
      right: 0;
      z-index: 110;
      background: rgba(255, 255, 255, 0.96);
      backdrop-filter: blur(10px);
      border-top: 1px solid var(--line);
      padding: 10px 14px;
      gap: 8px;
      box-shadow: 0 -6px 20px rgba(36, 27, 37, 0.08);
    }
    .mobile-sticky-bar a {
      flex: 1;
      padding: 12px 8px;
      font-size: 0.84rem;
    }

    /* Responsive */
    @media (max-width: 980px) {
      .nav-links, .header-actions { display: none; }
      .menu-toggle { display: inline-flex; }
      .hero-grid, .coach-panel, .trial-guide-grid, .recruit-box {
        grid-template-columns: 1fr;
      }
      .hero-photo-frame { order: -1; margin-bottom: 10px; }
      .reasons-grid, .schools-grid, .pricing-grid, .column-grid, .real-gallery-grid {
        grid-template-columns: 1fr;
      }
      .ig-banner-card {
        flex-direction: column;
        align-items: flex-start;
      }
      .price-card.featured { transform: none; }
      .flow-grid, .roadmap-grid { grid-template-columns: repeat(2, 1fr); }
      .coach-panel { padding: 30px 24px; }
      .coach-photo-wrap { max-width: 300px; margin: 0 auto; }
    }
    @media (max-width: 768px) {
      .pc-br { display: none; }
      .sp-br { display: inline; }
    }
    @media (max-width: 640px) {
      .container { padding: 0 18px; }
      body { padding-bottom: 70px; }
      .mobile-sticky-bar { display: flex; }
      section { padding: 58px 0; }
      .hero { padding: 32px 0 48px; }
      .hero-eyebrow {
        border-radius: 16px;
        padding: 8px 15px;
        font-size: 0.78rem;
        align-items: center;
      }
      .eyebrow-sep { display: none; }
      .hero h1 { font-size: 1.78rem; line-height: 1.38; }
      .hero-actions .btn { width: 100%; }
      .stage-hero-sec { padding: 60px 0; }
      .stage-glass-panel { padding: 26px 20px; }
      .stage-glass-panel h2 { font-size: 1.42rem; }
      .hero-metrics, .flow-grid, .roadmap-grid, .form-grid {
        grid-template-columns: 1fr;
      }
      .promise-item { max-width: 100%; }
      .promises-box { padding: 28px 20px; }
      .roadmap-box { padding: 24px 18px; }
      .reason-body { padding: 20px 20px 24px; }
      .reason-body h3 { font-size: 1.12rem; }
      .column-body { padding: 20px 20px 24px; }
      .column-body h3 { font-size: 1.01rem; }
      .school-head { padding: 28px 18px 20px; min-height: 118px; }
      .school-head-title small { font-size: 0.68rem; letter-spacing: 0.04em; white-space: nowrap; }
      .school-body { padding: 20px 20px 24px; }
      .ig-banner-card { padding: 22px 20px; }
      .ig-banner-card .btn { width: 100%; }
      .form-card { padding: 26px 18px; }
      .recruit-box { padding: 26px 20px; }
      .article-content { padding: 22px 18px 28px; }
      .faq-btn { padding: 18px 18px; font-size: 0.92rem; }
      .faq-answer { padding: 0 18px 18px 18px; }
      .summary-table th, .summary-table td { display: block; width: 100%; padding: 10px 16px; }
      .summary-table th { border-bottom: none; padding-bottom: 4px; }
    }
"""

ARTICLES_JS = r"""
    const ARTICLES = {
      a1: {
        cat: 'はじめてのチア',
        date: '保護者向けガイド',
        read: '約3分で読めます',
        title: '「ダンス未経験・運動が苦手でも大丈夫？」年中〜小3でキッズチアを始める5つのメリット',
        lead: '「うちの子、リズム感があるかわからない」「運動が少し苦手だけどついていける？」——体験レッスン前の保護者の方から一番多くいただくご質問です。結論から言うと、キッズチアは初めての習い事にこそぴったりのスポーツです。',
        sections: [
          {
            h: '1. 正しい姿勢と体幹が自然と身につく',
            p: 'チアダンスの基本は、背筋をピンと伸ばして腕を元気よく動かすポーズ。幼少期〜小学生のうちに姿勢と柔軟性を整えることで、他のスポーツや学校の体育にも良い影響が広がります。'
          },
          {
            h: '2. 元気なあいさつ・礼儀が楽しく習慣になる',
            p: 'ROOTSのレッスンは「よろしくお願いします！」「ありがとうございました！」の明るいあいさつから始まり、あいさつで終わります。お家では少し恥ずかしがり屋なお子さまも、みんなと一緒なら自然と声が出るようになります。'
          },
          {
            h: '3. 誰かを応援する「チアスピリット」が育つ',
            p: 'チアダンスは勝敗を競うだけではなく、「見ている人を笑顔にする」「仲間を応援する」ことを大切にするダンスです。お友達の頑張りを拍手で称え合う時間を通じて、思いやりの心が育ちます。'
          },
          {
            h: '4. ポンポンがあるから未経験でも楽しい！',
            p: 'キラキラしたポンポンを両手に持つだけで、お子さまの表情はパッと明るくなります。難しいステップから入らず、まずは音楽に合わせて大きく手を振る楽しさからスタートします。'
          },
          {
            h: '5. 「できた！」の小さな成功体験を積み重ねられる',
            p: '年中〜小学3年生は「できるようになった！」が一番自信に変わりやすい時期。50分のレッスンの中で、毎回ひとつは褒められる瞬間をつくるカリキュラムにしています。'
          }
        ],
        tip: '運動神経の良さはまったく必要ありません！最初の一歩で大切なのは「音楽に合わせて笑って体を動かすこと」。体験レッスンではポンポンを無料でお貸ししますので、まずは遊びに来る感覚で参加してみてくださいね。'
      },
      a2: {
        cat: '子どもの成長',
        date: '指導の現場から',
        read: '約3分で読めます',
        title: '「人見知り・引っ込み思案だった子が笑顔に」チアダンスが自己肯定感を育てる理由',
        lead: '「初めて行く場所ではママの後ろに隠れてしまう」「新しいお友達の輪に入るのに時間がかかる」——そんなお子さまこそ、キッズチアで驚くほど表情が変わっていく姿を10年間たくさん見てきました。',
        sections: [
          {
            h: '最初はママのそばで見学からでもOK',
            p: 'ROOTSでは、緊張してすぐ輪に入れないお子さまを無理に引っ張ることはしません。最初は端っこでポンポンを振ってみるだけでも大成功。お子さまの心のペースを尊重します。'
          },
          {
            h: '「笑顔でいること」そのものが褒められる場所',
            p: 'チアダンスでは、難しい技ができなくても「いい笑顔だね！」「大きく手が上がったね！」と表現そのものをたくさん褒めます。これが「ありのままの自分でいいんだ」という自己肯定感の土台になります。'
          },
          {
            h: '少人数制だから一人ひとりにしっかり目が届く',
            p: '梅島校は定員12名、竹ノ塚校は定員5名の少人数制クラスです。先生の目が一人ひとりにしっかり届くため、初めてのお子さまも安心して輪に入ることができます。'
          }
        ],
        tip: '体験当日は緊張して固まってしまっても大丈夫です。帰り道に「ポンポン可愛かった」「また行きたいかも」とボソッと言ってくれる子が本当に多いんですよ。焦らず一緒に見守りましょう！'
      },
      a3: {
        cat: '体験・準備',
        date: '保存版ガイド',
        read: '約2分で読めます',
        title: '【保存版】初めてのキッズチア体験レッスン！服装・持ち物・当日の流れガイド',
        lead: '無料体験レッスンに申し込んだものの、「何を用意すればいいの？」「親はずっと見学していていいの？」と気になるポイントを事前にまとめました。特別なウェアを買う必要は一切ありません！',
        sections: [
          {
            h: '当日の服装と持ち物（普段着でOK！）',
            p: 'ご自宅にある動きやすい普段着だけで参加できます。',
            list: [
              '服装：Tシャツ＋動きやすいズボンやスパッツ（スカートの下にスパッツもOK）',
              '靴：室内履き（学校の上履き、または靴底をきれいに拭いたスニーカー）',
              '飲み物：水筒（こまめに水分補給タイムを取ります）',
              '汗拭きタオル：元気いっぱい動くのでお持ちください',
              'ポンポン：体験時はスクールで無料貸出します！（ご入会時のみ専用ポンポン2,000円を購入）'
            ]
          },
          {
            h: '保護者さまの見学について',
            p: '体験レッスンはスタジオ内でご見学いただけます。レッスン開始の5〜10分前にお越しいただくと、お子さまもスタジオの雰囲気にゆっくり馴染みやすくなります。'
          },
          {
            h: '体験後のご案内と「当日入会特典」について',
            p: 'レッスン終了後に5分ほどスクールのご案内をいたします。無理な勧誘は一切いたしません。お子さまが「続けたい！」と感じて体験当日にご入会いただいた場合、通常5,000円の入会金が無料（0円）になります。'
          }
        ],
        tip: '「まずは体験だけ試してみる」という気持ちが、一番お子さまの緊張をほぐします。ご不明な点はInstagramのDMでも何でも聞いてくださいね！'
      },
      a4: {
        cat: '成長と目標',
        date: 'レッスンの魅力',
        read: '約3分で読めます',
        title: '「みんなの前で踊れた！」発表の目標がお子さまの自信をぐんと伸ばす理由',
        lead: '毎週のレッスンで少しずつ振付を覚えていく子どもたち。「練習したことを誰かに見てもらえる目標」があると、ダンスの楽しさや達成感はさらに大きく膨らみます。',
        sections: [
          {
            h: '日々の練習に「ワクワクする目標」ができる',
            p: 'ROOTSでは普段の基礎レッスンを大切にしながら、練習の成果を披露できる場として地域のお祭りなどに参加する機会を設けています。「今度みんなの前で踊るんだ！」という目標が、毎回のレッスンへの意欲につながります。'
          },
          {
            h: 'ご家族みんなで成長の瞬間を見守れる喜び',
            p: '地域の温かい雰囲気のステージだからこそ、パパ・ママはもちろん、おじいちゃん・おばあちゃんも気軽に応援に来ていただけます。たくさんの拍手の中で踊りきった経験は、お子さまの大きな自信になります。'
          },
          {
            h: '仲間と心をひとつにする経験が宝物に',
            p: '最初は緊張していたお子さまも、同じクラスの仲間と声を掛け合い、笑顔でポーズを決めた瞬間、見違えるほど頼もしい表情になります。無理のないペースで「できた！」の感動を一緒に育んでいきます。'
          }
        ],
        tip: '温かい拍手の中で踊りきったあとの子どもたちの誇らしげな笑顔は本当に素敵です！普段の雰囲気や過去のステージの様子は、公式Instagram（@roots_dance）でもぜひご覧くださいね。'
      }
    };
"""

COLUMN_CARDS_HTML = f"""
        <div class="column-filters" role="tablist" aria-label="コラムカテゴリー">
          <button type="button" class="filter-btn active" data-filter="all">すべて（4記事）</button>
          <button type="button" class="filter-btn" data-filter="はじめてのチア">はじめてのチア</button>
          <button type="button" class="filter-btn" data-filter="子どもの成長">子どもの成長</button>
          <button type="button" class="filter-btn" data-filter="体験・準備">体験・準備</button>
          <button type="button" class="filter-btn" data-filter="成長と目標">成長と目標</button>
        </div>

        <div class="column-grid">
          <article class="column-card" data-cat="はじめてのチア" data-article="a1" tabindex="0" role="button">
            <div class="column-thumb">
              <img src="{IMG['col_lesson']}" alt="ダンス未経験の子どもたちが笑顔でチアダンスを練習する様子" />
              <span class="column-cat">はじめてのチア</span>
            </div>
            <div class="column-body">
              <div class="column-meta"><span>koyori監修コラム</span><span>約3分</span></div>
              <h3>「ダンス未経験でも大丈夫？」<br /><span class="nw">年中〜小3</span>で始める5つのメリット</h3>
              <p>きれいな姿勢・元気なあいさつ・人を応援する心まで。運動が苦手なお子さまこそキッズチアがおすすめな理由を解説します。</p>
              <span class="column-read-more">記事を読む →</span>
            </div>
          </article>

          <article class="column-card" data-cat="子どもの成長" data-article="a2" tabindex="0" role="button">
            <div class="column-thumb">
              <img src="{IMG['col_circle']}" alt="スタジオで輪になって笑顔でハイタッチする子どもたち" />
              <span class="column-cat">子どもの成長</span>
            </div>
            <div class="column-body">
              <div class="column-meta"><span>koyori監修コラム</span><span>約3分</span></div>
              <h3>「人見知りだった子が笑顔に！」<br />チアダンスが自己肯定感を育てる理由</h3>
              <p>最初はママの後ろに隠れていたお子さまも大丈夫。10年の指導経験から見えた、お子さまの自信が芽生える瞬間とは。</p>
              <span class="column-read-more">記事を読む →</span>
            </div>
          </article>

          <article class="column-card" data-cat="体験・準備" data-article="a3" tabindex="0" role="button">
            <div class="column-thumb">
              <img src="{IMG['col_trial']}" alt="ピンクとイエローのポンポンを持って笑顔の女の子" />
              <span class="column-cat">体験・準備</span>
            </div>
            <div class="column-body">
              <div class="column-meta"><span>保存版ガイド</span><span>約2分</span></div>
              <h3>初めてのキッズチア体験ガイド！<br />服装・持ち物・当日の流れを解説</h3>
              <p>特別なウェア購入は不要！お家にある動きやすい普段着だけで参加できる、体験当日の持ち物をまとめました。</p>
              <span class="column-read-more">記事を読む →</span>
            </div>
          </article>

          <article class="column-card" data-cat="成長と目標" data-article="a4" tabindex="0" role="button">
            <div class="column-thumb">
              <img src="{IMG['col_sakura']}" alt="笑顔でポーズを決めるキッズダンスメンバー" />
              <span class="column-cat">成長と目標</span>
            </div>
            <div class="column-body">
              <div class="column-meta"><span>レッスンの魅力</span><span>約3分</span></div>
              <h3>「みんなの前で踊れた！」<br />発表の目標が自信をぐんと伸ばす理由</h3>
              <p>日々の練習で覚えたダンスを披露する目標があるから、毎回のレッスンがもっと楽しくなり、仲間との絆も深まります。</p>
              <span class="column-read-more">記事を読む →</span>
            </div>
          </article>
        </div>
"""

ARTICLE_MODAL_HTML = f"""
  <!-- Full Column Article Reader Modal -->
  <div class="article-modal-backdrop" id="articleModal" role="dialog" aria-modal="true" aria-labelledby="modalTitle">
    <div class="article-modal">
      <div class="article-modal-top">
        <span style="font-size:0.82rem;font-weight:800;color:var(--pink-600);">ROOTS 保護者向けコラム</span>
        <button type="button" class="article-modal-close" id="closeModalBtn">✕ 一覧へ戻る</button>
      </div>
      <img id="modalImg" class="article-hero-img" src="{TRANSPARENT_1PX}" alt="" />
      <div class="article-content">
        <span class="article-tag" id="modalCat"></span>
        <h2 id="modalTitle"></h2>
        <div class="article-author-bar">
          <img src="{IMG['koyori_avatar']}" alt="監修コーチ koyori" />
          <div>
            <strong style="color:var(--ink-900);">監修：koyori（キッズチアダンス講師歴10年）</strong><br />
            <span id="modalMeta"></span>
          </div>
        </div>
        <div class="article-body" id="modalBody"></div>
        <div class="article-koyori-tip">
          <img src="{IMG['koyori_avatar']}" alt="koyori ワンポイントアドバイス" />
          <div>
            <strong>監修コーチ koyori からのワンポイント</strong>
            <p id="modalTip"></p>
          </div>
        </div>
        <div class="article-cta-box">
          <p>まずはお気軽に、梅島校・竹ノ塚校の無料体験レッスンへお越しください！</p>
          <a href="#contact" class="btn btn-primary" id="modalCtaBtn">無料体験レッスンを申し込む（0円）</a>
        </div>
      </div>
    </div>
  </div>
"""

IMG_FALLBACK_JS = r"""
    // Fallback: some sandboxed previewers (e.g. Google Drive HTML preview) refuse data: images.
    // Re-decode the embedded JPEG into a blob: URL so the photo can still be painted.
    (function () {
      function toBlobUrl(d) {
        var comma = d.indexOf(',');
        var mime = d.slice(5, d.indexOf(';'));
        var bin = atob(d.slice(comma + 1));
        var arr = new Uint8Array(bin.length);
        for (var k = 0; k < bin.length; k++) arr[k] = bin.charCodeAt(k);
        return URL.createObjectURL(new Blob([arr], { type: mime }));
      }
      function fix(img) {
        var s = img.getAttribute('src') || '';
        if (s.indexOf('data:image/jpeg') !== 0 || img.dataset.fx) return;
        img.dataset.fx = '1';
        try { img.src = toBlobUrl(s); } catch (e) {}
      }
      document.querySelectorAll('img').forEach(function (img) {
        if (img.complete && img.naturalWidth === 0) fix(img);
        else img.addEventListener('error', function () { fix(img); });
      });
    })();
"""

SHARED_SCRIPTS = IMG_FALLBACK_JS + ARTICLES_JS + r"""
    // Mobile Menu
    const menuToggle = document.getElementById('menuToggle');
    const mobileDrawer = document.getElementById('mobileDrawer');
    if (menuToggle && mobileDrawer) {
      menuToggle.addEventListener('click', () => {
        const isOpen = mobileDrawer.classList.toggle('open');
        menuToggle.setAttribute('aria-expanded', String(isOpen));
      });
      mobileDrawer.querySelectorAll('a').forEach(a => {
        a.addEventListener('click', () => {
          mobileDrawer.classList.remove('open');
          menuToggle.setAttribute('aria-expanded', 'false');
        });
      });
    }

    // Hero Photo Switcher (ZERO text inside photo)
    const heroSlides = document.querySelectorAll('.hero-slide-img');
    const heroDots = document.querySelectorAll('.hero-dot');
    const heroBgImg = document.getElementById('heroBgImg');
    const bgSlideMap = [1, 0, 2];
    let currentSlide = 0;
    let slideTimer = null;

    function showHeroSlide(idx) {
      if (!heroSlides.length) return;
      currentSlide = idx % heroSlides.length;
      heroSlides.forEach((img, i) => img.classList.toggle('active', i === currentSlide));
      heroDots.forEach((dot, i) => dot.classList.toggle('active', i === currentSlide));
      const bgTarget = heroSlides[bgSlideMap[currentSlide]];
      if (heroBgImg && bgTarget && bgTarget.src) {
        heroBgImg.src = bgTarget.src;
      }
    }

    if (heroSlides.length > 1) {
      heroDots.forEach((dot, idx) => {
        dot.addEventListener('click', () => {
          showHeroSlide(idx);
          if (slideTimer) { clearInterval(slideTimer); startHeroTimer(); }
        });
      });
      function startHeroTimer() {
        slideTimer = setInterval(() => showHeroSlide(currentSlide + 1), 5200);
      }
      startHeroTimer();
    }

    // Column Filters
    document.querySelectorAll('.filter-btn').forEach(btn => {
      btn.addEventListener('click', () => {
        document.querySelectorAll('.filter-btn').forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        const cat = btn.dataset.filter;
        document.querySelectorAll('.column-card').forEach(card => {
          card.classList.toggle('hidden', cat !== 'all' && card.dataset.cat !== cat);
        });
      });
    });

    // Column Reader Modal
    const modal = document.getElementById('articleModal');
    const closeModalBtn = document.getElementById('closeModalBtn');
    const modalCtaBtn = document.getElementById('modalCtaBtn');

    function openArticle(id) {
      const art = ARTICLES[id];
      if (!art || !modal) return;
      const cardImg = document.querySelector('.column-card[data-article="' + id + '"] .column-thumb img');
      if (cardImg && cardImg.src) {
        document.getElementById('modalImg').src = cardImg.src;
      }
      document.getElementById('modalImg').alt = art.title;
      document.getElementById('modalCat').textContent = art.cat;
      document.getElementById('modalTitle').textContent = art.title;
      document.getElementById('modalMeta').textContent = art.date + ' ／ ' + art.read;
      document.getElementById('modalTip').textContent = art.tip;

      const bodyEl = document.getElementById('modalBody');
      bodyEl.innerHTML = '';
      const leadP = document.createElement('p');
      leadP.textContent = art.lead;
      bodyEl.appendChild(leadP);

      art.sections.forEach(sec => {
        const h3 = document.createElement('h3');
        h3.textContent = sec.h;
        bodyEl.appendChild(h3);
        const p = document.createElement('p');
        p.textContent = sec.p;
        bodyEl.appendChild(p);
        if (sec.list) {
          const ul = document.createElement('ul');
          sec.list.forEach(item => {
            const li = document.createElement('li');
            li.textContent = item;
            ul.appendChild(li);
          });
          bodyEl.appendChild(ul);
        }
      });

      modal.classList.add('open');
      modal.scrollTop = 0;
      document.body.style.overflow = 'hidden';
    }

    function closeArticle() {
      if (!modal) return;
      modal.classList.remove('open');
      document.body.style.overflow = '';
    }

    document.querySelectorAll('.column-card').forEach(card => {
      card.addEventListener('click', () => openArticle(card.dataset.article));
      card.addEventListener('keydown', (e) => {
        if (e.key === 'Enter' || e.key === ' ') {
          e.preventDefault();
          openArticle(card.dataset.article);
        }
      });
    });

    if (closeModalBtn) closeModalBtn.addEventListener('click', closeArticle);
    if (modalCtaBtn) modalCtaBtn.addEventListener('click', closeArticle);
    if (modal) {
      modal.addEventListener('click', (e) => {
        if (e.target === modal) closeArticle();
      });
    }
    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape') closeArticle();
    });

    // FAQ Accordion
    document.querySelectorAll('.faq-btn').forEach(btn => {
      btn.addEventListener('click', () => {
        const item = btn.closest('.faq-item');
        const isOpen = item.classList.toggle('open');
        btn.setAttribute('aria-expanded', String(isOpen));
      });
    });

    // Copy helper
    async function copyText(el, btn, defaultLabel) {
      try {
        await navigator.clipboard.writeText(el.textContent);
      } catch {
        const r = document.createRange();
        r.selectNodeContents(el);
        const s = window.getSelection();
        s.removeAllRanges();
        s.addRange(r);
        document.execCommand('copy');
      }
      btn.textContent = 'コピーしました！';
      setTimeout(() => { btn.textContent = defaultLabel; }, 2200);
    }

    // Trial Form
    const trialForm = document.getElementById('trialForm');
    const formResult = document.getElementById('formResult');
    const copyPreview = document.getElementById('copyPreview');
    const copyBtn = document.getElementById('copyBtn');

    if (trialForm) {
      trialForm.addEventListener('submit', (e) => {
        e.preventDefault();
        const school = document.getElementById('schoolSelect').value;
        const grade = document.getElementById('gradeSelect').value;
        const child = document.getElementById('childName').value.trim();
        const parent = document.getElementById('parentName').value.trim();
        const contact = document.getElementById('contactInfo').value.trim();
        const memo = document.getElementById('memo').value.trim();

        const msg = [
          '【ROOTS 無料体験レッスン申込】',
          '■希望教室：' + school,
          '■お子さまのお名前：' + child + '（' + grade + '）',
          '■保護者さまのお名前：' + parent,
          '■ご連絡先：' + contact,
          memo ? '■ご質問・メモ：\n' + memo : ''
        ].filter(Boolean).join('\n');

        copyPreview.textContent = msg;
        formResult.classList.add('show');
        formResult.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
      });
    }
    if (copyBtn) {
      copyBtn.addEventListener('click', () => copyText(copyPreview, copyBtn, '1. メッセージをコピーする'));
    }

    // Instructor Recruit Template
    const recruitToggleBtn = document.getElementById('recruitToggleBtn');
    const recruitTemplateBox = document.getElementById('recruitTemplateBox');
    const recruitCopyBtn = document.getElementById('recruitCopyBtn');
    const recruitPreview = document.getElementById('recruitPreview');
    if (recruitToggleBtn && recruitTemplateBox) {
      recruitToggleBtn.addEventListener('click', () => {
        const shown = recruitTemplateBox.style.display === 'block';
        recruitTemplateBox.style.display = shown ? 'none' : 'block';
        recruitToggleBtn.textContent = shown ? '講師応募テンプレートを見る' : 'テンプレートを閉じる';
      });
    }
    if (recruitCopyBtn && recruitPreview) {
      recruitCopyBtn.addEventListener('click', () => copyText(recruitPreview, recruitCopyBtn, '応募テンプレートをコピー'));
    }
"""

INDEX_HTML = f"""<!DOCTYPE html>
<html lang="ja">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>キッズチアダンススクール ROOTS（ルーツ）｜足立区 梅島・竹ノ塚</title>
  <meta name="description" content="東京都足立区（梅島・竹ノ塚）の年中〜小学3年生向けキッズチアダンススクール「ROOTS（ルーツ）」。プロ野球球団公式マスコットチアガール出身・講師歴10年のkoyori監修。体験無料・月3回4,500円・少人数制で初心者も安心。" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Plus+Jakarta+Sans:wght@700;800&family=Zen+Maru+Gothic:wght@700;900&display=swap" rel="stylesheet" />
  <style>{SHARED_CSS}</style>
</head>
<body>
  <!-- Top Announcement -->
  <div class="top-bar">
    <span class="top-pill">NEW OPEN</span>足立区 <span class="nw">梅島校（土）・</span><span class="nw">竹ノ塚校（日）</span><br class="sp-br" />無料体験受付中！当日ご入会で<span class="nw">入会金0円</span>
  </div>

  <!-- Header -->
  <header class="site-header">
    <div class="container header-inner">
      <a href="#top" class="brand" aria-label="キッズチアダンススクール ROOTS ホーム">
        <div class="brand-mark" aria-hidden="true">
          <svg width="24" height="24" viewBox="0 0 24 24" fill="none">
            <path d="M12 2.5L14.8 8.4L21.3 9.2L16.5 13.7L17.8 20.1L12 16.9L6.2 20.1L7.5 13.7L2.7 9.2L9.2 8.4L12 2.5Z" fill="#FFFFFF"/>
          </svg>
        </div>
        <div class="brand-text">
          <span class="brand-name">ROOTS</span>
          <span class="brand-sub">キッズチアダンス・足立区</span>
        </div>
      </a>

      <nav aria-label="メインナビゲーション">
        <ul class="nav-links">
          <li><a href="#reasons">特徴</a></li>
          <li><a href="#coach">監修コーチ</a></li>
          <li><a href="#flow">レッスン</a></li>
          <li><a href="#schools">教室・定員</a></li>
          <li><a href="#pricing">料金</a></li>
          <li><a href="#column">コラム</a></li>
          <li><a href="#faq">よくある質問</a></li>
        </ul>
      </nav>

      <div class="header-actions">
        <a href="{IG_URL}" target="_blank" rel="noopener noreferrer" class="header-ig-link" aria-label="公式Instagram @roots_dance">
          {IG_ICON_SVG}
          <span>@roots_dance</span>
        </a>
        <a href="#contact" class="btn btn-primary header-cta">無料体験予約</a>
      </div>

      <button type="button" class="menu-toggle" id="menuToggle" aria-label="メニューを開く" aria-expanded="false">
        <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round">
          <line x1="4" y1="7" x2="20" y2="7"/>
          <line x1="4" y1="12" x2="20" y2="12"/>
          <line x1="4" y1="17" x2="20" y2="17"/>
        </svg>
      </button>
    </div>

    <div class="mobile-drawer" id="mobileDrawer">
      <ul>
        <li><a href="#reasons">ROOTSの特徴</a></li>
        <li><a href="#coach">監修コーチ（koyori）</a></li>
        <li><a href="#flow">レッスンの流れ・成長ステップ</a></li>
        <li><a href="#schools">教室・定員・スケジュール</a></li>
        <li><a href="#pricing">料金プラン・5つの約束</a></li>
        <li><a href="#column">保護者向けコラム</a></li>
        <li><a href="#faq">よくある質問</a></li>
        <li><a href="#recruit">キッズチア講師募集</a></li>
      </ul>
      <div style="display:flex;flex-direction:column;gap:10px;">
        <a href="#contact" class="btn btn-primary" style="width:100%;">無料体験レッスンを予約する</a>
        <a href="{IG_URL}" target="_blank" rel="noopener noreferrer" class="btn btn-ig" style="width:100%;">{IG_ICON_SVG} 公式Instagram（@roots_dance）</a>
      </div>
    </div>
  </header>

  <main id="top">
    <!-- Full-Bleed Real Recital Background Hero + Clean Unobstructed Slider -->
    <section class="hero has-bg-photo">
      <img class="sec-bg-img" id="heroBgImg" src="{IMG['bg_stage']}" alt="" aria-hidden="true" />
      <div class="sec-bg-veil" aria-hidden="true"></div>

      <div class="container hero-grid">
        <div>
          <div class="hero-eyebrow">
            <span>足立区 <span class="nw">梅島校（土）・</span><span class="nw">竹ノ塚校（日）</span><span class="eyebrow-sep">｜</span><br class="sp-br" />対象：<span class="nw">年中〜小学3年生</span></span>
          </div>

          <h1>
            <span class="ib"><span class="yellow">笑顔</span>と<span class="pink-underline">「できた！」</span>が、</span><br />
            <span class="ib">一生の自信になる。</span>
          </h1>

          <p class="hero-lead">
            ダンスが初めてのお子さまも、楽しく一歩を踏み出せる<br class="pc-br" />足立区のキッズチアスクール <strong>ROOTS（ルーツ）</strong>。<br class="pc-br" />プロ野球球団公式チア出身・<span class="nw">指導歴10年</span>の <strong>koyori</strong> が、<br class="pc-br" />カリキュラムと講師研修を監修しています。
          </p>

          <div class="hero-metrics">
            <div class="hero-metric">
              <small>まずはお試し</small>
              <strong>体験 0円</strong>
            </div>
            <div class="hero-metric">
              <small>続けやすい月謝</small>
              <strong>月3回 4,500円</strong>
            </div>
            <div class="hero-metric">
              <small>体験当日のご入会</small>
              <strong>入会金 0円</strong>
            </div>
          </div>

          <div class="hero-actions">
            <a href="#contact" class="btn btn-yellow">無料体験レッスンに申し込む</a>
            <a href="#schools" class="btn btn-glass-light">梅島・竹ノ塚の教室を見る</a>
          </div>
        </div>

        <div class="hero-photo-frame">
          <!-- ZERO text inside this photo card! -->
          <div class="hero-photo-card">
            <img class="hero-slide-img active" src="{IMG['slide_sakura']}" alt="ピンクのチア衣装とポンポンを持って笑顔でポーズするROOTSの子どもたち" />
            <img class="hero-slide-img" src="{IMG['slide_stage']}" alt="ステージでポンポンを持って笑顔で並ぶメンバーと監修コーチkoyori" />
            <img class="hero-slide-img" src="{IMG['slide_plaza']}" alt="青空の下で笑顔でピースサインをするダンスメンバー" />
          </div>

          <div class="hero-slide-dots" role="tablist" aria-label="写真切替">
            <button type="button" class="hero-dot active" aria-label="写真1"></button>
            <button type="button" class="hero-dot" aria-label="写真2"></button>
            <button type="button" class="hero-dot" aria-label="写真3"></button>
          </div>

          <div class="hero-float-badge">
            <div class="hero-float-left">
              <img class="hero-float-avatar" src="{IMG['koyori_avatar']}" alt="監修コーチ koyori" />
              <p>
                <strong>監修・研修コーチ koyori</strong>
                プロ野球<span class="nw">公式チア出身</span>・<span class="nw">指導歴10年</span>
              </p>
            </div>
            <a href="{IG_URL}" target="_blank" rel="noopener noreferrer" class="hero-ig-chip">
              {IG_ICON_SVG}
              <span>@roots_dance</span>
            </a>
          </div>
        </div>
      </div>
    </section>

    <!-- 4 Reasons -->
    <section id="reasons" class="bg-white">
      <div class="container">
        <div class="section-head">
          <span class="section-kicker">WHY ROOTS</span>
          <h2>はじめての習い事に<br />ROOTSが選ばれる4つの理由</h2>
          <p>
            「運動が少し苦手」「人見知りだけど大丈夫かな？」<br class="pc-br" />そんなお子さまと保護者さまに寄り添う、<span class="nw">少人数制</span>のスクールです。
          </p>
        </div>

        <div class="reasons-grid">
          <article class="reason-card">
            <div class="reason-photo">
              <span class="reason-num">POINT 01</span>
              <img src="{IMG['card_lesson']}" alt="明るいスタジオで講師と一緒に楽しくポンポンを振るキッズチアのレッスン風景" />
            </div>
            <div class="reason-body">
              <h3><span class="nw">年中〜小学3年生</span>対象！<br />未経験から楽しくスタート</h3>
              <p>
                リズム遊びや基本のポーズから丁寧に進めます。ダンスの技術だけでなく、元気なあいさつ・きれいな姿勢・お友達と協力する力が自然と育ちます。
              </p>
            </div>
          </article>

          <article class="reason-card">
            <div class="reason-photo">
              <span class="reason-num">POINT 02</span>
              <img src="{IMG['card_circle']}" alt="スタジオで輪になって笑顔でハイタッチする子どもたち" />
            </div>
            <div class="reason-body">
              <h3><span class="nw">指導歴10年</span>・koyori監修の<br />カリキュラム＆少人数クラス</h3>
              <p>
                プロ野球球団公式チア出身のkoyoriがカリキュラムを作成し、担当講師へ直接研修を実施。梅島校12名・竹ノ塚校5名の定員制で一人ひとりを丁寧にサポートします。
              </p>
            </div>
          </article>

          <article class="reason-card">
            <div class="reason-photo">
              <span class="reason-num">POINT 03</span>
              <img src="{IMG['card_sakura']}" alt="練習したダンスを笑顔で披露する子どもたち" />
            </div>
            <div class="reason-body">
              <h3>練習の成果を披露できる！<br />目標になる発表の場もご用意</h3>
              <p>
                普段のレッスンで覚えたダンスを、地域のお祭りなどで楽しく披露できる機会もあります。目標に向かって仲間と練習することで、達成感と自信が大きく育ちます。
              </p>
            </div>
          </article>

          <article class="reason-card">
            <div class="reason-photo">
              <span class="reason-num">POINT 04</span>
              <img src="{IMG['card_arrival']}" alt="週末の朝に笑顔でダンススタジオへ通う親子" />
            </div>
            <div class="reason-body">
              <h3>続けやすい「<span class="nw">月3回 4,500円</span>」<br />土日午前＆お当番ゼロ</h3>
              <p>
                共働きのご家庭も送迎しやすい土日の<span class="nw">午前10時</span>クラス。<span class="nw">月3回制</span>なので家族のお出かけとも両立しやすく、保護者の役員・お当番もありません。
              </p>
            </div>
          </article>
        </div>
      </div>
    </section>

    <!-- Coach koyori Profile -->
    <section id="coach" class="coach-section has-bg-photo">
      <img class="sec-bg-img" src="{IMG['bg_studio']}" alt="" aria-hidden="true" />
      <div class="sec-bg-veil" aria-hidden="true"></div>

      <div class="container">
        <div class="section-head">
          <span class="section-kicker">SUPERVISOR &amp; TRAINER</span>
          <h2>カリキュラム監修・<br class="sp-br" />研修コーチ紹介</h2>
          <p>
            豊富なプロ経験と<span class="nw">10年</span>のキッズ指導実績をもとに、<br class="pc-br" />子どもたちが「楽しい！」と夢中になれるクラスづくりを行っています。
          </p>
        </div>

        <div class="coach-panel">
          <div class="coach-photo-wrap">
            <div class="coach-photo-box">
              <img src="{IMG['koyori_main']}" alt="キッズチアダンススクール ROOTS 監修・研修コーチ koyori" />
            </div>
            <div class="coach-photo-caption">
              <span>監修・研修コーチ</span>
              <span>koyori</span>
            </div>
          </div>

          <div>
            <span class="coach-role-pill">カリキュラム監修・講師研修担当</span>
            <div class="coach-title-row">
              <h3 class="coach-name">koyori</h3>
              <span class="coach-sub">ROOTS（ルーツ）メソッド監修</span>
            </div>

            <ul class="career-box">
              <li>
                <svg width="18" height="18" viewBox="0 0 24 24" fill="#F5B82E" style="flex-shrink:0;" aria-hidden="true"><path d="M12 2L14.9 8.6L22 9.3L16.6 14L18.2 21L12 17.3L5.8 21L7.4 14L2 9.3L9.1 8.6L12 2Z"/></svg>
                <span><span class="nw">プロ野球 球団公式</span><span class="nw">マスコットチアガール</span><span class="nw">（2016・2017年）</span></span>
              </li>
              <li>
                <svg width="18" height="18" viewBox="0 0 24 24" fill="#E03673" style="flex-shrink:0;" aria-hidden="true"><path d="M12 2L14.9 8.6L22 9.3L16.6 14L18.2 21L12 17.3L5.8 21L7.4 14L2 9.3L9.1 8.6L12 2Z"/></svg>
                <span>キッズチアダンス講師歴 <span class="nw">10年</span></span>
              </li>
            </ul>

            <p class="coach-msg">
              チアダンスの魅力は、踊る楽しさだけでなく「人を応援する気持ち」「元気なあいさつ」「仲間と笑顔を合わせる力」が自然と育つことです。
            </p>
            <p class="coach-msg">
              これまで10年間、たくさんの子どもたちの成長を見守ってきた経験をもとに、初めてのお子さまでも一歩ずつ「できた！」を積み重ねられるレッスン構成と講師研修を監修しています。お子さまが自信を持って輝く姿を、ぜひ一緒に応援しましょう！
            </p>

            <div class="coach-quality-note">
              <strong>ROOTSの指導品質へのこだわり</strong>
              梅島校・竹ノ塚校の各担当講師は、koyoriによる直接研修と指導マニュアルを修了した上でクラスを担当します。初心者のお子さまへの声かけや安全管理まで徹底しています。
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- 50 min Lesson Flow + Yearly Growth Steps (Lesson-first positive focus!) -->
    <section id="flow" class="bg-white">
      <div class="container">
        <div class="section-head">
          <span class="section-kicker">LESSON &amp; GROWTH</span>
          <h2>50分レッスンの流れと<br />1年間の成長ステップ</h2>
          <p>
            <span class="nw">年中〜小学3年生</span>が集中力を切らさず、<br class="pc-br" />「あっという間だった！また来たい！」と思えるテンポに設計しています。
          </p>
        </div>

        <div class="flow-grid">
          <div class="flow-card">
            <span class="flow-time">00〜10分</span>
            <h3>あいさつ＆ストレッチ</h3>
            <p>元気な声で「よろしくお願いします！」。柔軟体操とリズム遊びで、ケガを防ぎながら楽しく体をほぐします。</p>
          </div>
          <div class="flow-card">
            <span class="flow-time">10〜25分</span>
            <h3>基礎ポーズ＆ステップ</h3>
            <p>ポンポンを持って、チアならではのカッコいい腕の動きや基本ステップを音楽に合わせて練習します。</p>
          </div>
          <div class="flow-card">
            <span class="flow-time">25〜45分</span>
            <h3>ダンスの振付レッスン</h3>
            <p>明るい曲に合わせて少しずつ振付を覚えます。一人ひとりのペースに寄り添って丁寧にサポートします！</p>
          </div>
          <div class="flow-card">
            <span class="flow-time">45〜50分</span>
            <h3>ふりかえり＆あいさつ</h3>
            <p>「今日できるようになったこと」をみんなで褒め合い、大きな声のあいさつで笑顔でレッスン終了です。</p>
          </div>
        </div>

        <div class="roadmap-box">
          <div class="roadmap-head">
            <h3>1年間の成長イメージ</h3>
            <span>基礎から無理なくステップアップ</span>
          </div>
          <div class="roadmap-grid">
            <div class="season-card">
              <span class="season-tag">STEP 01｜スタート</span>
              <h4>リズム遊び＆仲間づくり</h4>
              <p>元気なあいさつや基本ポーズからスタート。音楽に合わせて体を動かす楽しさを知り、お友達とも仲良くなれます。</p>
            </div>
            <div class="season-card">
              <span class="season-tag">STEP 02｜基礎習得</span>
              <h4>ポンポンで楽しく1曲ダンス</h4>
              <p>チアの基本ステップや腕の動きを少しずつマスター。仲間とリズムを合わせて踊る楽しさが広がります。</p>
            </div>
            <div class="season-card">
              <span class="season-tag">STEP 03｜チャレンジ</span>
              <h4>練習の成果を発表する場も！</h4>
              <p>自信がついてきたら、地域のお祭りなどで日頃の練習成果を披露する機会も！ご家族の応援が大きな力になります。</p>
            </div>
            <div class="season-card">
              <span class="season-tag">STEP 04｜レベルアップ</span>
              <h4>表現力アップ＆新しい曲へ</h4>
              <p>「できた！」の達成感を積み重ねながら新しい曲やステップに挑戦。きれいな姿勢と豊かな表現力が伸びていきます。</p>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- Positive Stage Opportunity & Real Gallery + Official Instagram -->
    <section id="stage" class="stage-hero-sec has-bg-photo">
      <img class="sec-bg-img" src="{IMG['bg_sakura']}" alt="" aria-hidden="true" />
      <div class="sec-bg-veil" aria-hidden="true"></div>

      <div class="container">
        <div class="stage-glass-panel">
          <span class="stage-pill">PRACTICE &amp; STAGE</span>
          <h2>
            日頃の練習の成果を、<br />
            披露できる<span class="yellow">発表の場も！</span>
          </h2>
          <p>
            普段のレッスンで一生懸命練習したダンスを、地域のお祭りなどで披露できる機会も設けています。仲間と心をひとつにして踊りきる経験は、お子さまの大きな自信と素敵な思い出になります。
          </p>
          <ul class="festival-list">
            <li><span>目標があるから、毎回のレッスンにも前向きに楽しく取り組める</span></li>
            <li><span>パパ・ママ・<span class="nw">おじいちゃん</span>・<span class="nw">おばあちゃん</span>も間近で成長を応援できる</span></li>
            <li><span>初めてのお子さまも、無理のないペースで安心して参加できる</span></li>
          </ul>
        </div>

        <!-- 4 Real Photos -->
        <div class="real-gallery-grid" aria-label="発表ステージの雰囲気">
          <figure class="real-gallery-card">
            <div class="real-gallery-img">
              <img src="{IMG['thumb_sakura']}" alt="ピンクのチア衣装とポンポンを持って笑顔のメンバー" />
            </div>
            <figcaption class="real-gallery-caption">
              <span class="dot"></span>
              <span>笑顔いっぱいの発表ステージ</span>
            </figcaption>
          </figure>

          <figure class="real-gallery-card">
            <div class="real-gallery-img">
              <img src="{IMG['thumb_stage']}" alt="ステージ上で監修コーチkoyoriと一緒に笑顔で並ぶメンバー" />
            </div>
            <figcaption class="real-gallery-caption">
              <span class="dot" style="background:var(--yellow-500);"></span>
              <span>仲間と一緒に達成感を味わう瞬間</span>
            </figcaption>
          </figure>

          <figure class="real-gallery-card">
            <div class="real-gallery-img">
              <img src="{IMG['thumb_plaza']}" alt="青空の下で笑顔を見せるダンスメンバー" />
            </div>
            <figcaption class="real-gallery-caption">
              <span class="dot"></span>
              <span>青空の下でのびのびダンス</span>
            </figcaption>
          </figure>

          <figure class="real-gallery-card">
            <div class="real-gallery-img">
              <img src="{IMG['thumb_yanaka']}" alt="地域のお祭りステージでポンポンを高く上げて踊るキッズチアメンバー" />
            </div>
            <figcaption class="real-gallery-caption">
              <span class="dot" style="background:var(--yellow-500);"></span>
              <span>地域のお祭りで元気いっぱい発表</span>
            </figcaption>
          </figure>
        </div>

        <!-- Official Instagram @roots_dance Card -->
        <div class="ig-banner-card">
          <div class="ig-banner-left">
            <div class="ig-gradient-orb" aria-hidden="true">
              <svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="#FFFFFF" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="2" width="20" height="20" rx="5" ry="5"></rect><path d="M16 11.37A4 4 0 1 1 12.63 8 4 4 0 0 1 16 11.37z"></path><line x1="17.5" y1="6.5" x2="17.51" y2="6.5"></line></svg>
            </div>
            <div>
              <h3>
                公式Instagramでレッスンの雰囲気を公開中！
                <span class="ig-handle-badge">@roots_dance</span>
              </h3>
              <p>
                普段の練習風景や発表の様子をご覧いただけます。<br class="pc-br" />体験レッスンのご質問・お申し込みもDMからお気軽にどうぞ！
              </p>
            </div>
          </div>
          <a href="{IG_URL}" target="_blank" rel="noopener noreferrer" class="btn btn-ig">
            {IG_ICON_SVG}
            <span>Instagramを見る →</span>
          </a>
        </div>
      </div>
    </section>

    <!-- Locations, Capacity & Schedule -->
    <section id="schools" class="bg-soft-yellow">
      <div class="container">
        <div class="section-head">
          <span class="section-kicker">CLASS &amp; CAPACITY</span>
          <h2>クラス紹介・スケジュール<br class="sp-br" />（足立区 2拠点）</h2>
          <p>
            どちらも最寄り駅から徒歩3〜4分の通いやすいスタジオです。<br class="pc-br" />一人ひとりにしっかり目が届くよう、各スタジオの広さに合わせた定員制にしています。
          </p>
        </div>

        <div class="schools-grid">
          <article class="school-card umejima">
            <div class="school-head">
              <img class="school-head-img" src="{IMG['bg_lesson']}" alt="" aria-hidden="true" />
              <div class="school-head-veil" aria-hidden="true"></div>
              <div class="school-head-title">
                <small>UMEJIMA CLASS</small>
                <h3>梅島校</h3>
              </div>
              <span class="school-day-pill">土曜 10:00〜10:50</span>
            </div>
            <div class="school-body">
              <div class="info-row">
                <span class="info-label">対象年齢</span>
                <span class="info-val"><strong><span class="nw">年中〜小学3年生</span></strong>（未経験歓迎）</span>
              </div>
              <div class="info-row">
                <span class="info-label">定員</span>
                <span class="info-val"><strong>12名</strong><span class="capacity-badge">のびのび少人数制</span></span>
              </div>
              <div class="info-row">
                <span class="info-label">日時</span>
                <span class="info-val"><strong><span class="nw">月3回</span>・土曜日 <span class="nw">10:00〜10:50</span></strong>（50分）</span>
              </div>
              <div class="info-row">
                <span class="info-label">スタジオ</span>
                <span class="info-val"><strong>studio杭（スタジオクイ）</strong><br />東京都足立区梅田7-30-10</span>
              </div>
              <div class="info-row">
                <span class="info-label">アクセス</span>
                <span class="info-val">東武スカイツリーライン「梅島駅」<span class="nw">徒歩3分</span><br />梅島小・島根小・関原小・足立小エリアから好アクセス</span>
              </div>
              <a class="map-btn" href="https://maps.google.com/?q=東京都足立区梅田7-30-10" target="_blank" rel="noopener noreferrer">
                <svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2C8.13 2 5 5.13 5 9c0 5.25 7 13 7 13s7-7.75 7-13c0-3.87-3.13-7-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg>
                Googleマップで場所を見る →
              </a>
            </div>
          </article>

          <article class="school-card takenotsuka">
            <div class="school-head">
              <img class="school-head-img" src="{IMG['bg_hero']}" alt="" aria-hidden="true" />
              <div class="school-head-veil" aria-hidden="true"></div>
              <div class="school-head-title">
                <small>TAKENOTSUKA CLASS</small>
                <h3>竹ノ塚校</h3>
              </div>
              <span class="school-day-pill">日曜 10:00〜10:50</span>
            </div>
            <div class="school-body">
              <div class="info-row">
                <span class="info-label">対象年齢</span>
                <span class="info-val"><strong><span class="nw">年中〜小学3年生</span></strong>（未経験歓迎）</span>
              </div>
              <div class="info-row">
                <span class="info-label">定員</span>
                <span class="info-val"><strong>5名</strong><span class="capacity-badge">手厚い少人数クラス</span></span>
              </div>
              <div class="info-row">
                <span class="info-label">日時</span>
                <span class="info-val"><strong><span class="nw">月3回</span>・日曜日 <span class="nw">10:00〜10:50</span></strong>（50分）</span>
              </div>
              <div class="info-row">
                <span class="info-label">スタジオ</span>
                <span class="info-val"><strong>BUZZ竹ノ塚</strong><br />東京都足立区伊興3-18-19 NYビル3階</span>
              </div>
              <div class="info-row">
                <span class="info-label">アクセス</span>
                <span class="info-val">東武スカイツリーライン「竹ノ塚駅」西口 <span class="nw">徒歩4分</span><br />伊興小・西伊興小・東伊興小・竹の塚エリアから好アクセス</span>
              </div>
              <a class="map-btn" href="https://maps.google.com/?q=東京都足立区伊興3-18-19" target="_blank" rel="noopener noreferrer">
                <svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2C8.13 2 5 5.13 5 9c0 5.25 7 13 7 13s7-7.75 7-13c0-3.87-3.13-7-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg>
                Googleマップで場所を見る →
              </a>
            </div>
          </article>
        </div>
      </div>
    </section>

    <!-- Pricing & 5 Promises -->
    <section id="pricing" class="bg-white">
      <div class="container">
        <div class="section-head">
          <span class="section-kicker">PRICE &amp; PROMISE</span>
          <h2>わかりやすい安心の料金システム</h2>
          <p>
            「まずは気軽に始めて、長く楽しく続けられる」<br class="pc-br" />ご家庭にやさしいシンプルで明朗な価格設定にしています。
          </p>
        </div>

        <div class="pricing-grid">
          <div class="price-card">
            <span class="price-badge">まずはお試し</span>
            <div class="price-name">体験レッスン</div>
            <div class="price-num">0<small>円（無料）</small></div>
            <p class="price-desc">ポンポン無料貸出あり！<br />普段の動きやすい服装で参加OK</p>
          </div>

          <div class="price-card featured">
            <span class="price-badge">続けやすい月謝制</span>
            <div class="price-name">月謝（月3回）</div>
            <div class="price-num">4,500<small>円（税込）</small></div>
            <p class="price-desc">1レッスンあたり<span class="nw">1,500円</span>！<br />梅島校・竹ノ塚校 共通価格</p>
          </div>

          <div class="price-card">
            <span class="price-badge">当日入会特典</span>
            <div class="price-name">入会金</div>
            <span class="price-strike">通常 5,000円（税込）</span>
            <div class="price-num">0<small>円（無料）</small></div>
            <p class="price-desc">※体験当日のご入会で無料！<br />後日ご入会の場合は<span class="nw">5,000円</span></p>
          </div>
        </div>

        <div class="pompom-bar">
          <div>
            <strong>初回ポンポン購入費：<span class="nw">2,000円</span>（税込）</strong>
            <span>※ご入会時のみ、お子さま専用のマイポンポンをご購入いただきます（体験時は無料貸出）。</span>
          </div>
          <a href="#contact" class="btn btn-yellow" style="padding:11px 24px;font-size:0.88rem;">まずは無料体験してみる</a>
        </div>

        <div class="promises-box">
          <h3>保護者さまのための<br class="sp-br" />「安心の5つの約束」</h3>
          <div class="promises-grid">
            <div class="promise-item">
              <span class="promise-no">1</span>
              <div>
                <h4>無理な勧誘なし</h4>
                <p>体験後はお子さまの気持ちを最優先。<br class="pc-br" />強引な勧誘は一切行いません。</p>
              </div>
            </div>
            <div class="promise-item">
              <span class="promise-no">2</span>
              <div>
                <h4>お当番・役員ゼロ</h4>
                <p>保護者の係活動や当番制はゼロ。<br class="pc-br" />毎回の送迎だけで安心です。</p>
              </div>
            </div>
            <div class="promise-item">
              <span class="promise-no">3</span>
              <div>
                <h4>前月スケジュール共有</h4>
                <p>月3回の実施日は前月までにご案内。<br class="pc-br" />週末の予定が立てやすいです。</p>
              </div>
            </div>
            <div class="promise-item">
              <span class="promise-no">4</span>
              <div>
                <h4>少人数で目が届く指導</h4>
                <p>定員制のクラスで一人ひとりに寄り添い、<br class="pc-br" />未経験のお子さまも丁寧にサポート。</p>
              </div>
            </div>
            <div class="promise-item">
              <span class="promise-no">5</span>
              <div>
                <h4>スマホで気軽な連絡</h4>
                <p>お休み連絡やちょっとしたご相談も、<br class="pc-br" />スマホから気軽にメッセージで送れます。</p>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- Trial Steps & What to Bring -->
    <section id="trial-guide" class="bg-soft-pink">
      <div class="container">
        <div class="section-head">
          <span class="section-kicker">TRIAL GUIDE</span>
          <h2>体験レッスンから<br class="sp-br" />ご入会までの流れ</h2>
          <p>
            お申し込みはスマホから<span class="nw">約1分</span>。<br class="pc-br" />特別な準備なしで、初めての方でも迷わずご参加いただけます。
          </p>
        </div>

        <div class="trial-guide-grid">
          <div class="trial-photo-card">
            <img src="{IMG['card_trial']}" alt="ポンポンを持って体験レッスンを楽しみにしている笑顔の女の子" />
          </div>

          <div>
            <div class="steps-list">
              <div class="step-row">
                <span class="step-badge">STEP 01</span>
                <div>
                  <h4>フォームまたはInstagramから予約</h4>
                  <p>下のフォームで申込文を作成し、公式Instagram（@roots_dance）のDM等へお送りください。</p>
                </div>
              </div>
              <div class="step-row">
                <span class="step-badge">STEP 02</span>
                <div>
                  <h4>スタジオで50分の無料体験に参加</h4>
                  <p>ポンポンは無料でお貸しします。保護者さまも見学OK！明るい雰囲気をぜひ体感してください。</p>
                </div>
              </div>
              <div class="step-row">
                <span class="step-badge">STEP 03</span>
                <div>
                  <h4>気に入ったらご入会（当日入会金0円）</h4>
                  <p>体験当日のご入会で通常<span class="nw">5,000円</span>の入会金が無料！後日ゆっくり検討してからのご入会も可能です。</p>
                </div>
              </div>
            </div>

            <div class="bring-box">
              <h4>体験当日の持ち物チェックリスト</h4>
              <div class="bring-tags">
                <span class="bring-tag">✓ 動きやすい服装（普段着OK）</span>
                <span class="bring-tag">✓ 室内履き（上履き／スニーカー）</span>
                <span class="bring-tag">✓ 飲み物（水筒）</span>
                <span class="bring-tag">✓ 汗拭きタオル</span>
                <span class="bring-tag">★ ポンポン無料貸出</span>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- Column Page Section -->
    <section id="column" class="bg-white">
      <div class="container">
        <div class="section-head">
          <span class="section-kicker">COLUMN</span>
          <h2>保護者向けお役立ちコラム</h2>
          <p>
            「運動が苦手でも大丈夫？」「当日の持ち物は？」など、<br class="pc-br" />キッズチア選びに役立つ記事を koyori 監修でお届けします。
          </p>
        </div>

        {COLUMN_CARDS_HTML}
      </div>
    </section>

    <!-- FAQ -->
    <section id="faq" class="bg-soft-pink">
      <div class="container">
        <div class="section-head">
          <span class="section-kicker">Q &amp; A</span>
          <h2>よくあるご質問</h2>
        </div>

        <div class="faq-list">
          <div class="faq-item open">
            <button type="button" class="faq-btn" aria-expanded="true">
              <span class="faq-q-wrap"><span class="faq-q">Q</span><span>ダンスがまったく初めて・運動が苦手でも大丈夫ですか？</span></span>
              <svg class="faq-chevron" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round"><polyline points="6 9 12 15 18 9"/></svg>
            </button>
            <div class="faq-answer">
              はい、大歓迎です！ROOTSは「初めての習い事」に向けた少人数制クラス（梅島校12名・竹ノ塚校5名）です。リズム遊びや基本ポーズからゆっくり進めますので、運動が苦手なお子さまや人見知りのお子さまも安心してご参加いただけます。
            </div>
          </div>

          <div class="faq-item">
            <button type="button" class="faq-btn" aria-expanded="false">
              <span class="faq-q-wrap"><span class="faq-q">Q</span><span>体験レッスン当日の持ち物・服装を教えてください。</span></span>
              <svg class="faq-chevron" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round"><polyline points="6 9 12 15 18 9"/></svg>
            </button>
            <div class="faq-answer">
              動きやすい服装（Tシャツ・ズボン等）、室内履き（上履きや底を拭いたスニーカー）、お飲み物、汗拭きタオルをお持ちください。ポンポンは体験時に無料でお貸し出しいたします。
            </div>
          </div>

          <div class="faq-item">
            <button type="button" class="faq-btn" aria-expanded="false">
              <span class="faq-q-wrap"><span class="faq-q">Q</span><span>体験レッスン当日に必ず入会しないといけませんか？</span></span>
              <svg class="faq-chevron" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round"><polyline points="6 9 12 15 18 9"/></svg>
            </button>
            <div class="faq-answer">
              いいえ、無理な勧誘は一切いたしません。お子さまが「楽しい！」と感じて体験当日にご入会いただける場合は通常<span class="nw">5,000円</span>の入会金が無料になります。後日ゆっくりご検討いただいてからのご入会も可能です（入会金<span class="nw">5,000円</span>）。
            </div>
          </div>

          <div class="faq-item">
            <button type="button" class="faq-btn" aria-expanded="false">
              <span class="faq-q-wrap"><span class="faq-q">Q</span><span>月3回のレッスン日程はどのように決まりますか？</span></span>
              <svg class="faq-chevron" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round"><polyline points="6 9 12 15 18 9"/></svg>
            </button>
            <div class="faq-answer">
              前月までに翌月のレッスン実施日（3回分）をスケジュール表にてご案内いたします。月に1〜2回お休みの週末があるため、ご家族のお出かけや学校行事とも両立しやすいリズムです。
            </div>
          </div>

          <div class="faq-item">
            <button type="button" class="faq-btn" aria-expanded="false">
              <span class="faq-q-wrap"><span class="faq-q">Q</span><span>保護者のお当番や、練習の成果を発表する場はありますか？</span></span>
              <svg class="faq-chevron" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round"><polyline points="6 9 12 15 18 9"/></svg>
            </button>
            <div class="faq-answer">
              保護者さまのお当番や役員制度はありませんので、お忙しいご家庭も安心して通っていただけます。また、日々のレッスンで練習したダンスを披露できる場として、地域のお祭りなどに楽しく参加する機会も設けています。
            </div>
          </div>

          <div class="faq-item">
            <button type="button" class="faq-btn" aria-expanded="false">
              <span class="faq-q-wrap"><span class="faq-q">Q</span><span>下の子（弟・妹）を連れて見学しても大丈夫ですか？</span></span>
              <svg class="faq-chevron" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round"><polyline points="6 9 12 15 18 9"/></svg>
            </button>
            <div class="faq-answer">
              はい、もちろんです！ご家族みなさまでお気軽に見学にお越しください。スタジオ内での安全管理のため、小さなお子さまは保護者さまのお近くで見守っていただけますと幸いです。
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- Full-Bleed Photo-Backed Free Trial Form -->
    <section id="contact" class="contact-photo-sec has-bg-photo">
      <img class="sec-bg-img" src="{IMG['bg_studio']}" alt="" aria-hidden="true" />
      <div class="sec-bg-veil" aria-hidden="true"></div>

      <div class="container">
        <div class="section-head on-dark">
          <span class="section-kicker">FREE TRIAL</span>
          <h2>無料体験レッスンの<br class="sp-br" />お申し込み</h2>
          <p>
            まずはお気軽に教室の雰囲気を体験しに来てください！<br class="pc-br" />定員になり次第締め切りとなりますので、お早めにご予約ください。
          </p>
        </div>

        <div class="form-card">
          <form id="trialForm">
            <div class="form-grid">
              <div class="form-group">
                <label for="schoolSelect">ご希望の教室<span class="req">必須</span></label>
                <select id="schoolSelect" class="form-control" required>
                  <option value="">選択してください</option>
                  <option value="梅島校（土曜 10:00〜10:50／定員12名）">梅島校（土曜 10:00〜10:50／定員12名）</option>
                  <option value="竹ノ塚校（日曜 10:00〜10:50／定員5名）">竹ノ塚校（日曜 10:00〜10:50／定員5名）</option>
                  <option value="どちらも相談したい">どちらも相談したい</option>
                </select>
              </div>

              <div class="form-group">
                <label for="gradeSelect">お子さまの学年<span class="req">必須</span></label>
                <select id="gradeSelect" class="form-control" required>
                  <option value="">選択してください</option>
                  <option value="年中">年中</option>
                  <option value="年長">年長</option>
                  <option value="小学1年生">小学1年生</option>
                  <option value="小学2年生">小学2年生</option>
                  <option value="小学3年生">小学3年生</option>
                </select>
              </div>

              <div class="form-group">
                <label for="childName">お子さまのお名前（ひらがな）<span class="req">必須</span></label>
                <input type="text" id="childName" class="form-control" placeholder="例：はなこ" required />
              </div>

              <div class="form-group">
                <label for="parentName">保護者さまのお名前<span class="req">必須</span></label>
                <input type="text" id="parentName" class="form-control" placeholder="例：足立 太郎" required />
              </div>

              <div class="form-group full">
                <label for="contactInfo">ご連絡先（メールまたは電話番号）<span class="req">必須</span></label>
                <input type="text" id="contactInfo" class="form-control" placeholder="例：example@gmail.com" required />
              </div>

              <div class="form-group full">
                <label for="memo">ご質問・お子さまの様子など（任意）</label>
                <textarea id="memo" class="form-control" rows="3" placeholder="例：ダンスは初めてで少し緊張しやすいです／体験希望日について相談したいです"></textarea>
              </div>
            </div>

            <div class="form-submit">
              <button type="submit" class="btn btn-primary" style="min-width:260px;padding:16px 32px;font-size:0.98rem;">
                申込メッセージを作成する（無料）
              </button>
              <p style="font-size:0.8rem;color:var(--ink-500);margin-top:10px;">
                ※ボタンを押すと、公式Instagram（@roots_dance）のDM等へそのまま送れる申込文が作成されます。
              </p>
            </div>
          </form>

          <div class="form-result" id="formResult" aria-live="polite">
            <h3 style="font-size:1.04rem;color:var(--pink-600);margin-bottom:6px;">お申し込みメッセージが作成されました！</h3>
            <p style="font-size:0.86rem;color:var(--ink-700);">
              「1. メッセージをコピーする」を押したあと、公式Instagram（@roots_dance）のDMへ貼り付けて送信してください。
            </p>
            <div class="copy-preview" id="copyPreview"></div>
            <div style="display:flex;flex-wrap:wrap;gap:10px;">
              <button type="button" class="btn btn-yellow" id="copyBtn">1. メッセージをコピーする</button>
              <a href="{IG_URL}" target="_blank" rel="noopener noreferrer" class="btn btn-ig">
                {IG_ICON_SVG}
                <span>2. 公式Instagramへ送る</span>
              </a>
            </div>
          </div>

          <div style="margin-top:22px;padding-top:18px;border-top:1px dashed var(--line);display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:12px;">
            <span style="font-size:0.85rem;color:var(--ink-700);font-weight:700;">
              フォームを使わず、InstagramのDMから直接ご質問いただくことも可能です！
            </span>
            <a href="{IG_URL}" target="_blank" rel="noopener noreferrer" class="table-ig-link" style="font-size:0.88rem;">
              {IG_ICON_SVG}
              <span>@roots_dance を開く →</span>
            </a>
          </div>
        </div>
      </div>
    </section>

    <!-- Instructor Recruit & School Summary Table -->
    <section id="recruit" class="bg-white">
      <div class="container">
        <div class="recruit-box">
          <div>
            <span class="section-kicker" style="margin-bottom:8px;">INSTRUCTOR RECRUIT</span>
            <h3 style="font-size:1.22rem;font-weight:900;margin-bottom:10px;">キッズチア講師を募集しています<br class="sp-br" />（講師未経験OK）</h3>
            <p style="font-size:0.91rem;color:var(--ink-700);line-height:1.85;">
              梅島校（土曜）・竹ノ塚校（日曜）にて、子どもたちを笑顔にしてくれる講師の方を募集しています。プロ野球球団公式チア出身・<span class="nw">指導歴10年</span>の <strong>koyori による無料研修＆進行マニュアル</strong>があるため、講師デビューの方も安心です。集客・事務・スタジオ手配はすべて運営が担当します。
            </p>
            <div class="recruit-tags">
              <span class="recruit-tag">足立区周辺の方歓迎</span>
              <span class="recruit-tag">講師未経験OK</span>
              <span class="recruit-tag">koyoriの無料研修あり</span>
              <span class="recruit-tag">週1コマ〜相談OK</span>
            </div>
          </div>
          <div style="text-align:center;display:flex;flex-direction:column;gap:10px;">
            <button type="button" class="btn btn-outline" id="recruitToggleBtn" style="width:100%;">
              講師応募テンプレートを見る
            </button>
            <a href="{IG_URL}" target="_blank" rel="noopener noreferrer" class="btn btn-ig" style="width:100%;padding:12px 18px;font-size:0.86rem;">
              {IG_ICON_SVG}
              <span>Instagram DMで質問・応募</span>
            </a>
          </div>
          <div id="recruitTemplateBox" style="display:none;grid-column:1 / -1;background:#FFFFFF;border:1px solid var(--pink-100);border-radius:14px;padding:18px 20px;margin-top:4px;">
            <p style="font-weight:800;color:var(--pink-600);margin-bottom:8px;font-size:0.88rem;">
              下記の項目をコピーして、公式Instagram（@roots_dance）のDMへお気軽にお送りください。
            </p>
            <div class="copy-preview" id="recruitPreview">【ROOTS 講師応募・お問い合わせ】
■お名前：
■お住まいの最寄りエリア（例：足立区・梅島など）：
■ダンス・チア経験：
■希望クラス（土曜 梅島校／日曜 竹ノ塚校／両方）：
■ご質問など：</div>
            <div style="display:flex;flex-wrap:wrap;gap:10px;">
              <button type="button" class="btn btn-yellow" id="recruitCopyBtn" style="padding:10px 22px;font-size:0.86rem;">応募テンプレートをコピー</button>
              <a href="{IG_URL}" target="_blank" rel="noopener noreferrer" class="btn btn-ig" style="padding:10px 22px;font-size:0.86rem;">{IG_ICON_SVG} @roots_dance へDMを送る</a>
            </div>
          </div>
        </div>

        <div class="summary-table-wrap">
          <table class="summary-table" aria-label="スクール概要">
            <tbody>
              <tr>
                <th>スクール名</th>
                <td>キッズチアダンススクール ROOTS（ルーツ）</td>
              </tr>
              <tr>
                <th>対象年齢</th>
                <td><span class="nw">年中〜小学3年生</span>（未経験歓迎）</td>
              </tr>
              <tr>
                <th>教室・定員・時間</th>
                <td>
                  <strong>梅島校（<span class="nw">定員12名</span>）</strong>：<span class="nw">月3回</span> 土曜 <span class="nw">10:00〜10:50</span>（studio杭／東京都足立区梅田7-30-10）<br />
                  <strong>竹ノ塚校（<span class="nw">定員5名</span>）</strong>：<span class="nw">月3回</span> 日曜 <span class="nw">10:00〜10:50</span>（BUZZ竹ノ塚／東京都足立区伊興3-18-19 NYビル3階）
                </td>
              </tr>
              <tr>
                <th>料金</th>
                <td>
                  体験レッスン：無料（<span class="nw">0円</span>） ／ 月謝：<span class="nw">4,500円</span>（<span class="nw">月3回</span>・税込） ／ 入会金：体験当日<span class="nw">0円</span>（通常<span class="nw">5,000円</span>） ／ 初回ポンポン：<span class="nw">2,000円</span>
                </td>
              </tr>
              <tr>
                <th>発表の機会</th>
                <td>日頃の練習成果を披露できる地域のお祭りなどへの参加機会あり</td>
              </tr>
              <tr>
                <th>監修・研修コーチ</th>
                <td><strong>koyori</strong>（<span class="nw">プロ野球 球団公式</span><span class="nw">マスコットチアガール</span> <span class="nw">2016・2017年</span> ／ <span class="nw">キッズチア講師歴10年</span>）</td>
              </tr>
              <tr>
                <th>公式Instagram</th>
                <td>
                  <a href="{IG_URL}" target="_blank" rel="noopener noreferrer" class="table-ig-link">
                    {IG_ICON_SVG}
                    <span>@roots_dance</span>
                  </a>
                </td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>
    </section>
  </main>

  <!-- Footer -->
  <footer class="site-footer">
    <div class="container">
      <div style="display:inline-flex;align-items:center;gap:10px;margin-bottom:8px;">
        <div class="brand-mark" style="width:34px;height:34px;border-radius:10px;" aria-hidden="true">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none">
            <path d="M12 2.5L14.8 8.4L21.3 9.2L16.5 13.7L17.8 20.1L12 16.9L6.2 20.1L7.5 13.7L2.7 9.2L9.2 8.4L12 2.5Z" fill="#FFFFFF"/>
          </svg>
        </div>
        <span class="brand-name" style="color:#FFFFFF;font-size:1.25rem;">ROOTS（ルーツ）</span>
      </div>
      <p style="font-size:0.86rem;color:#D6C7D0;">東京都足立区 <span class="nw">梅島校（土曜）・</span><span class="nw">竹ノ塚校（日曜）</span><br class="sp-br" /><span class="eyebrow-sep">｜</span>対象：<span class="nw">年中〜小学3年生</span></p>
      <div>
        <a href="{IG_URL}" target="_blank" rel="noopener noreferrer" class="footer-ig-btn">
          {IG_ICON_SVG}
          <span>公式Instagram @roots_dance</span>
        </a>
      </div>
      <ul class="footer-nav">
        <li><a href="#reasons">特徴</a></li>
        <li><a href="#coach">監修コーチ</a></li>
        <li><a href="#flow">レッスン</a></li>
        <li><a href="#schools">教室・定員</a></li>
        <li><a href="#pricing">料金</a></li>
        <li><a href="#column">コラム</a></li>
        <li><a href="#faq">よくある質問</a></li>
        <li><a href="#contact">無料体験予約</a></li>
        <li><a href="#recruit">講師募集</a></li>
      </ul>
      <p class="footer-copy">&copy; 2026 キッズチアダンススクール ROOTS All Rights Reserved.</p>
    </div>
  </footer>

  <!-- Mobile Sticky Bottom CTA -->
  <div class="mobile-sticky-bar">
    <a href="{IG_URL}" target="_blank" rel="noopener noreferrer" class="btn btn-ig">{IG_ICON_SVG} Instagram</a>
    <a href="#contact" class="btn btn-primary">無料体験を予約（0円）</a>
  </div>

  {ARTICLE_MODAL_HTML}

  <script>{SHARED_SCRIPTS}</script>
</body>
</html>
"""

COLUMN_STANDALONE_HTML = f"""<!DOCTYPE html>
<html lang="ja">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>保護者向けコラム｜キッズチアダンススクール ROOTS（ルーツ）</title>
  <meta name="description" content="足立区のキッズチアダンススクールROOTS（ルーツ）の保護者向けお役立ちコラム。ダンス未経験・人見知りのお子さま、体験当日の持ち物、練習成果を披露する発表の魅力についてkoyori監修でわかりやすく解説。" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Plus+Jakarta+Sans:wght@700;800&family=Zen+Maru+Gothic:wght@700;900&display=swap" rel="stylesheet" />
  <style>{SHARED_CSS}</style>
</head>
<body>
  <div class="top-bar">
    <span class="top-pill">COLUMN</span>キッズチアダンススクール ROOTS（ルーツ）<br class="sp-br" />保護者向けお役立ちコラム
  </div>
  <section class="has-bg-photo" style="padding:60px 0 52px;color:#FFFFFF;">
    <img class="sec-bg-img" src="{IMG['bg_stage']}" alt="" aria-hidden="true" />
    <div class="sec-bg-veil" style="background:linear-gradient(105deg, rgba(28,12,24,0.88), rgba(146,24,68,0.76));" aria-hidden="true"></div>
    <div class="container">
      <div class="section-head on-dark" style="margin-bottom:0;">
        <span class="section-kicker">ROOTS COLUMN</span>
        <h2>保護者向けお役立ちコラム</h2>
        <p>
          キッズチア講師歴<span class="nw">10年</span>・koyori監修。<br class="pc-br" />はじめての習い事選びや体験レッスンの準備に役立つ記事をまとめました。
        </p>
      </div>
    </div>
  </section>
  <main style="padding:56px 0 76px;">
    <div class="container">
      {COLUMN_CARDS_HTML}
    </div>
  </main>
  {ARTICLE_MODAL_HTML}
  <script>{SHARED_SCRIPTS}</script>
</body>
</html>
"""

with open(os.path.join(OUT_DIR, "index.html"), "w", encoding="utf-8") as f:
    f.write(INDEX_HTML)
if not WEB_MODE:
    with open(os.path.join(OUT_DIR, "index_コピペ用.txt"), "w", encoding="utf-8") as f:
        f.write(INDEX_HTML)
with open(os.path.join(OUT_DIR, "column.html"), "w", encoding="utf-8") as f:
    f.write(COLUMN_STANDALONE_HTML)
if not WEB_MODE:
    with open(os.path.join(OUT_DIR, "column_コピペ用.txt"), "w", encoding="utf-8") as f:
        f.write(COLUMN_STANDALONE_HTML)

print(f"Built index.html: {len(INDEX_HTML):,} bytes")
print(f"Built column.html: {len(COLUMN_STANDALONE_HTML):,} bytes")
