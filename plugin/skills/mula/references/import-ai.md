# Bring context from ChatGPT or Gemini

Why: the other AI has months of their chats and memory, so it knows their work and style better than a new
Claude does. We ask it to write that down, then save it here after the user checks it.

## 1. Explain in 2 lines

"ChatGPT / Gemini dah lama kenal awak. Kita minta dia tulis apa yang dia tahu, awak semak, lepas tu saya simpan
dalam vault supaya saya pun kenal awak."

## 2. Give them the prompt to copy

Show it in one code block so they can copy it in one go. Use the Malay version unless they write in English.

Malay:
```
Saya nak pindahkan konteks saya ke AI lain. Berdasarkan memori awak dan semua perbualan kita sebelum ni,
senaraikan apa yang awak tahu tentang saya, ikut tajuk ini:
1. Kerja, jawatan, industri dan tanggungjawab utama
2. Projek yang sedang atau pernah saya buat
3. Cara saya suka dijawab (panjang, nada, bahasa, format)
4. Alat, aplikasi dan sistem yang saya guna
5. Jenama peribadi atau bisnes (nama, moto, gaya)
6. Topik yang saya selalu tanya dan matlamat saya
7. Perkara yang saya tak suka atau minta elak
Tulis dalam point ringkas. Untuk setiap point, tanda [pasti] kalau saya sendiri pernah sebut, atau [agakan]
kalau awak cuma meneka. Jangan reka apa-apa. Jangan masukkan kata laluan, nombor IC, akaun bank atau maklumat
kesihatan.
```

English:
```
I'm moving my context to another AI. From your memory and all our past chats, list what you know about me
under these headings:
1. Work, role, industry and main responsibilities
2. Projects I am working on or have worked on
3. How I like answers (length, tone, language, format)
4. Tools, apps and systems I use
5. Personal or business brand (name, motto, style)
6. Topics I often ask about and my goals
7. Things I dislike or asked you to avoid
Use short bullet points. Mark each one [sure] if I said it myself, or [guess] if you are inferring it.
Do not invent anything. Leave out passwords, ID numbers, bank details and health information.
```

Tell them where to paste it:
- ChatGPT: a new chat. Memory must be on for the best result; if the answer is thin, that is fine.
- Gemini: a new chat. Same idea.

Then: "Sebelum paste balik ke sini, buang apa-apa yang awak tak nak saya simpan."

## 3. Save the raw answer

When they paste it back, save it unchanged to `01 Tentang Saya/Dari <ChatGPT|Gemini> <date>.md` with this
header:
```markdown
# Dari <ChatGPT|Gemini>, <date>
Status: belum disahkan. Teks asal dari AI lain, disimpan seperti diterima.
```
If they used both, make one file each.

## 4. Confirm with them

Go through it by heading, a few points at a time. For each point they confirm, carry it into
`01 Tentang Saya/Tentang Saya.md` (Step 4 of SKILL.md) under "Dari AI lain (disahkan)". Drop what they reject.
Skip asking about points they already answered. Do not treat [agakan]/[guess] points as true unless confirmed.

If the answer was empty or the AI said it has no memory, say that is normal and move on to Step 4.
