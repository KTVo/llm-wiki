# Head First C# study wiki

Study *Head First C#, 5th Edition* in Obsidian. Each section note links back to the book. Concept notes connect related sections, and saved answers give you questions to revisit.

**First time here?** Open [instructions.txt](instructions.txt) for setup commands or [documentation.pdf](documentation.pdf) for a step-by-step walkthrough. If you already have the extracts, go straight to [your first study session](#study-one-section).

## What should I read?

| I want to… | Open this first | What to look for |
| --- | --- | --- |
| Get this second brain running | [instructions.txt](instructions.txt) or [documentation.pdf](documentation.pdf) | Sections 01–03 cover Obsidian, optional Python setup and your first session on Windows, macOS or Linux. |
| Understand how an LLM wiki works | [LLM Wiki Notes.docx](LLM%20Wiki%20Notes.docx) | Sections 01–06 explain the folders, note types, evidence and worked examples. Sections 07–08 contain interview questions and answers. |
| Turn the PDF into Markdown | [Extract the book](#extract-the-book) | Preview the split, extract a single unit or process the book. See [convert_book.py](scripts/convert_book.py) for the implementation. |
| Build the first notes | [Start Here.md](Wiki/Start%20Here.md) | Follow the Chapter 1 example, then use [Prompts.md](Wiki/Prompts.md#propose-the-next-section) to request a proposal. |
| Resume where I left off | [book-map.md](Wiki/wiki/book-map.md) | Find the next uncovered range. Check [log.md](Wiki/wiki/log.md) for the last approved changes. |
| Find an explanation or quiz myself | [index.md](Wiki/wiki/index.md) | Browse sections, concepts and saved answers. Use [Practice recall](Wiki/Prompts.md#practice-recall) to test yourself. |
| Change how the assistant writes notes | [Wiki/AGENTS.md](Wiki/AGENTS.md) | Review evidence and approval rules, then inspect the [templates](Wiki/templates/). The root [AGENTS.md](AGENTS.md) directs the assistant to the vault. |
| Fix broken links or check accuracy | [Audit the vault](Wiki/Prompts.md#audit-the-vault) | Request a read-only report before approving individual repairs. |
| Clean up or rebuild this wiki | [Clean and rebuild](#clean-and-rebuild) | Choose between repairing notes, restoring missing extracts and resetting study coverage. |
| Move computers or troubleshoot errors | [instructions.txt](instructions.txt) | Section 04 covers Git, missing PDFs, Python errors, mismatched files and incomplete extraction. |
| Build a wiki for another subject | [Reusable playbook](llm-wiki-playbook.md) or [printable PDF](llm-wiki-playbook.pdf) | Use the [starter ZIP](llm-wiki-starter.zip) in a new folder. Section 06 walks through a practice source. |

## Open the second brain

1. Open [Wiki](Wiki/) as the Obsidian vault. Begin with [Start Here](Wiki/Start%20Here.md). Reading Markdown requires no Python setup.
2. For page links and verification, place your copy at `Wiki/raw/books/head-first-csharp-5e/original.pdf`. Transfer it separately on each computer.
3. Open the repository root in your coding assistant so it can read both instruction files. If the [first extract](Wiki/raw/books/head-first-csharp-5e/extracts/ch01/p0043-0046.md) is present, [start a study session](#study-one-section). An empty index is expected before your first approved notes.

## Extract the book

Run commands from the repository root with Python 3.10 or newer. Create a separate virtual environment on each computer. The [converter](scripts/convert_book.py) only needs pypdf. The [full requirements](Settings/Python/requirements.txt) also include MarkItDown.

### Windows PowerShell

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install pypdf==7.3.1
.\.venv\Scripts\python.exe scripts/convert_book.py --dry-run
```

### macOS and Linux

```bash
python3 -m venv .venv
.venv/bin/python -m pip install pypdf==7.3.1
.venv/bin/python scripts/convert_book.py --dry-run
```

The final command previews the plan without writing. Replace `--dry-run` with `--unit ch01` to extract Chapter 1, or remove it for the entire book. See [instructions.txt](instructions.txt) for copyable commands and troubleshooting.

The local fifth-edition PDF yields **250 Markdown files across 837 pages**. The converter uses bookmarks to group up to four pages per file under `Wiki/raw/books/head-first-csharp-5e/extracts/`. A rerun fills missing files, skips identical files and stops on differences. Keep personal edits in [the study wiki](Wiki/wiki/).

## Study one section

The first [Chapter 1 extract](Wiki/raw/books/head-first-csharp-5e/extracts/ch01/p0043-0046.md) includes PDF pages 43–46. Begin at PDF 43, printed page 1. Check whether the shift to setup on page 46 warrants a separate note.

1. Ask your assistant to read [AGENTS.md](AGENTS.md), [the vault rules](Wiki/AGENTS.md) and [the index](Wiki/wiki/index.md). Choose a read-only proposal from [Prompts](Wiki/Prompts.md).
2. Check examples, diagrams and page labels against the PDF. Extracted text can lose layout. Only reviewed notes count as coverage.
3. Approve specific paths, including the index, book map and [activity log](Wiki/wiki/log.md) for coverage changes. Try answering the recall question before reopening the source.

For a fresh wiki, paste this into your assistant from the repository root.

> Read AGENTS.md, Wiki/AGENTS.md, the study index, book map and log. Find the first uncovered topic in Chapter 1. Compare the relevant extracts with the original PDF. Propose one source note and any useful concept links. Include exact page citations, a recall question, uncertainties and every proposed path, including the index, map and log. Do not edit yet.

After review, list the paths you approve and use [Apply a reviewed batch](Wiki/Prompts.md#apply-a-reviewed-batch). Then [audit the vault](Wiki/Prompts.md#audit-the-vault).

## Clean and rebuild

Choose the smallest change that solves the problem.

- **Stale notes, duplicates or broken links** — Run [Audit the vault](Wiki/Prompts.md#audit-the-vault). Review the proposed fixes and approve only the affected paths. Keep verified coverage that still has supporting evidence.
- **Missing Markdown extracts** — Follow [Extract the book](#extract-the-book) with the same PDF. Rerunning fills gaps. If the converter reports a mismatch, compare the source version and files using section 04 of [instructions.txt](instructions.txt) before proceeding.
- **A fresh study wiki from the same book** — Follow the reset procedure below. If the index and study folders are already empty and the map shows no coverage, skip directly to [Study one section](#study-one-section).

### Reset study notes while keeping the book

1. **Back up first.** Copy the entire `Wiki/` folder outside the repository, including untracked notes, the ignored PDF and local files. Open a few notes and the PDF from the backup to confirm they are readable.
2. **Preview the reset.** Use the prompt below. Check the exact paths for personal notes and corrections you want to retain. A reset is a separate maintenance task that requires explicit approval.
3. **Approve only the reviewed changes.** Archive the selected notes outside the vault. Keep the folders and their `.gitkeep` files. Clear obsolete entries from the index, reset the corresponding coverage cells and update the next gap. Preserve chapter boundaries and append a reset entry to the log.
4. **Verify and restart.** For a full reset, confirm the three study folders have no Markdown notes, all coverage cells show a dash and the first extract and PDF still open. Audit links, then [rebuild one section](#study-one-section) from PDF page 43. Repeat by chapter and lab after review.

Copy this prompt to preview a reset without changing any files.

> Prepare a read-only reset plan for this C# wiki. Inventory Wiki/wiki/sources/, Wiki/wiki/concepts/ and Wiki/wiki/answers/. Flag personal edits and links that would break. Propose an archive location outside the vault and list each affected path, including index.md, book-map.md and log.md. Preserve raw material, templates, rules, prompts, scripts, chapter ranges and log history. Do not move, delete or edit anything. Wait for my approval.

To undo a reset, open the backup separately and compare it with the current vault. Restore the selected notes and matching navigation entries together, then append a restoration entry and check links.

## Start a wiki on a different topic

Unpack the [clean starter](llm-wiki-starter.zip) into a new directory. Fill in its `Wiki/Start Here.md`, then follow the [playbook](llm-wiki-playbook.md) for planning, approval, validation and study. The starter uses `coverage.md` for any source type. This project uses `book-map.md` and a converter specific to the fifth edition of *Head First C#*.

## Sync between computers

Git can track the Markdown extracts, scripts, settings and study notes. It ignores book PDFs, converter fingerprints, virtual environments and Obsidian's local workspace layout. Review what you commit and push before switching computers. The extracts contain book text, so keep the repository private unless you have permission to share it.

## Used Prompts

### Prompt 1 — Plan the wiki
```

OPTIONAL: FOR CHAPTERS {START_CHAPTER_NUMBER} TO {END_CHAPTER_NUMBER} ONLY! DO THE FOLLOWING:

Except for the chapters that are already there, do the following.

Read and follow AGENTS.md and Wiki/AGENTS.md.

Our goal is to build a comprehensive, interconnected
second brain based on Head First C#, 5th Edition.

Read the following:
- Wiki/wiki/index.md
- Wiki/wiki/book-map.md
- Wiki/wiki/log.md
- All templates under Wiki/templates/

Analyze all extracted Markdown files under:
Wiki/raw/books/head-first-csharp-5e/extracts/ch{CHAPTER_NUMBER}/

Use original.pdf to verify information whenever necessary.

Identify:
1. Learning objectives.
2. Important C# concepts and terminology.
3. Code examples and their explanations.
4. Exercises and practice opportunities.
5. Relationships between concepts.
6. Prerequisites and learning dependencies.
7. Common mistakes and misconceptions.
8. Material requiring visual verification.

Propose a complete for all chapters ingestion plan.

For each proposed note, include:
- Filename and path
- Purpose
- PDF and printed page ranges
- Related concepts
- Dependencies
- Estimated number of notes

Follow the existing templates and naming conventions.
Avoid duplicate or unnecessarily fragmented notes.
Prioritize understanding, knowledge retention and
interconnected learning.

Do not modify any files yet.
Present the complete plan for my approval.

```
### Prompt 2 — Build the wiki
```
OPTIONAL: FOR CHAPTERS {START_CHAPTER_NUMBER} TO {END_CHAPTER_NUMBER} ONLY! DO THE FOLLOWING:

Except for the chapters that are already there, do the following.

I approve the proposed all the chapters ingestion plan
and all listed file paths.

Proceed with creating the wiki notes for Call the chapters.

Follow AGENTS.md and Wiki/AGENTS.md.

Ensure every note includes:
- Appropriate YAML metadata
- Clear explanations in your own words
- Relevant PDF citations
- Meaningful Obsidian wikilinks
- Original examples where appropriate
- Active recall questions
- Related concepts and learning dependencies

Update the index, book map and activity log.

Preserve all raw files and templates.

Verify all links, citations and metadata upon completion.
Report the files created, concepts identified, coverage
completed and any remaining uncertainties.
```

### Prompt 3 — Validate the wiki
```
OPTIONAL: FOR CHAPTERS {START_CHAPTER_NUMBER} TO {END_CHAPTER_NUMBER} ONLY! DO THE FOLLOWING:

Except for the chapters that are already there, do the following.

Perform a comprehensive read-only audit of all the chapters.

Check for:
- Broken links
- Missing citations
- Unsupported claims
- Duplicate concepts
- Missing learning objectives
- Incorrect YAML metadata
- Incomplete page coverage
- Missing relationships between concepts
- Contradictions and inaccuracies

Compare the wiki against the raw extracts and original PDF.

Provide a structured report with recommended corrections.
Do not modify any files.
```