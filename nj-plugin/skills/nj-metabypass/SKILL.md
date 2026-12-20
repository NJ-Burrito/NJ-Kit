---
name: nj-metabypass
description: "Reads Instagram or Facebook through the owner's own demo account the way a person would, so the account is not suspended. It uses the owner's real Chrome (profile NJ-Meta-Demo) with real OS mouse and keyboard at a human pace, one agent at a time, read-only. Use for: harvest Instagram reels behind a login, read a hashtag feed, read a profile's posts. Triggers: MetabyPass, Instagram login wall, hashtag needs login. Arabic: إنستغرام بحسابي، اقرأ الهاشتاغ، حساب ميتا التجريبي."
metadata:
  category: "Social, SEO & career"
  author: Nader Alzghoul
  created: 2026-12-10
---

# nj-metabypass

Some Meta pages (Instagram hashtags, profile grids, search) are behind a login. The owner has a demo
account for reading them. If Meta sees automation on it, it suspends the account. So the account is
only ever used the way a person uses it: in the owner's own Chrome, with the real mouse and keyboard, at a
human pace.

Other signed-in sites (LinkedIn, portals) are `nj-my-browser`'s job, and so is a short
read-only look at Instagram as the owner, once the owner has allowed it. Harvesting Meta stays here.
Logged-out routes come first. Single reels and posts open without a login: use `yt-dlp` for those,
and `/p/<id>/embed/captioned/` for an image post. Use this skill only for what is behind the wall.

## Rules (hard)

1. **One agent at a time.** `human.py lock acquire` before anything, `lock release` at the end.
   A held lock means stop; never run two lanes on the account.
2. **The owner's own browser.** This means the owner's installed Chrome with profile `NJ-Meta-Demo`, which keeps the owner's
   personal Instagram login untouched. Never use Playwright, Puppeteer, Selenium, CDP,
   `--remote-debugging-port`, headless mode or a test browser.
3. **No looking inside the page.** No DevTools, no view-source, no inspector, no extensions, no
   injected JavaScript. You see the page only through screenshots (`human.py shot`).
4. **Real input, human motion.** Every click, scroll and keystroke goes through `human.py`. It uses
   OS mouse and keyboard, curved eased moves, a 2 px jitter, uneven key timing and an occasional typo
   that it fixes with backspace. Pause between actions (`human.py wait 1.5 5`). Spend 3–10 s on each
   reel or post before moving on, like a reader.
5. **Read only.** Never like, follow, comment, save, share, DM, post, or change a setting. Never
   accept "save login info" or notification prompts: press "Not now".
6. **Small sessions.** At most about 40 reels or 30 minutes per session, and at most 2 sessions a
   day. Stop at the target; do not "grab a few more".
7. **Credentials** live only in `~/.claude/secrets/instagram.json` (`username`, `password`). Type
   them with `human.py type-secret username` and `type-secret password`, only into the login form.
   Never print them, never put them in a file, a brief, a log, a memory or a skill.
8. **Stop on any challenge.** On a checkpoint, captcha, "suspicious activity", "confirm it's you",
   2FA code or "try again later", stop at once. Do not retry. Release the lock, close the window and
   tell the owner. Only the owner deals with Meta's challenges.
9. **Check focus before a secret.** Before each `type-secret`, `shot` and confirm that the right field
   is focused and empty. A browser "use passkey" or "save password" popup can cover it. In one
   earlier run, the password went into the username field and showed in a screenshot. If a popup is
   there, press Escape, then use Tab to reach the field.
10. **Keep the mouse off the screen corners.** PyAutoGUI's fail-safe stops the script at (0,0).
11. **Keyboard layout English (US)** before typing: an Arabic layout types the wrong characters.
12. **Close what you opened.** At the end, press `ctrl+w` on the window you opened. Never kill
    Chrome; the owner's other windows are theirs. Stay logged in: logging out and in again looks less human.

## Loop

```bash
H="uv run -q --with pyautogui --with pillow --with pyperclip --with psutil python -I <skill>/scripts/human.py"
$H lock acquire
$H open "https://www.instagram.com/explore/tags/ux/"
$H wait 3 6; $H shot shot.png          # read shot.png, find the target in its pixels
$H click 640 410; $H wait 2 4           # coords = screenshot pixels (scale is stored)
$H key ctrl+l; $H key ctrl+c; $H clip   # the reel URL, read from the address bar
$H key escape; $H scroll 3; $H wait 2 5
# login form, only if asked:  click the field, type-secret username, click, type-secret password, key enter
$H key ctrl+w; $H lock release
```

Download each reel URL you collect with logged-out `yt-dlp`, and read its caption and frames. Do not
download anything through the logged-in browser.

## Gate

`human.py --selftest` covers three things: the path ends on its target with no jumps, typos replay
to the exact text, and a second agent is refused the lock. It must PASS after any change to the script.
