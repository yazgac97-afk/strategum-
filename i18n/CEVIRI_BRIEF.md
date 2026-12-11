# Strategum — English content translation brief

Strategum is a Turkish learning app built from English-language books. Its lesson content (lessons, tips, scenarios,
questions, flashcards, visual questions) is currently Turkish. You are producing the **English version** of specific
modules. The English version is shown when the user switches content language to English, so it must be complete,
natural, professional English — not a literal machine translation.

## Input / output
- Input per module: `/home/claude/strategum/i18n/tr_kaynak/<MODULE_ID>.json`
- Output per module: `/home/claude/strategum/i18n/en/<MODULE_ID>.json`
- The output must have **exactly the same structure** as the input: same keys, same list lengths, same order of items,
  and the **same order of answer options** (the correct-answer index is stored elsewhere and must stay valid).
  Keep `id` and `kitap` unchanged. Translate every other string: `bolum`, `baslik`, `alt`, `ozet`, every lesson
  (`baslik`, `metin`, `noktalar`), every `puf` tip, every scenario (`durum`, `soru`, `secenekler`, `aciklama`),
  every question (`soru`, `secenekler`, `aciklama`), every card (`on`, `arka`), every visual question.
  Nothing may be skipped or summarized.
- Validate: `cd /home/claude/strategum && python3 araclar/en_dogrula.py <MODULE_ID> ...` — fix until it prints OK.
- Large modules: write the JSON in parts under your own scratch folder
  `/tmp/claude-0/-home-claude/e9a96a5c-0ebf-5957-bdc4-970ba4c1a648/scratchpad/en_<your file name>/` and merge them with a
  short Python script into the output file. Never touch other agents' folders or files; never edit anything under
  `icerik/` or `web/`.

## The books are English originals — use them
The Turkish lessons were written from the English books. The original book text is in
`/home/claude/strategum/kitap/<book code>.json` (`{"toc": [{id, baslik}], "parcalar": {id: html}}`). Book codes:
beden = Pease, *The Definitive Book of Body Language*; voss = Chris Voss, *Never Split the Difference*;
cialdini = Robert Cialdini, *Influence* (revised 2009 edition); kahneman = Daniel Kahneman, *Thinking, Fast and Slow*;
greene = Robert Greene, *The Art of Seduction*; ekmanyuz = Ekman & Friesen, *Unmasking the Face*;
ekmanduygu = Paul Ekman, *Emotions Revealed*.
- Use the **author's own English terms** for named concepts, techniques, chapter titles, character types, experiments
  and people (grep the book JSON to confirm, e.g. "accusation audit", "WYSIATI", "the Rake", "click, whirr").
  Also follow the shared glossary `/home/claude/strategum/i18n/sozluk.json`.
- **Quotations:** if the Turkish text quotes the author (quotation marks), find the original English sentence in the
  book JSON and use it verbatim. If you cannot find it, write it as a paraphrase **without** quotation marks.
  Never invent a quotation or attribute your own wording to the author.
- Lesson titles that contain the book's own heading in parentheses (e.g. "(Sticky Eyes)") keep the original wording.

## Style
- Clear, warm, professional English; short paragraphs; the same level of detail as the Turkish (do not shorten).
- Keep the framing of what the author claims: "According to the book…", "Pease argues…", "Voss recommends…".
  Do not upgrade an author's claim into a scientific fact, and do not weaken it either — translate the position faithfully.
- Turkish-specific expressions or examples: render the meaning naturally for an English reader.
- Questions: keep options balanced in length and plausible; keep the correct option at the same index.
  If a question or answer is clearly wrong, ambiguous, or has two defensible answers, still translate it faithfully,
  and add one line to `/home/claude/strategum/i18n/en/_notlar/<MODULE_ID>.txt` describing the problem
  (this feeds the later question-quality audit). Create the folder if needed.
- Manipulation-related content (Greene, persuasion): keep the existing framing ("the book describes… / how to recognize
  and protect yourself"), exactly as in the Turkish.

## Finish
When all your modules validate, reply with: module ids completed, validator result, and the number of quality notes written.
