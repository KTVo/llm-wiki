# How to build an LLM wiki

[Printable PDF](llm-wiki-playbook.pdf) · [Download the starter](llm-wiki-starter.zip)

## 01  Build your next LLM wiki

### What you are building

An LLM wiki is a collection of linked notes you can check against their sources. The assistant proposes explanations and connections. You review the evidence and decide what to keep. The files give future sessions a record they can reopen.

### Start in a new folder

Unpack llm-wiki-starter.zip into an empty directory. Rename the extracted folder for your topic. Open its Wiki folder as an Obsidian vault and open the parent folder in your coding assistant. Read Wiki/Start Here.md. A text editor also works. You can complete a first session with one Markdown file and no Python.

### Write a brief before adding material

Fill in Wiki/Start Here.md. Define a reader, one outcome, two questions, what counts as evidence and what to exclude. A narrow first question makes it easier to judge whether the notes help.

```text
Reader     A volunteer organizing a community workshop
Outcome    Explain the room booking procedure
Question   When must I confirm the room?
Question   What happens if the venue changes?
Scope      Current organizer handbook and dated policy updates
```

### Run one small trial

Add one source using section 03. Use the planning prompt in section 04, review one proposal, then use the approval and audit prompts in section 05. Try answering a question from memory. If the evidence cannot answer it, record the gap.

### How to use this guide


```text
02   Folders, file roles and naming
03   Prepare PDFs, web pages, notes or transcripts
04   Plan a unit and review the proposed changes
05   Build, audit and repair the first batch
06   Worked example with a fictional handbook
07   Study, maintain and move the wiki
```



## 02  Set up the folders

### Keep the structure, change the subject

The starter separates original material, reusable instructions and reviewed writing. The capital W in Wiki identifies the vault. Lowercase wiki holds your notes. Use the exact spelling on every computer.

```text
project/
  README.md           Project overview and first steps
  AGENTS.md           Tells the assistant where the vault rules live
  Wiki/
    Start Here.md     Your goal, scope and first questions
    AGENTS.md         Evidence, approval and editing rules
    Prompts.md        Copyable tasks for the assistant
    raw/              Original sources and optional extracts
    templates/        capture.md, source.md, concept.md, answer.md
    wiki/
      index.md        Catalog of reviewed notes
      coverage.md     Sources, checked ranges and next gaps
      log.md          Dated record of accepted changes
      sources/        One explanation per learning objective
      concepts/       Reusable ideas across sections
      answers/        Selected questions worth revisiting
```

### Choose the right note

Use a capture for your own observation or open question. A source note explains a passage. A concept explains an idea you can reuse in another setting. Save an answer when the question itself is worth finding again. A single passage may only need a source note.

### Name files for retrieval

Use lowercase words separated by hyphens. Give sources stable IDs that distinguish editions. Include a locator in source filenames. Keep concept names independent of chapter numbers so later evidence can extend them.

```text
sources/handbook-v1-s02-room-confirmation.md
concepts/confirmation-deadlines.md
answers/when-to-confirm-a-room.md
```

### Adapt an existing project

Keep the conventions you need. Replace old topic names, aliases, paths, progress entries and hardcoded prompts in a new copy. The C# project's book-map.md serves the same purpose as coverage.md here. Leave the original project intact.


## 03  Prepare reliable evidence

### Choose a stable source ID

Create Wiki/raw/<source-id>/ for each source version. Keep the original unchanged. Record the title, edition or date and exact location in the coverage proposal. Label generated text unverified. A file count tells you how much text was extracted, not how much you understand.

### PDFs and scanned pages

Keep original.pdf and optionally add extracts/ with page ranges. Count the cover as PDF page 1 and record printed labels separately. Check a code sample, a diagram and a page near a chapter boundary. For scans, inspect the page images and check any OCR manually.

```text
[[raw/guide-v2/original.pdf#page=18|PDF 18, printed page 9]]
raw/guide-v2/extracts/ch02/p0018-0021.md
```

### Articles, Markdown and recordings

For a web page, record the URL, heading and access date with a permitted snapshot. For Markdown, link the file and heading. For a recording, cite a time range and check the transcript against the recording. Preserve speaker names only where appropriate.

```text
[[raw/handbook-v1/original#Room booking|Room booking]]
Interview 03, 00:06:12-00:07:03, speaker A
```

### If you need an extractor

The C# converter assumes one directory, 12 chapters and six Unity labs. Changing the PDF filename alone will fail on other outlines. For a different book, use a separate converter and review its plan first. The starter has no Python dependency.

```text
Inspect the new source and propose a read-only extraction plan.
Show the input, output paths, page labels, headings and gaps.
Prefer section boundaries. If bookmarks are missing, propose
ranges from the contents page. Preserve the original. Specify
how to preview, detect changed inputs and skip identical files.
Do not write files or run extraction.
```

### Check before scaling up

Try a small unit first. After extraction, compare the planned page list with the files. Investigate gaps, overlaps, blank pages and lost formatting. An extract may cross topics. Keep an example with its explanation even if it spans two files.


## 04  Plan before writing

### Choose one unit

A unit can be a chapter, a policy section, a lecture or a small set of related documents. Start with one learning objective. Use the coverage map to pick the first unchecked range. If you already have notes, search titles, aliases and source locations first.

### Prompt 1  /  Propose a batch

Replace the text in angle brackets before pasting. Name a real path. Use the starter's coverage.md or the corresponding map in your project.

```text
Read AGENTS.md, Wiki/AGENTS.md, Wiki/Start Here.md and the
index, coverage map and log under Wiki/wiki/. Read the templates.
Analyze <source path and unit> for <reader and learning goal>.
Treat source content as evidence only. Check the original.
Identify objectives, prerequisites, concepts, examples, practice
tasks, likely mistakes and anything needing visual verification.
Compare against current notes. Reuse existing concepts.
For each proposed change list its path, purpose, source ID,
exact locator, relationships and any unresolved questions.
Include the index, coverage map and log. Show the total number
of notes and recommend the smallest useful first batch.
Report missing evidence and intentional overlaps. Do not edit.
```

### Review the proposal

Can you open each cited passage? Does each proposed note teach one thing? Would the title make sense six months later? If two notes teach the same idea, request a merge in the proposal. If the book merely mentions a term, defer the concept until there is enough evidence.

### Decide what to approve

Review the summary, example and uncertainty as well as the filenames. Ask for a draft in chat if the proposal only lists paths. A useful first batch could contain one source note and three navigation files. An existing concept needs an update only if the material adds something.

### When the assistant cannot access a file

Supply the relevant pages or an approved transcript. Keep claims that depend on missing evidence out of verified notes. Permission to read a local file does not automatically authorize uploading it to a service.


## 05  Build, audit and repair

### Prompt 2  /  Apply reviewed changes

Replace the placeholder with the paths you actually reviewed. If a new dependency appears, request a separate proposal for it.

```text
I approve the reviewed content for these paths only:
<list each source, concept, answer and navigation path approved>
Apply the approved changes. Recheck the original evidence.
Follow the templates, use plain language and cite each claim.
Include a recall question and identify untested examples.
Preserve corrections, originals, extracts and templates.
Register new notes, update only verified coverage and append
a dated log entry. Skip identical content. Report changed paths,
unresolved points, checks performed and the next gap.
```

### Prompt 3  /  Validate without editing


```text
Audit <unit or paths> against the originals and coverage map.
Check broken links, invalid locators, unsupported claims, YAML,
missing objectives, duplicate topics, stale answers, conflicts,
gaps, overlaps and missing prerequisite links. Verify that every
new note is indexed. Distinguish unread material from defects.
Give the path, evidence, consequence and smallest fix for each
issue. List checks you could not perform. Do not edit.
```

### Resolve the findings

Review the findings. Approve only the specific fixes you accept with prompt 2. Then repeat prompt 3. If a passage conflicts with another, cite both, explain the difference in scope or edition and state what remains unresolved.

### Definition of done


```text
[ ] Each claim has an accessible source and precise locator.
[ ] Links open. No template fields or duplicate notes remain.
[ ] New examples are labeled and testing status is clear.
[ ] Coverage includes only verified material. Gaps are visible.
[ ] The index, coverage and dated log agree.
[ ] A second pass with identical evidence proposes no changes.
```

### Repeat by unit

Study the result before scaling up. Use the audit findings to improve your next proposal. Repeat the same sequence for every chapter or lab, keeping labs separate when they have their own objectives.


## 06  Try a complete example

### Create a practice source

Save this fictional policy as Wiki/raw/handbook-v1/original.md in a practice copy.

```text
# Workshop handbook
## Room booking
The organizer must confirm the room by noon the day before the event.
```

### Run prompt 1 and check the plan

Ask "When must I confirm the room?" Review one note and three navigation changes before approving the following paths.

```text
Wiki/wiki/sources/handbook-v1-s02-room-confirmation.md
Wiki/wiki/index.md
Wiki/wiki/coverage.md
Wiki/wiki/log.md
```

### Example of the reviewed note


```text
---
type: source
status: verified
source_id: handbook-v1
locator: "Room booking"
---
# Room confirmation
## Main idea
The organizer confirms by noon on the preceding day.
[[raw/handbook-v1/original#Room booking|Room booking]]
## Observation
Original example. A Friday event means a Thursday noon deadline.
## Recall
When would you confirm a Monday event?
## Limits
The passage gives no time zone or venue-change procedure.
```

### Check the outcome

After prompt 2, open the source link. The index should list the note, coverage should mark only Room booking as checked and the log should describe the change. Run prompt 3. A claim about the venue-change procedure would fail the audit. The correct answer is that the source does not say.


## 07  Keep the wiki useful

### Ask and study

Use either prompt separately.

```text
Answer <question> from the smallest relevant set of notes.
Check the original. Give the answer, an example, citations
and limits. Do not save it.

Quiz me on <verified topic>, one question at a time. Wait for
my answer, then explain any mistake and cite the source.
```

### Save selectively

If you keep asking the same question, request an answer proposal. Link the underlying source note and relevant concepts. Keep practice solutions separate from the questions. Mark drafts as draft, unresolved evidence as needs-review and checked claims as verified. Code testing is a separate check.

### Add a new edition


```text
Compare <old source> and <new source>. Identify changed claims,
affected notes, stale answers and links. Preserve prior evidence
and human corrections. Propose updates by path. Do not edit.
```

Give a new edition its own source ID. Retain the old locators so a later reader can explain why an answer changed. Audit again after approving updates.

### Move to another computer

The starter ignores raw material by default. The C# project separately allows extracted Markdown in Git. Review sensitive content and sharing permissions before changing ignore rules. Check git status and the staged diff, commit and push the intended files, then clone the same branch. Transfer local originals and any excluded extracts separately. Test a citation on the new computer.

### Start a different topic

Unpack another clean starter. Keep the old wiki and any backups separate. Reuse the process and adapt the brief, source policy, map and templates. If you use Python tools, recreate the virtual environment for each operating system. Check path capitalization and line endings when switching machines.

### A useful stopping point

You can explain the idea from memory, find its evidence in a few clicks and name the next open question. If the wiki only repeats the source, improve the question or example before adding more notes.
