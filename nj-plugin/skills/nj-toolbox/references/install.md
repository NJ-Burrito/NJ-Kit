# Install and first run, after the user's yes

The tool's own README wins over this page: read its install part first, versions move. Download only from
`https://github.com/NJ-Burrito/<tool>/releases/latest`. Where the release has a `.sha256` file, compare it before opening the download.
The Windows programs are not code-signed: tell the user that Windows may show a warning on the first run and let them decide; never
click it away for them. Every download goes in a new folder of its own.

| Tool | Install | First useful action |
| --- | --- | --- |
| NJ-Font | Website or app: copy the needed file from `variable/` in the release zip next to the project's other fonts, with `OFL.txt`, and add the `@font-face` from its README. Desktop: the files in `ttf/` | Set it on the text the user is working on and show the page. Line height 1.6 or more for Arabic with full tashkeel. **Update of an installed copy:** download the new zip, have them select the files in `ttf/`, right-click, **Install**, and choose to replace; then restart the programs that use it |
| NJ-Camera | Unzip, start `NJ-Camera.exe`, press **Start camera**; Windows asks permission the first time | Choose the effect they asked for, then have them pick the camera **NJ-Camera** in their call |
| QA-Wrap | Unzip the file for their browser. They switch on **Developer mode** on the extensions page and press **Load unpacked** (their click, about 3 minutes) | Open the page they are testing and start a recording |
| Business-Wrap | In Claude Code, the plugin lines from its README | `/business-wrap:new --type <type>` for the document they need |
| Profile-Wrap | The package for their system from the release, or the plugin lines from its README | Draft the post they were asking about; posting stays their tap |
| Story-Wrap | `git clone`, then the five start lines in its README (uv, never pip) | Say first that it needs their own characters, voice clip and an NVIDIA card |
| NJ-Flush | Run `NJ-Flush.exe`; it asks once for admin approval | The flush that fits what they described |
| NJ-Sort | Run `NJ-Sort.exe`; no admin rights | They arrange the icons, then **Save sort now** (Alt+S) |
| NJ-Wallpaper | Run `NJ-Wallpaper.exe` | Set the video or picture they named |
| NJ-Whip | Run `NJ-Whip.exe`; nothing is installed | They flip the switch to **On** |

Removing: each README says how. Tell the user when you install.
