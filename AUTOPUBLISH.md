# تدبّر — auto-publish procedure (M8)

Run by a scheduled task 3 times a day (10:00, 14:00, 18:00 Asia/Amman). Each run:
**A) publishes the video already prepared in the queue, B) prepares the next one** so a video is always ready hours before its slot.
If preparation fails, the next run makes a video on the spot (step 3), so no slot is lost.

Reply/notify Mohammed **only in Jordanian Arabic**. Never print API keys.

## 0. Setup
- `add_repo` abusiamm2-collab/tadabbur-reels with push access, clone to `/home/claude/tadabbur-reels` (`--depth 1`).
- Work dir `/home/claude/job`: copy `tools/m8lib.py`, `tools/page_logo.png`, `tools/whisper_words.py` there. Write `.pixabay_env` with the key given in the task prompt.
- `pip install --break-system-packages faster-whisper soundfile` if missing.

## 1. Read state
- `state/used.txt`: every ayah already made (M7 + M8), one `S:A` per line. **Never pick one of these.** Also read the memory file `/areas/tadabbur-page.md` ("Ayat already made") if memory tools exist, and treat both lists as used.
- `state/queue.json`: `{"ready": {"ayah": "S:A", "file": "TDB_x_v1.mp4", "url": "<raw url>", "caption": "...", "made_at": "..."}}` or `{"ready": null}`.

## 2. Publish (if queue has a ready video)
- Check the raw URL answers HTTP 200 (`curl -sIL URL`).
- Windsor.ai (Social Media) `execute_action`: connector `facebook_organic`, account `1465711363295484` (page تدبّر), action `create_reel`, params `{"video_url": URL, "description": CAPTION}`.
- On success: append the ayah to `state/used.txt`, set queue to `{"ready": null}`, commit + push main; append the ayah to the memory file line too (if memory tools exist).

## 3. If the queue was empty (or its file is missing / publish failed because of the file)
Make a video now (step 4), push it (step 5) and publish it immediately (step 2), then continue with step 4 again for the next slot.

## 4. Prepare the next video (M8, follow the M8 skill if loaded; this is the short version)
1. **Pick**: random ayah from the pool below, not in used.txt / memory / the queue. Audio = Minshawi murattal `https://everyayah.com/data/Minshawy_Murattal_128kbps/SSSAAA.mp3`; keep only if 6-40 s (else pick again). Fallback hosts: `https://cdn.islamic.network/quran/audio/128/ar.minshawi/N.mp3` (N = global ayah number from api.alquran.cloud `data.number`), then `https://everyayah.com/data/Alafasy_128kbps/SSSAAA.mp3`.
   Pool: 2:45 2:152 2:153 2:156 2:201 2:216 3:8 3:139 3:173 3:185 6:162 7:56 9:51 10:62 11:115 12:86 13:28 14:7 14:41 15:98 16:97 17:80 18:46 20:46 20:130 21:83 21:87 23:115 25:74 26:80 27:62 28:24 29:69 33:41 35:15 39:10 39:53 40:44 40:60 50:16 51:56 57:20 59:10 67:2 93:5 112:1 3:26 3:190 3:200 4:28 6:59 7:205 8:46 10:57 13:11 14:34 16:18 16:128 18:10 20:25 20:114 22:46 23:1 24:35 31:17 33:70 35:2 39:9 41:30 42:30 47:7 49:10 49:13 55:60 57:4 64:11 65:2 65:3 73:8 76:9 87:17 89:27 94:5 103:3
   If every pool ayah is used, pick any other short, standalone ayah (6-40 s) not in used.txt.
2. **Text**: Uthmani text from `https://api.alquran.cloud/v1/ayah/S:A/quran-uthmani` (never typed, never from transcription); `tokens()` from m8lib.
3. **Timing**: `python3 whisper_words.py` (reads a.wav made with `ffmpeg -i ayah.mp3 -ac 1 -ar 16000 a.wav`) + RMS envelope (50 ms); first word at first sound; after long silences move the next word onto the onset; short gaps usually mark a stop consonant (ق ك ت د ب ط) at a word start. One start per token (whisper may split يا|بني etc.).
4. **Pages**: 2 lines each, 2-4 words per line, break at waqf marks and meaning; `marks = {"<last token idx>": ayah_mark(A)}`.
5. **Footage** (Pixabay videos API, key from the prompt): ONE visual family, 1-3 clips, **vertical 4K 2160x3840 `large` first**; no people/animals/man-made objects/benches/fences/boats/buildings, no CGI or cartoon-looking clips; check a contact sheet AND a full-size frame. Pick a family that fits the meaning (mercy→rain/green/sea, hope→dawn/sun through clouds, patience→desert/mountains, dua→sky/clouds, parents→warm golden light). Do not reuse clip ids listed in `state/clips_used.txt`; append the ones you use.
6. **Cover**: `cover_text` = a short exact phrase (3-7 tokens) of the ayah that carries its message; `cover_lead: 0.5`, `cover_out: <name>_cover.jpg`.
7. `build_bg`, `python3 m8lib.py job.json check` → look at the frames (right word highlighted, readable, nothing human in frame), then `python3 m8lib.py job.json` (run with nohup and poll; ~5-8 min). Verify with ffprobe (1080x1920, 30 fps, audio present). If the file is > 95 MB re-encode with `-crf 17` (GitHub limit 100 MB).
8. **Caption** (mandatory):
```
﴿الآية بالإملاء العادي﴾

سطر أو سطرين عن معنى الآية (بدون مبالغة؛ أي حديث صحيح ومنسوب) + دعوة بسيطة للتفاعل

#تدبر #قرآن_كريم #سورة_X #موضوع #تلاوة_خاشعة
```
   Exactly 5 hashtags, first #تدبر.

## 5. Push to the queue
```
cd /home/claude/tadabbur-reels
git checkout -q --orphan media-new && git rm -rq --cached . ; rm -rf v && mkdir v && cp /home/claude/job/OUT.mp4 v/
git add v && git -c user.name=abusiamm2-collab -c user.email=abusiamm2-collab@users.noreply.github.com commit -qm OUT
git push -q -f origin media-new:media      # media branch only ever holds the next video
```
URL = `https://raw.githubusercontent.com/abusiamm2-collab/tadabbur-reels/media/v/OUT.mp4` (check 200). Only force-push `media` AFTER the previous queued video was published (or never existed).
Then on main: write `state/queue.json` with ayah, file, url, caption, made_at; commit + push main (`git checkout -q main` first; pull before editing).

## 6. Report
Send Mohammed (SendUserMessage / final reply, Arabic only, 3-4 lines): what was published (surah + ayah), and which ayah is ready for the next slot. If anything failed, say what and that the next slot will retry. Attach the cover image of the published video if file sending is available.
