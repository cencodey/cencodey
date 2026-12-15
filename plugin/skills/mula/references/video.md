# Video editing setup (optional)

## 1. What Claude can do with video

Explain in a few lines, in plain words. With a handful of free tools on their computer, Claude can edit video
by writing and running commands:
- **ffmpeg:** cut, join, resize, add music, burn subtitles, convert formats. The base of almost everything.
- **Whisper:** turns speech into text with timings, for subtitles and for cutting out "erm" and retakes.
- **Three.js** (and similar code tools): animated titles, 3D scenes and motion graphics made in code.
Even if they never use the skill below, these tools stay useful for general video jobs later.

## 2. Offer khai-editor

khai-editor is a free skill (MIT licence) by another creator, at https://github.com/enquirykhai-blip/khai-editor.
Describe it honestly:
- Built for one raw vertical clip in, one finished TikTok/Reel out: noise removal, word-level cuts (fillers,
  retakes, pauses), punch-in zoom, colour grade, subtitles, small motion cards and sound effects.
- Made for talk-to-camera clips such as room tours and product promos. Other kinds of video may need more
  guidance.
- Works on Mac and Windows. It also installs a second free skill, claude-shorts (MIT), and a Whisper speech model.
- Needs about 5 GB free disk, a good connection, and 15 to 30 minutes. The Whisper model alone is about 3 GB.
- It is not part of this setup and not maintained by us. Its own installer explains each step.

Ask with AskUserQuestion: "Nak pasang khai-editor sekarang?"
- **Ya, pasang sekarang**
- **Nanti dulu** (save a line in `09 Meta/Fokus.md`: "Video: nak pasang khai-editor nanti", with the link)
- **Tak perlu**

## 3. If yes

Hand over to khai-editor's own installer, which asks Mac or Windows first and gets its own go-ahead:
```bash
mkdir -p ~/.claude/skills
git clone https://github.com/enquirykhai-blip/khai-editor ~/.claude/skills/khai-editor
```
(If `git` is missing on a Mac, macOS offers to install the developer tools: tell them to click Install and wait.)
Then read `~/.claude/skills/khai-editor/INSTALL.md` and follow it from its Step 0. Its rules apply during
that install, together with the safety rules of this skill (no passwords typed for them, nothing installed
without a yes).

When it is done, save `05 Media/Video Setup.md` with: what was installed, where the video folders are, and the
check command from its INSTALL.md.
