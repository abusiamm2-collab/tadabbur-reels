---
name: m8
description: "M8: Mohammed's Quran recitation reels for his page تدبّر: Minshawi audio per ayah, big gold word + glass card, cover, caption + hashtags, and the automatic 3-a-day Facebook publishing via GitHub + Windsor."
---

# M8 — تدبّر (Quran recitation reels, second page)

Same workflow and background rules as M7 (القرآن نور القلوب), but its own look (big word + glass card, light dimming, identity row under the card, below) and its own identity: page name تدبّر, its own logo, its own hashtags, file prefix TDB_. Never mix the two pages (no القرآن نور القلوب name, logo or hashtag in an M8 reel).

Separate from M2/DHIKR and from M7: no DHIKR signature, no logo end card, no characters, no drawings. Reply **only** in Jordanian Arabic (never English, even short notes), short, mobile-friendly.

## THE MOST IMPORTANT RULE: background consistency
- Use **at most 3 background videos** per reel, and they must be **one visual family**: all mountains, or all sea, or all clouds/sky, or all rain/green, or all night/stars, or all desert. Never mix families (no mountain → leaves → sea).
- Inside the family, the clips should flow like one place and one light: e.g. mountains in fog before dawn → sun rising over a sea of clouds → golden peak; or calm dawn shore → purple sky over the sea → sunset waves.
- Pick the family from the meaning of the recited ayat (heaviness/dua → mountains & fog to sunrise; tranquility, mercy, love → sea; mercy/forgiveness/revival → rain & green; signs of creation/night → stars & night sky; patience/journey → desert). Match each clip to its phrase, and change clip only on a phrase or page change.
- Real footage only (no cartoons). No people, faces, couples, animals or pets, no boats/cities/text/watermarks, nothing claiming to show Paradise, Hell or the unseen, no religious symbols of other faiths, no AI-generated tags. Check every chosen clip visually (contact sheet) before using it.
- Prefer vertical clips (2160x3840 / 1440x2560 / 1080x1920). Landscape clips are center-cropped to 9:16 (set cx to keep the sun/peak in frame).

## Look (approved Dec 2026: big word + glass card, light dimming "version 3", layout "solution 2")
- 1080x1920, 30 fps. Full-bleed real video with **light dimming only**: no overall dim, soft top and bottom gradients (never full black), soft local shades behind the surah name, the big word and the page-name row. Keep footage colours alive; no extra darkening unless Mohammed asks.
- **Facebook safe zones:** the top ~190 px (Reels bar), the bottom ~420 px (caption, page name, follow) and the right edge from y ~1050 (like/comment/share) are covered while watching. Nothing important goes there; the bottom stays footage only.
- **Order (approved for adab):** the Quran comes first and nothing of the page identity sits above it. Top to bottom: surah name → big word → glass card → page-identity row.
- Surah name (y 250): Reem Kufi 46 gold (#E8C478) between thin gold lines with small 8-point stars.
- **Big word** (y 720): the word being recited, Scheherazade New Bold 170 (shrinks to fit 900 px), gold, with a soft dark halo; words crossfade 0.2 s with a small rise; the last word stays (with the ayah marker beside it when the ayah ends).
- **Glass card** (x 70-1010, y 1000-1350, radius 40, thin white edge) blurring the live video under it: current page, 2 lines, Scheherazade New Bold 60; not-yet-recited words faded 38 %, current word gold, recited words cream; new page on each phrase/waqf with 0.25 s crossfade; progress dots at the card's bottom, one per word.
- Ayah end marker (U+06DD via ayah_mark(n), never typed) in gold, only after the last word of a fully recited ayah. If the clip stops mid-ayah, no marker.
- **Page-identity row** (y 1440, just under the card): thin gold line, Facebook mark (quiet white), page name 'تدبّر' in Scheherazade New Bold 38 (clear Naskh; Mohammed rejected Aref Ruqaa), small gold star, thin gold line, then the logo medallion (assets/page_logo.png, 92 px circle with a thin gold ring) on the right. On every frame. **No logo/end scene.** The last 0.5 s fades to black.
- **Cover (every video):** `make_cover` builds it from the reel's own footage: surah name, a short exact phrase of the ayah (3-7 tokens that carry its message, e.g. «وَلَا تَا۟يْـَٔسُوا۟ مِن رَّوْحِ ٱللَّهِ») big in gold with balanced line breaks, a small gold ornament, and the identity row. Set `cover_text`, `cover_lead: 0.5` and `cover_out` in job.json: render() shows the cover for the first 0.5 s (audio delayed by the same amount) and fades into the reel, so Facebook takes it as the thumbnail, and saves it as a JPG to send with the video. `python3 m8lib.py job.json cover` makes only the cover image for checking.
- Never write a reciter or source name on screen.

## Quran text rules (non-negotiable)
- Identify the surah and ayat from the transcript, then take the text **verbatim** from api.alquran.cloud (edition quran-uthmani): `https://api.alquran.cloud/v1/ayah/{surah}:{ayah}/quran-uthmani`. Never type ayat from memory, never paraphrase or "correct".
- Cut the API text to exactly the recited words (the reel may start or stop mid-ayah). Use `tokens()` so waqf marks (ۖ ۚ ۗ …) stay glued to their word.
- Map recited words to tokens one-to-one (whisper word count must match the token count; if not, re-check which words were recited). If a word is unclear, ask Mohammed.
- In the Instagram caption, write the ayah in plain imla'i spelling (no Uthmani symbols) inside ﴿ ﴾ so it reads correctly everywhere and is searchable.

## Workflow (every M8 reel)
0. **Setup**: write the library below to `m8lib.py` in the working folder and copy `assets/page_logo.png` from this skill's base directory next to it as `page_logo.png` (the medallion is skipped if the file is missing, so always copy it).
1. **Pick the ayah + audio (no link needed).** Two ways in:
   - **He asks for an ayah or says "random/عشوائي"**: first read the memory file `/areas/tadabbur-page.md` (section "Ayat already made (M7 + M8)") and **never pick an ayah already listed there** (it includes M7 ayat too). For a random pick, choose from the pool below with `random.choice`, skipping used ones; keep it only if the Minshawi audio is 6-40 s, else pick again.
     Pool (standalone, reflective): 2:45 2:152 2:153 2:156 2:201 2:216 3:8 3:139 3:173 3:185 6:162 7:56 9:51 10:62 11:115 12:86 13:28 14:7 14:41 15:98 16:97 17:80 18:46 20:46 20:130 21:83 21:87 23:115 25:74 26:80 27:62 28:24 29:69 33:41 35:15 39:10 39:53 40:44 40:60 50:16 51:56 57:20 59:10 67:2 93:5 112:1 3:26 3:190 3:200 4:28 6:59 7:205 8:46 10:57 13:11 14:34 16:18 16:128 18:10 20:25 20:114 22:46 23:1 24:35 31:17 33:70 35:2 39:9 41:30 42:30 47:7 49:10 49:13 55:60 57:4 64:11 65:2 65:3 73:8 76:9 87:17 89:27 94:5 103:3
     Audio = real recording, ayah by ayah (never generated): `https://everyayah.com/data/Minshawy_Murattal_128kbps/SSSAAA.mp3` (3-digit surah + 3-digit ayah, e.g. 002186). Fallbacks in order: `https://cdn.islamic.network/quran/audio/128/ar.minshawi/N.mp3` (N = ayah number counted across the whole Quran, from api.alquran.cloud `data.number`), then Alafasy `https://everyayah.com/data/Alafasy_128kbps/SSSAAA.mp3`. Several ayat in one reel: download each and concat with ffmpeg. Use the mp3 as `audio` in job.json. These hosts (everyayah.com, cdn.islamic.network) are in his allowed domains; if a download is refused by the network, tell him in one line to add the host under Settings > Capabilities on claude.ai in a browser.
   - **He sends a Facebook/Instagram reel link**: download with yt-dlp (`pip install --break-system-packages yt-dlp`): `yt-dlp -q -o 'reel.%(ext)s' URL`. The audio is used as is; the original video is never shown. Remind him once, briefly, that the right to use the recitation is his responsibility, only if the clip shows another page's watermark.
   - **After delivering**, append the ayah (e.g. `2:186`) to the "Ayat already made" line in `/areas/tadabbur-page.md` with the memory tools (read it first for the version), so the next pick never repeats it.
2. **Transcribe** (timing rules learned on real reels):
   - Use the script below (`whisper_words.py`), then print an RMS envelope (50 ms windows, threshold ~6-8 % of max, as rows of #/. per second) and compare.
   - The first word starts at the first sound (Minshawi files have ~0.6-1 s of silence), never 0.0.
   - Whisper often gives slow murattal words late; a long silence (> 0.3 s) means the next word starts right after it.
   - A very short gap (50-150 ms) inside continuous sound is usually the closure of a stop letter (ق ك ت د ب ط ج) at the start of a word: move that word's start onto the gap's end when whisper's time is within ~0.7 s.
   - Whisper may split one Uthmani token (يَٰبَنِىَّ → يا + بني) or merge two: always end with exactly one start per Uthmani token, increasing.
   - Use the waqf marks (ۖ ۗ ۚ) and pauses for page breaks.
   ```python
   # whisper_words.py — word timings from a.wav (16 kHz mono)
   import soundfile as sf, json
   from faster_whisper import WhisperModel
   a, sr = sf.read('a.wav', dtype='float32')
   m = WhisperModel('large-v3', device='cpu', compute_type='int8')
   segs, _ = m.transcribe(a, language='ar', word_timestamps=True, beam_size=5)
   W = []
   for s in segs:
       print(s.text)
       for w in s.words: W.append([w.word.strip(), round(w.start, 2), round(w.end, 2)])
   json.dump(W, open('words.json', 'w'), ensure_ascii=False); print(W)
   ```
   Original note:  ffmpeg → 16 kHz mono wav; faster-whisper large-v3 (`language='ar', word_timestamps=True, beam_size=5`), load audio via soundfile as a numpy array. Recitations stretch words (madd), so check starts against an RMS energy envelope (50 ms windows) and move word starts onto the real onsets after pauses; the first word starts at the first sound, not 0.0.
3. **Text**: fetch the Uthmani text (rule above), build tokens, starts (one per token), last_end (end of the last word), pages (2 lines each, ~2-5 words per line, break at waqf marks and meaning), marks for completed ayat.
4. **Footage**: Pixabay API. The key is NOT stored here (this repo is public): take it from the scheduled task prompt, or ask Mohammed for it; at setup write it to `.pixabay_env` as `PIXABAY_KEY=...` and read it from there (never print it in replies or commit it). Search `https://pixabay.com/api/videos/?key=KEY&q=...&safesearch=true&per_page=30`, filter tags (no people/animals/boats/city/text/ai generated), choose one family and 1-3 clips (one clip for the whole reel is fine), **prefer vertical 4K clips (2160x3840)** — they look clearly sharper than cropped landscape; use landscape 4K only when no vertical clip of the family exists. Exclude CGI/stylized/cartoon-looking clips (fake light beams, painted trees) and clips with man-made objects or possible people anywhere in frame (benches, bins, fences up close, parks) — check full-size frames, not only thumbnails. Download for sharpness: a vertical clip needs ≥1920 px height (`videos.medium` if it is, else `large`); a landscape clip must be the 4K `large` version (3840x2160) so the 9:16 crop is ≥1080 px wide — never crop a 2560 or 1920 landscape clip (it gets upscaled and looks soft, and Facebook flags it as low resolution), make a contact sheet (ffmpeg fps=0.5 tile) and look at it. Needs pixabay.com, cdn.pixabay.com in his allowed domains (already added).
5. **Background**: `build_bg(clips, dur, 'bg.mp4')` with scene changes on page/phrase starts. dur = last_end + ~0.6 s.
6. **Check**: write job.json and run `python3 m8lib.py job.json check`, look at the frames (one per page): text readable, highlight on the right word, dots correct, no people in frame. Fix, then render: `python3 m8lib.py job.json`.
7. **Quality**: output is 1080x1920, H.264 High 4.2, CRF 15 slow (≈18-27 Mbps with moving 4K footage; verify with ffprobe before sending), bt709, 30 fps (render() does this). Tell Mohammed once, if he reports low resolution on Facebook: upload the downloaded MP4 directly (not via WhatsApp), and in the Facebook app turn on Settings > Media > Upload HD video.
8. **Deliver** with SendUserFile: the MP4 (name like `TDB_rum21_v1.mp4`) **and its cover JPG**, then log the ayah in memory (step 1) and in the repo's `state/used.txt`. **Every single video, including every re-render or new version (v2, v3…), comes with the caption + hashtags in the same reply** — Mohammed asked never to forget this. Give them ready to copy in a code block, nothing else except a one-line note if something needs his action. A video sent without its caption block is an incomplete delivery.

## Permissions this skill needs (also in the repo: skills/الأذونات.md)
- **Allowed domains** (claude.ai in a browser → Settings → Capabilities): pixabay.com, cdn.pixabay.com, everyayah.com, cdn.islamic.network, api.alquran.cloud, raw.githubusercontent.com, github.com, huggingface.co (Whisper model), pypi.org.
- **Connectors**: Windsor.ai Social Media with `facebook_organic` on page تدبّر (account 1465711363295484) and Write actions on; GitHub push access to abusiamm2-collab/tadabbur-reels (add_repo).
- **Pixabay key**: private; never in the public repo.
- **Scheduled task**: «تدبّر — نشر ريل تلقائي (10 / 2 / 6)», automatic approval (Mohammed asked: no approval per video), push notification after each run, cloud only.

## Decisions log (what Mohammed chose, and why — do not undo without asking)
- Look = test styles 6 + 7 merged (big gold word in the middle + full ayah in a frosted glass card); chosen from 10 style options.
- Page name font = clear Naskh (Aref Ruqaa rejected: «تدبّر» was not readable).
- Dimming = "version 3": light, footage colours alive (the heavy M7-style dimming hid the footage).
- Layout = "solution 2": out of respect for the Quran nothing of the page identity sits above the Quran text; identity row with a larger logo circle (92 px) under the card; all inside Facebook's safe zones.
- Background = M7 rules (max 3 clips, ONE visual family; he rejected a grey misty field that broke the family), vertical 4K first (he noticed M7 looked sharper → it used vertical clips).
- Audio = Minshawi murattal recordings fetched directly per ayah (real recordings, not generated); reel links still accepted.
- Every ayah new (log in memory + repo state/used.txt), every video with cover + caption + hashtags, replies only in Jordanian Arabic.
- Publishing = automatic, 3 a day at 10:00 / 14:00 / 18:00 Amman, prepared one slot ahead.

## Automatic publishing (Facebook page تدبّر) — set up Dec 2026
Mohammed asked for **3 reels a day at 10:00, 14:00 and 18:00 (Asia/Amman), published automatically with no approval per video**, each on a new ayah, each prepared well before its slot, each with a cover and caption.
- Scheduled task «تدبّر — نشر ريل تلقائي (10 / 2 / 6)» (trigger trig_01NfJUL5vGmXRf8uXkaVA6iq) runs in the cloud; no laptop needed.
- Hosting: public GitHub repo **abusiamm2-collab/tadabbur-reels** (attach with add_repo, push access). Branch `media` only ever holds the next queued video (orphan commit, force-pushed, so the repo stays small); Facebook downloads it from `https://raw.githubusercontent.com/abusiamm2-collab/tadabbur-reels/media/v/<file>.mp4`. GitHub releases are not allowed from these sessions; files must stay under 100 MB (re-encode with -crf 17 if > 95 MB). The Google Drive connector refuses files over ~7 MB, so it is not used.
- Publishing: Windsor.ai Social Media connector, `facebook_organic`, account `1465711363295484` (تدبّر), action `create_reel` with `video_url` + `description` (= caption). Reels cannot be scheduled through the API, so the task publishes at the slot.
- State lives in the repo's main branch: `AUTOPUBLISH.md` (the full run procedure), `tools/` (m8lib.py, page_logo.png, whisper_words.py), `state/used.txt` (all ayat made, M7 + M8), `state/clips_used.txt` (Pixabay clip ids already used), `state/queue.json` (the prepared video waiting for the next slot). Each run: publish the queued video → log it → prepare the next one and queue it. If the queue is empty, make one on the spot.
- The Pixabay key is never written into the public repo; it is in the scheduled task's prompt.
- When a manual M8 video is made in chat, also add its ayah to `state/used.txt` (and the memory file) so the automation never repeats it. To change the library, update both this skill and `tools/m8lib.py` in the repo.

## Caption + hashtags (MANDATORY with every video, never skip)
```
﴿الآية بالإملاء العادي﴾

سطر أو سطرين قصيرين عن معنى الآية أو فضلها (بدون مبالغة، وأي حديث يكون صحيح ومنسوب لمصدره) + دعوة بسيطة للتفاعل (اكتب آمين / شاركها / منشن)

#تدبر #قرآن_كريم #سورة_X #هاشتاق_موضوع #هاشتاق_موضوع
```
- Exactly 5 hashtags, the first is always #تدبر, then #قرآن_كريم, the surah, and two topic tags (e.g. #تلاوة_خاشعة #راحة_نفسية #خواتيم_البقرة).
- Only cite a hadith if it is authentic and you name the source (e.g. البخاري ومسلم).

## job.json
```json
{"tokens": [...], "starts": [0.3, 0.52, ...], "last_end": 19.48,
 "pages": [[[0,1,2,3],[4,5,6]], [[7],[8,9]], [[10,11],[12,13]]],
 "marks": {"13": "۝٢١"}, "surah": "سورة الروم",
 "bg": "bg.mp4", "audio": "reel.mp4", "out": "TDB_rum21_v1.mp4", "dur": 20.1, "check_times": [3, 9.5, 18.5]}
```
`marks` keys are token indexes (as strings); use `ayah_mark(n)` to build the marker. Leave `marks` empty when the recitation stops mid-ayah.

## Reference reels
- الفرقان 63 (full ayah, marker ۝٦٣): "sun through forest trees" family — green forest path with sun → light beams through the forest → golden sun behind trees (Pixabay 178711 src 8s cx .62, 103195 src 4s cx .3, 61228 src 4s cx .45). Mohammed asked to replace a grey misty open field that broke the family: check every clip against the other two, not just the theme word.
- الأعراف 23 (reel link): sea at sunset, all vertical 4K — calm pink dusk shore → orange sunset waves → sun setting over open sea (243525 src 2, 216199, 264197).
- الإسراء 24 (reel link): one vertical 4K clip for the whole reel — golden autumn sunbeams through trees (189575 src 2). 228930 was rejected: bench, bin and a possible person in frame.
- يوسف 87 (random pick, published to the page as the first auto test): lake with the sun breaking through — sunrise over a misty lake → storm clouds parting over a still lake (203511, 335200), vertical 4K, cover «وَلَا تَا۟يْـَٔسُوا۟ مِن رَّوْحِ ٱللَّهِ».
- آل عمران 173 (queued): rocks standing against waves — foggy storm on a rocky coast → rock island under a brighter sky for «حسبنا الله ونعم الوكيل» (197525, 309911).
- البقرة 186 (random pick, Minshawi audio from everyayah): "light breaking through clouds" — clouds and light reflected on a still lake → above the clouds at sunrise (317665, 326199 src 2), vertical 4K. 337104 rejected (CGI light beam).
- From M7 (same families apply): البقرة 286 mountains (30850, 7127, 153821); الروم 21 sea (207754, 223551, 173747). If a clip was already used in an M7 reel for the same ayat, pick different clips.

## Library (write to m8lib.py in the working folder at the start of every job)
```python
"""M8 library (تدبّر). Pillow + numpy + ffmpeg. Fonts download on first use from GitHub google/fonts."""
import os, json, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
CR = (250, 244, 228); GDH = (232, 196, 120)
PAGE = 'تدبّر'
LOGO = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'page_logo.png')   # copied from the skill's assets/ folder
FD = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts')
_SRC = {'ScheherazadeNew-Bold.ttf': 'scheherazadenew/ScheherazadeNew-Bold.ttf', 'ReemKufi.ttf': 'reemkufi/ReemKufi%5Bwght%5D.ttf',
        'ArefRuqaa-Bold.ttf': 'arefruqaa/ArefRuqaa-Bold.ttf'}
_fc = {}
def F(name, size, wght=None):
    p = os.path.join(FD, name)
    if not os.path.exists(p):
        os.makedirs(FD, exist_ok=True)
        subprocess.run(['curl', '-sL', '-o', p, 'https://raw.githubusercontent.com/google/fonts/main/ofl/' + _SRC[name]], check=True)
    k = (name, int(size), wght)
    if k not in _fc:
        f = ImageFont.truetype(p, int(size), layout_engine=ImageFont.Layout.RAQM)
        if wght:
            try: f.set_variation_by_axes([wght])
            except Exception: pass
        _fc[k] = f
    return _fc[k]
Q = lambda s: F('ScheherazadeNew-Bold.ttf', s)          # Quran text (renders Uthmani + waqf marks correctly)
def wl(f, s): return f.getlength(s, direction='rtl', language='ar')
def ease(x): x = max(0., min(1., x)); return x * x * (3 - 2 * x)
def star8(d, x, y, s, col):
    d.polygon([(x, y - s), (x + s * .3, y - s * .3), (x + s, y), (x + s * .3, y + s * .3), (x, y + s), (x - s * .3, y + s * .3), (x - s, y), (x - s * .3, y - s * .3)], fill=col)

WAQF = set(chr(c) for c in range(0x06D6, 0x06DD))
def tokens(text):
    """split Uthmani text into word tokens; a standalone waqf mark is glued to the previous word with a no-break space"""
    out = []
    for w in text.split(' '):
        if out and all(ch in WAQF for ch in w): out[-1] += ' ' + w
        else: out.append(w)
    return out
def ayah_mark(n): return chr(0x06DD) + str(n).translate(str.maketrans('0123456789', '٠١٢٣٤٥٦٧٨٩'))

def fb_mark(im, cx, cy, r):
    """Facebook mark, quiet version: thin white ring with a white 'f' inside (drawn 4x and downscaled for smooth edges)"""
    k = 4; n = 2 * r * k; m = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(m)
    d.ellipse((k, k, n - 1 - k, n - 1 - k), outline=(255, 255, 255, 235), width=int(2.2 * k))
    try: f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', int(r * 1.3 * k))
    except Exception: f = ImageFont.load_default()
    d.text((n * .54, n * .56), 'f', font=f, fill=(255, 255, 255, 235), anchor='mm')
    m = m.resize((2 * r, 2 * r), Image.LANCZOS); im.alpha_composite(m, (int(cx - r), int(cy - r)))

def page_badge(d=120):
    """the page's own logo as a round medallion: circle crop, thin gold ring, soft shadow"""
    logo = Image.open(LOGO).convert('RGB'); k = 3; n = d * k
    m = Image.new('L', (n, n), 0); ImageDraw.Draw(m).ellipse((0, 0, n - 1, n - 1), fill=255); m = m.resize((d, d), Image.LANCZOS)
    im = logo.resize((d, d), Image.LANCZOS).convert('RGBA'); im.putalpha(m)
    out = Image.new('RGBA', (d + 16, d + 16), (0, 0, 0, 0)); sh = Image.new('RGBA', out.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).ellipse((4, 6, d + 12, d + 14), fill=(0, 0, 0, 120)); out.alpha_composite(sh.filter(ImageFilter.GaussianBlur(4)))
    out.alpha_composite(im, (8, 8)); ImageDraw.Draw(out).ellipse((6, 6, d + 9, d + 9), outline=GDH + (255,), width=3); return out

def static_layer(surah):
    """dark gradient (top for the surah name, bottom for the text) + surah name + page name at the bottom"""
    a = np.zeros((H, W), np.uint8); ys = np.arange(H)
    # approved dimming "version 3": no overall dim, soft top + bottom gradients, plus two soft local shades:
    # an oval behind the big word (y 880) and a band behind the logo/page name (y 1790)
    g = np.clip((ys - 1300) / 620, 0, 1) * 150 + np.clip(1 - ys / 600, 0, 1) * 150
    a[:] = np.clip(g, 0, 255)[:, None].astype(np.uint8); L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); L.putalpha(Image.fromarray(a))
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    sh = np.clip(1 - np.sqrt(((xx - W / 2) / 520) ** 2 + ((yy - 720) / 210) ** 2), 0, 1) ** 1.4 * 95 + np.exp(-((yy - 260) / 120) ** 2) * 90 + np.exp(-((yy - 1440) / 80) ** 2) * 120
    SH = Image.new('RGBA', (W, H), (0, 0, 0, 0)); SH.putalpha(Image.fromarray(np.clip(sh, 0, 255).astype(np.uint8))); L = Image.alpha_composite(SH, L)
    d = ImageDraw.Draw(L); f = F('ReemKufi.ttf', 46, 600); tw = wl(f, surah)
    d.text((W / 2, 250), surah, font=f, fill=GDH + (255,), anchor='mm', direction='rtl', language='ar')
    for s in (-1, 1):
        x0 = W / 2 + s * (tw / 2 + 20); d.line((x0, 254, x0 + s * 70, 254), fill=GDH + (255,), width=2); star8(d, x0 + s * 80, 254, 6, GDH + (255,))
    # page name with a small gold star on its right and the Facebook mark on its left
    fs = Q(38); pw = wl(fs, PAGE); y = 1440; r = 17; gapx = 14   # clear Naskh (Ruqaa was hard to read for تدبّر); pw = wl(fs, PAGE); y = 1440; r = 17; gapx = 14
    total = 22 + gapx + pw + gapx + 2 * r; xr = W / 2 + total / 2
    star8(d, xr - 11, y + 2, 10, GDH + (255,)); xt = xr - 22 - gapx - pw / 2
    d.text((xt, y), PAGE, font=fs, fill=CR + (255,), anchor='mm', direction='rtl', language='ar')
    cx = xt - pw / 2 - gapx - r; fb_mark(L, cx, y + 2, r)
    for s, x0 in ((1, xr + 14), (-1, cx - r - 14)): d.line((x0, y + 4, x0 + s * 56, y + 4), fill=GDH + (255,), width=2)
    # page logo medallion centred between the progress dots and the page name (approved position 4)
    if os.path.exists(LOGO): b = page_badge(92); L.alpha_composite(b, (int(xr + 80), 1442 - b.height // 2))   # approved layout 'solution 2': nothing of the page identity sits above the Quran text   # logo circle at the top, above the page name (out of Facebook's bottom UI)
    return L

BOX = (70, 1000, 1010, 1350)   # frosted glass card (x0, y0, x1, y1)
def _rmask(w, h, r=40):
    k = 3; M = Image.new('L', (w * k, h * k), 0); ImageDraw.Draw(M).rounded_rectangle((0, 0, w * k - 1, h * k - 1), r * k, fill=255)
    return M.resize((w, h), Image.LANCZOS)
_CM = {}
def glass(im):
    """frosted glass card: blur the live video under the card (quarter size), darken, rounded mask, thin white edge"""
    x0, y0, x1, y1 = BOX; w, h = x1 - x0, y1 - y0
    if 'm' not in _CM: _CM['m'] = _rmask(w, h)
    c = im.crop(BOX).convert('RGB').resize((w // 4, h // 4), Image.BILINEAR).filter(ImageFilter.GaussianBlur(6)).resize((w, h), Image.BILINEAR).convert('RGBA')
    c.alpha_composite(Image.new('RGBA', (w, h), (20, 20, 24, 110))); im.paste(c, (x0, y0), _CM['m'])
    ImageDraw.Draw(im).rounded_rectangle(BOX, 40, outline=(255, 255, 255, 90), width=2)

def text_layer(t, J, big_y=720, big=170, size=60):
    """M8 look (styles 6+7): the word being recited big and gold in the middle of the screen,
    the current page (2 lines) small inside the glass card with the same highlight, dots at the card's bottom.
    J: tokens, starts (one per token), last_end, pages = [[line_token_idx, ...], [...]], marks = {"token_idx": "۝٢١"}."""
    tok, st, pages, marks = J['tokens'], J['starts'], J['pages'], J.get('marks', {})
    last_end = J.get('last_end', st[-1] + 1)
    L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    # big current word (crossfade + small rise between words; the last word stays to the end)
    for i, s in enumerate(st):
        e = st[i + 1] if i + 1 < len(st) else 1e9
        a = ease((t - s) / .2) * (1 - ease((t - e) / .2))
        if a <= 0: continue
        w = tok[i] + ((' ' + marks[str(i)]) if str(i) in marks else '')
        sz = big
        while wl(Q(sz), w) > 900 and sz > 90: sz -= 10
        fb = Q(sz); y = big_y + (1 - a) * 24
        g = Image.new('RGBA', (W, 420), (0, 0, 0, 0))   # soft dark halo so the gold word reads on bright fog/sky
        ImageDraw.Draw(g).text((W / 2, 210), w, font=fb, fill=(0, 0, 0, int(170 * a)), anchor='mm', direction='rtl', language='ar', stroke_width=10)
        L.alpha_composite(g.resize((W // 4, 105)).filter(ImageFilter.GaussianBlur(5)).resize((W, 420), Image.BILINEAR), (0, int(y - 210)))
        d.text((W / 2 + 3, y + 5), w, font=fb, fill=(0, 0, 0, int(150 * a)), anchor='mm', direction='rtl', language='ar')
        d.text((W / 2, y), w, font=fb, fill=GDH + (int(255 * a),), anchor='mm', direction='rtl', language='ar')
    # page inside the card
    f = Q(size); sp = wl(f, ' '); cy = (BOX[1] + BOX[3]) / 2 - 22
    for pi, pg in enumerate(pages):
        p0 = 0.0 if pi == 0 else st[pg[0][0]] - .18; p1 = st[pages[pi + 1][0][0]] - .18 if pi + 1 < len(pages) else 1e9
        a = (ease((t - p0) / .25) if pi else 1) * (1 - ease((t - p1 + .25) / .25))
        if a <= 0: continue
        lh = size * 1.75; y = cy - lh * (len(pg) - 1) / 2 + (1 - a) * 12
        for ln in pg:
            row = []
            for i in ln:
                row.append((tok[i], i))
                if str(i) in marks: row.append((marks[str(i)], None))
            ws = [wl(f, w) for w, _ in row]; x = W / 2 + (sum(ws) + sp * (len(row) - 1)) / 2
            prev = None
            for (w, i), wd in zip(row, ws):
                if i is None: c, al = GDH, ease((t - st[prev] - .3) / .3)   # ayah marker appears only once its last word is recited
                else:
                    prev = i
                    s = st[i]; e = st[i + 1] if i + 1 < len(st) else last_end
                    on = ease((t - s) / .15); cur = on * (1 - ease((t - e) / .2))
                    c = tuple(int(a_ * (1 - cur) + b_ * cur) for a_, b_ in zip(CR, GDH)); al = .38 + .62 * on
                A = int(255 * a * al)
                d.text((x + 2, y + 3), w, font=f, fill=(0, 0, 0, int(A * .5)), anchor='rm', direction='rtl', language='ar')
                d.text((x, y), w, font=f, fill=c + (A,), anchor='rm', direction='rtl', language='ar')
                x -= wd + sp
            y += lh
    n = len(st); done = sum(t >= s for s in st); gap = min(26, 820 / max(1, n - 1)); x0 = W / 2 - (n - 1) * gap / 2; yd = BOX[3] - 38
    for i in range(n):
        d.ellipse((x0 + i * gap - 5, yd - 5, x0 + i * gap + 5, yd + 5), fill=(GDH + (255,)) if i < done else (255, 255, 255, 80))
    return L

def build_bg(clips, dur, out, fade=.5):
    """clips: [{path, src_start, start, end, cx (0..1 crop centre for landscape, default .5)}], consecutive scenes; max 3, one visual family."""
    ins, fl = [], []
    for k, c in enumerate(clips):
        seg = (c['end'] - c['start']) + (fade if k < len(clips) - 1 else 0)
        ins += ['-ss', str(c.get('src_start', 0)), '-t', str(seg + .1), '-i', c['path']]
        w, h = map(int, subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', c['path']],
                                       capture_output=True, text=True).stdout.strip().split(',')[:2])
        if w / h > 9 / 16 + .01:
            cw = int(h * 9 / 16) // 2 * 2; x = int(min(max(0, c.get('cx', .5) * w - cw / 2), w - cw)); crop = f'crop={cw}:{h}:{x}:0,'
            if cw < W: print(f'WARNING: {c["path"]} crop is only {cw}px wide (< {W}); download the 4K "large" version for sharp video')
        else: crop = ''
        fl.append(f'[{k}:v]{crop}scale={W}:{H}:flags=lanczos,fps={FPS},format=yuv420p,setpts=PTS-STARTPTS[v{k}]')
    prev = 'v0'
    for k in range(1, len(clips)):
        off = clips[k]['start'] - fade / 2; nm = f'x{k}'
        fl.append(f'[{prev}][v{k}]xfade=transition=fade:duration={fade}:offset={off:.3f}[{nm}]'); prev = nm
    fl.append(f'[{prev}]trim=duration={dur},setpts=PTS-STARTPTS[v]')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', ';'.join(fl), '-map', '[v]', '-an', '-c:v', 'libx264', '-preset', 'medium', '-crf', '12', out], check=True)

def frame(J, S, f, t, dur):
    im = Image.fromarray(f).convert('RGBA'); im.alpha_composite(S); glass(im); im.alpha_composite(text_layer(t, J))
    if t > dur - .5: im = Image.blend(im.convert('RGB'), Image.new('RGB', (W, H)), ease((t - dur + .5) / .5))
    return im.convert('RGB')

def make_cover(J, f):
    """Reel cover (Facebook thumbnail): the reel's own footage, the surah name, a short phrase of the ayah big in gold
    (J['cover_text'], exact Uthmani words taken from the tokens), and the identity row. Saved as cover.jpg and shown
    as the first J['cover_lead'] seconds of the reel so Facebook picks it as the thumbnail."""
    im = Image.fromarray(f).convert('RGBA'); im.alpha_composite(static_layer(J['surah']))
    dim = Image.new('RGBA', (W, H), (0, 0, 0, 70)); im.alpha_composite(dim)
    words = J['cover_text'].split(); sz = 130; d = ImageDraw.Draw(im)
    import itertools
    def lines_for(sz):   # balanced wrap: fewest lines that fit 900 px, cut where the longest line is shortest
        f = Q(sz); n = len(words)
        for k in range(1, min(3, n) + 1):
            best = None
            for cuts in itertools.combinations(range(1, n), k - 1):
                b = (0,) + cuts + (n,); ls = [' '.join(words[b[i]:b[i + 1]]) for i in range(k)]
                mw = max(wl(f, l) for l in ls)
                if best is None or mw < best[0]: best = (mw, ls)
            if best[0] <= 900: return best[1]
        return best[1]
    ls = lines_for(sz)
    while any(wl(Q(sz), l) > 900 for l in ls) and sz > 70: sz -= 8; ls = lines_for(sz)
    f = Q(sz); lh = sz * 1.7; y0 = 820 - lh * (len(ls) - 1) / 2
    g = Image.new('RGBA', (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
    for k, l in enumerate(ls): gd.text((W / 2, y0 + k * lh), l, font=f, fill=(0, 0, 0, 200), anchor='mm', direction='rtl', language='ar', stroke_width=12)
    im.alpha_composite(g.resize((W // 4, H // 4)).filter(ImageFilter.GaussianBlur(6)).resize((W, H), Image.BILINEAR))
    for k, l in enumerate(ls):
        d.text((W / 2 + 3, y0 + k * lh + 5), l, font=f, fill=(0, 0, 0, 150), anchor='mm', direction='rtl', language='ar')
        d.text((W / 2, y0 + k * lh), l, font=f, fill=GDH + (255,), anchor='mm', direction='rtl', language='ar')
    yb = y0 + (len(ls) - 1) * lh + sz * 0.95 + 30
    for sg in (-1, 1): d.line((W / 2 + sg * 40, yb, W / 2 + sg * 190, yb), fill=GDH + (255,), width=2)
    star8(d, W / 2, yb, 11, GDH + (255,))
    return im.convert('RGB')

def render(J):
    S = static_layer(J['surah']); dur = J['dur']; lead = J.get('cover_lead', 0.0) if J.get('cover_text') else 0.0
    src = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', J['bg'], '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    af = (f'adelay={int(lead * 1000)}:all=1,' if lead else '') + 'loudnorm=I=-14:TP=-1.5:LRA=7,apad'
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-i', J['audio'], '-map', '0:v', '-map', '1:a', '-af', af, '-t', str(dur + lead),
                          '-c:v', 'libx264', '-crf', '15', '-preset', 'slow', '-profile:v', 'high', '-level', '4.2', '-g', '60', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', J['out']], stdin=subprocess.PIPE)
    last = None; cov = None; reuse = False
    for i in range(int((dur + lead) * FPS)):
        t = i / FPS
        if t < lead:
            if cov is None:
                b = src.stdout.read(W * H * 3); last = np.frombuffer(b, np.uint8).reshape(H, W, 3).copy()
                cov = make_cover(J, last); cov.save(J.get('cover_out', 'cover.jpg'), quality=95); reuse = True
            p.stdin.write(cov.tobytes()); continue
        if reuse: reuse = False   # the first frame after the cover is the one already read for it
        else:
            b = src.stdout.read(W * H * 3)
            if len(b) == W * H * 3: last = np.frombuffer(b, np.uint8).reshape(H, W, 3).copy()
        fr = frame(J, S, last, t - lead, dur)
        if cov is not None and t - lead < .25: fr = Image.blend(cov, fr.convert('RGB'), ease((t - lead) / .25))
        p.stdin.write(fr.tobytes())
    p.stdin.close(); p.wait(); src.stdout.close(); src.kill(); src.wait()   # bg may be longer than dur: don't wait on a blocked pipe

def check(J, times, out='/tmp/m8check.jpg'):
    S = static_layer(J['surah']); ims = []
    for t in times:
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(t), '-i', J['bg'], '-frames:v', '1', '/tmp/_m8f.png'])
        ims.append(frame(J, S, np.array(Image.open('/tmp/_m8f.png').convert('RGB')), t, J['dur']).resize((432, 768)))
    s = Image.new('RGB', (432 * len(ims), 768))
    for i, o in enumerate(ims): s.paste(o, (i * 432, 0))
    s.save(out); return out

if __name__ == '__main__':
    import sys
    J = json.load(open(sys.argv[1]))
    if len(sys.argv) > 2 and sys.argv[2] == 'check': print(check(J, J.get('check_times', [2, J['dur'] / 2, J['dur'] - 2])))
    elif len(sys.argv) > 2 and sys.argv[2] == 'cover':
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', J['bg'], '-frames:v', '1', '/tmp/_m8c.png'])
        make_cover(J, np.array(Image.open('/tmp/_m8c.png').convert('RGB'))).save(J.get('cover_out', 'cover.jpg'), quality=95); print(J.get('cover_out', 'cover.jpg'))
    else: render(J)
```
