# Operations: build their knowledge base

Goal: study how their work actually runs, by asking, and save it as clear notes. Later those notes can become
a process flow, a written SOP (docx or PDF) or a slide deck. Today is for collecting, not for making documents,
unless they ask.

## Rules for this branch

- One topic per round, at most 4 or 5 questions per round. Use their own words in the notes.
- Ask for what they do now, not what the manual says should happen. Both are useful; label which is which.
- Never invent a legal requirement, standard clause, number or name. If they are unsure, write "belum pasti".
- Ask before saving anything about named people. Use job titles instead of names by default.
- After each round, save, show the file path, and ask "nak sambung topik seterusnya, atau berhenti dulu?"

## Round order

1. **Gambaran besar:** what the organisation or unit does, their own role, who they report to, team size, sites.
   Save `04 Operasi/Gambaran Operasi.md`.
2. **Senarai proses:** list the main work processes (aim for 5 to 15 short names). Ask which 3 matter most or
   cause most trouble. Save the list in `04 Operasi/Senarai Proses.md`.
3. **Satu proses, satu nota:** for each chosen process, one at a time, ask:
   - Apa yang mula proses ni (trigger)? Apa hasil akhirnya?
   - Langkah demi langkah: siapa buat apa, guna apa.
   - Borang, sistem atau rekod yang terlibat.
   - Apa yang selalu silap atau lambat, dan risiko keselamatan / kualiti / undang-undang yang mereka tahu.
   - Siapa luluskan, dan bila perlu naik ke atas.
   Save `04 Operasi/Proses - <nama>.md` using the template below.
4. **Dokumen sedia ada:** existing SOPs, forms, checklists, laws or standards they follow. If they have files,
   ask them to copy into `04 Operasi/Rujukan/` and list them. Do not summarise a document you have not read.
5. **Ukuran:** what they track (KPI, targets, audits) and how often.

## Process note template

```markdown
# Proses: <nama>
Dikemas kini: <date>   Sumber: temu bual dengan pengguna

## Tujuan
## Bermula bila (trigger)
## Hasil akhir
## Peranan
| Peranan | Tanggungjawab |
|---|---|

## Langkah
1. <siapa>: <buat apa> (guna <borang/sistem>)

## Rekod dan borang
## Risiko dan kawalan (seperti yang dimaklumkan)
## Masalah biasa
## Kelulusan dan eskalasi
## Belum pasti / perlu semak
```

## When they finish (or stop)

Tell them, in 3 or 4 lines, what this knowledge base can turn into later, and what to say:

| They say | You make |
|---|---|
| "Buat carta alir untuk proses <X>" | A process flow: a Mermaid diagram inside the note (Obsidian shows it), or an image |
| "Buat SOP untuk proses <X>, format Word" / "PDF" | A written SOP as .docx or .pdf, using their brand file if it exists |
| "Buat slide taklimat proses <X>" | A PowerPoint (.pptx) deck |

When they later ask for one of these: build only from the notes, list anything marked "belum pasti" at the
front of the draft, and ask before installing any tool needed to make the file (for example python-docx,
python-pptx or pandoc).
