# The film as the top of a website and a README

Learned on the NJ-Kit site, 2026-12-27. Read before putting a film on a page.

## Files

| For | File | Notes |
|---|---|---|
| Website | AV1 `.webm` first, H.264 `.mp4` second, 1600 wide, one cut per language | 30 s was 4.5 MB and 6.1 MB with sound. A key frame about every second, or jumping to a scene is slow |
| README on GitHub | animated `.webp`, 960 wide, `libwebp_anim`, 30 frames a second | GitHub showed a 10.9 MB one in full after about 3 s. A GIF at that size is worse and heavier |
| Still | the exact first frame of the file, per language | any other frame jumps when play starts |
| Motion off | a frame that shows the whole idea, with the headline on it | per language too when labels are in the picture |

`compression_level 4` made the WebP several times faster than 6 for a slightly larger file. ffmpeg may not read an animated WebP back: count its frames and
its loop setting with Pillow (`n_frames`, `info["loop"]`).

## The page writes the words

Export the website cut without the headline and let the page draw it as real text: search engines, screen readers and both languages get
it. Tie its opacity to `video.currentTime` in frames, on `requestAnimationFrame`, and hide it while an object crosses that corner. Keep the
`h1` in the page the whole time. Buttons and the install command stay outside the film: they must never fade.

- Muted, looping, `playsinline`, started by an IntersectionObserver, paused off screen, with a pause and a sound button.
- Buttons that jump to a scene need a server that answers Range requests. `python -m http.server` does not: the film silently restarts at 0.
  Test with `node scripts/range_server.cjs <site folder>`. GitHub Pages does answer them.
- Phone: do not shrink a 2:1 film to a strip. Crop it with `object-fit: cover` in a 3:2 frame, move `object-position` between the scenes and the
  logo, and put the words under it.

## Before it goes live

Look at both languages at 1440 and 390 px, with motion off, and at the missing-page (404) screen. Click a scene button and read the time back.
Check the font copy holds every letter (`nj-toolbox/scripts/font_cover.py`). Share pictures are the logo frame at 1280x640; the repository's
own share picture can only be uploaded by hand in its settings.
