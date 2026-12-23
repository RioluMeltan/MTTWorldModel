You are writing a learning pack for one seat of the BLACK BOX hackathon team. Read
knowledge/CONCEPTS.md, the seat's section plus "Common — everyone", and the files those rows cite.

Write ONE markdown file per seat: docs/learn/<SEAT>-<topic>.md (O-inference, G-surface, B-physics,
I-evaluation; plus common.md). Then convert each to PDF.

Audience: a senior high school student who has never seen this repo and knows only basic
probability (e.g. what an average is) and basic physics (speed = distance / time).

Rules for every concept:
- Define every symbol in words before using it. No acronym unexplained at first use. No "obviously".
- One worked numeric example using the repo's real numbers (1 320 worlds, log₂ 1320 ≈ 10.4 bits,
  27 probes, σ = 0.05 / 0.05 / 0.03 from `SensorConfig`, an EIG of 3.57 bits for the first probe on the Demo layout …) — pull numbers from docs/RESULTS.md and the trace
  where one exists; never invent a number.
- Three self-test questions with short answers at the end of each concept.
- ≤ 8 pages per pack; one table of contents at the top; one "must be able to answer without notes"
  box at the end, copied from knowledge/CONCEPTS.md.
- Do not present tier-3 concepts as settled if the rung has not run: mark them "not claimed yet".

Conversion (pick what is installed):
  pandoc -o docs/learn/O-inference.pdf docs/learn/O-inference.md --pdf-engine=weasyprint
  # or the Hermes pdf tooling; or python -m markdown_pdf
Acceptance: the PDF opens, is ≤ 8 pages, and someone who is not the author can read one page and
restate the idea. Report the files and page counts.
