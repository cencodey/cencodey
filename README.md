# cencodey: Mula guna Claude dengan betul

Baru guna Claude? Selama ni banyak kerja dalam ChatGPT atau Gemini? Skill ni bawa awak langkah demi langkah
supaya Claude kenal awak dari hari pertama.

## Apa yang dia buat

1. **Pasang Obsidian** (percuma) dan sediakan "vault", iaitu folder nota tempat Claude simpan apa yang dia
   belajar tentang awak. Pilihan: pasang juga plugin rasmi Obsidian untuk Claude
   ([obsidian-skills](https://github.com/obsidianmd/obsidian-skills), percuma, dari pasukan Obsidian) supaya
   nota ditulis ikut format Obsidian yang betul.
2. **Bawa konteks dari ChatGPT atau Gemini.** Claude bagi satu prompt untuk awak tampal dalam ChatGPT/Gemini.
   Awak semak jawapan dia, buang yang peribadi, tampal balik, dan Claude simpan.
3. **Kenal-kenal:** kerja awak, bahasa, gaya jawapan, dan bidang yang awak nak Claude fokus.
4. **Fail jenama** (kalau ada): logo, moto, website, contact, warna.
5. **Pesanan tetap untuk Claude:** satu bahagian pendek dalam `~/.claude/CLAUDE.md` supaya setiap sesi baru
   terus baca vault awak.
6. **Bidang fokus:**
   - **Operasi:** Claude tanya tentang proses kerja awak dan bina pangkalan ilmu. Nanti boleh tukar jadi carta
     alir, SOP bertulis (Word / PDF) atau slide PowerPoint.
   - **Video:** penerangan ringkas tentang ffmpeg, Whisper dan Three.js, dan pilihan untuk pasang skill
     [khai-editor](https://github.com/enquirykhai-blip/khai-editor) (percuma, oleh pencipta lain).

Lepas setup, taip `/cencodey:semak` bila-bila masa untuk semak vault: link yang rosak dan nota yang tiada
link masuk. Ia hanya membaca; tiada fail diubah tanpa "ya" awak. Kalau command line Obsidian dihidupkan
(Settings > General > Advanced), semakan guna arahan Obsidian sendiri; kalau tidak, ia tetap jalan tanpa setup.

Tiada apa dipasang tanpa "ya" daripada awak. Claude tak akan taip kata laluan awak.

## Apa yang awak perlu

- **Claude Code**: tab Code dalam aplikasi desktop Claude, atau `claude` di Terminal. Perlu pelan Claude berbayar.
- Mac, Windows atau Linux.
- Dalam chat claude.ai biasa (browser / telefon), Claude tak boleh pasang apa-apa. Skill ni masih boleh berjalan
  sebagai perbualan, dan Claude akan bagi nota untuk awak simpan sendiri.

## Cara pasang

Buka Terminal (Mac) atau Git Bash (Windows) dan jalankan dua arahan ini, satu demi satu:

```bash
claude plugin marketplace add cencodey/cencodey
```

```bash
claude plugin install cencodey@cencodey
```

Tutup dan buka semula Claude Code. Kemudian taip:

```
/cencodey:mula
```

atau cakap saja "jom mula setup".

## Kemas kini

```bash
claude plugin marketplace update cencodey
```

```bash
claude plugin update cencodey@cencodey
```

## Privasi

Vault awak ialah folder di komputer awak sendiri. Jangan sekali-kali push vault ke GitHub awam: ia ada nama,
contact dan sejarah kerja awak. Sebelum tampal jawapan dari ChatGPT/Gemini, buang apa-apa yang sensitif.

## Lesen

MIT. Lihat [LICENSE](LICENSE). khai-editor dan claude-shorts ialah projek berasingan dengan lesen MIT masing-masing.
Idea `/cencodey:semak` datang dari `wiki-lint` dalam [claude-obsidian](https://github.com/AgriciDaniel/claude-obsidian)
oleh Agrici Daniel (MIT); kod ditulis berasingan.

---

# cencodey: start using Claude properly (English)

New to Claude, with most of your work history in ChatGPT or Gemini? This skill walks you through a first setup
so Claude knows you from day one.

## What it does

1. **Installs Obsidian** (free) and sets up a vault: a notes folder where Claude keeps what it learns about you.
   Optional: also adds Obsidian's official plugin for Claude
   ([obsidian-skills](https://github.com/obsidianmd/obsidian-skills), free, by the Obsidian team) so notes follow
   Obsidian's exact format.
2. **Brings context from ChatGPT or Gemini.** Claude gives you a prompt to paste there. You check the answer,
   remove anything private, paste it back, and Claude saves it.
3. **Gets to know you:** your work, language, answer style and the areas you want help with most.
4. **Brand file** (optional): logo, motto, website, contact details, colours.
5. **Standing instruction:** a short block in `~/.claude/CLAUDE.md` so every new session reads your vault.
6. **Focus area:**
   - **Operations:** Claude interviews you about how your work runs and builds a knowledge base you can later
     turn into process flows, written SOPs (Word or PDF) or PowerPoint decks.
   - **Video:** a short intro to ffmpeg, Whisper and Three.js, and the option to install
     [khai-editor](https://github.com/enquirykhai-blip/khai-editor) (free, by another creator).

After setup, type `/cencodey:semak` any time to check your vault for broken links and notes nothing links to.
It only reads; nothing changes without your yes. If Obsidian's command line is switched on (Settings > General >
Advanced), it uses Obsidian's own commands; if not, it still works with no setup.

Nothing is installed without your yes. Claude never types your passwords.

## Requirements

- **Claude Code**: the Code tab in the Claude desktop app, or `claude` in a terminal. Needs a paid Claude plan.
- Mac, Windows or Linux.
- In plain claude.ai chat (browser or phone), Claude cannot install anything. The skill still runs as a
  conversation and gives you the notes to save yourself.

## Install

In Terminal (Mac) or Git Bash (Windows), run these two commands one at a time:

```bash
claude plugin marketplace add cencodey/cencodey
```

```bash
claude plugin install cencodey@cencodey
```

Restart Claude Code, then type `/cencodey:mula`, or just say "start setup".

## Update

```bash
claude plugin marketplace update cencodey
```

```bash
claude plugin update cencodey@cencodey
```

## Privacy

Your vault is a folder on your own computer. Never push it to a public GitHub: it holds your name, contact
details and work history. Remove anything sensitive before pasting text from ChatGPT or Gemini.

## Licence

MIT, see [LICENSE](LICENSE). khai-editor and claude-shorts are separate projects under their own MIT licences.
The `/cencodey:semak` idea comes from `wiki-lint` in [claude-obsidian](https://github.com/AgriciDaniel/claude-obsidian)
by Agrici Daniel (MIT); the code is written separately.
