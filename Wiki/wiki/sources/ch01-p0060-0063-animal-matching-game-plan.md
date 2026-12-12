---
type: source
status: verified
book: head-first-csharp-5e
unit: ch01
pdf_start: 60
pdf_end: 63
printed_pages: "18–21"
---
# Plan the Animal Matching Game in five stages

## Main idea
Once you can run a console app in [[wiki/sources/ch01-p0048-0050-first-console-app|Visual Studio]] or [[wiki/sources/ch01-p0056-0059-vscode-console-projects|VS Code]], describe what a player should see before you choose how to implement it. The Animal Matching Game starts a round with eight pairs on sixteen buttons. A first selection changes color, successful pairs clear, and finishing the round exposes replay and the final time. [[raw/books/head-first-csharp-5e/original.pdf#page=60|PDF 60]] [[raw/books/head-first-csharp-5e/original.pdf#page=61|PDF 61]]

## Book observation
The chapter uses [[wiki/concepts/incremental-development|five increments]]. Give each one a visible test before adding the next. [[raw/books/head-first-csharp-5e/original.pdf#page=62|PDF 62]] [[raw/books/head-first-csharp-5e/original.pdf#page=63|PDF 63]]

1. [[wiki/sources/ch01-p0064-0067-creating-a-maui-project|Create the project]]. Does the starter page open? [[raw/books/head-first-csharp-5e/original.pdf#page=66|PDF 66]]
2. [[wiki/sources/ch01-p0076-0079-flexlayout-button-grid|Lay out the page]]. Do the buttons fit and wrap? [[raw/books/head-first-csharp-5e/original.pdf#page=76|PDF 76]]
3. [[wiki/sources/ch01-p0084-0087-randomizing-animal-buttons|Deal the animals]]. Does each animal appear twice? [[raw/books/head-first-csharp-5e/original.pdf#page=88|PDF 88]]
4. [[wiki/sources/ch01-p0094-0097-handling-animal-clicks|Handle clicks]]. Can you complete a round and start another? [[raw/books/head-first-csharp-5e/original.pdf#page=98|PDF 98]]
5. [[wiki/sources/ch01-p0101-0103-starting-a-game-timer|Add timing]]. Can you see a final time after the last match? [[raw/books/head-first-csharp-5e/original.pdf#page=105|PDF 105]]

**Design exercise.** Imagine a version with no time limit and no winner. Which actions would still make it a game for you? Compare your reasoning with the design discussion on [[raw/books/head-first-csharp-5e/original.pdf#page=61|PDF 61]].

## Recall
What would you choose as the earliest checkpoint for testing the board's layout independently of matching and timing?

## Limits
The overview suggests dealing when the app loads. The later implementation uses a replay click to start a round, so opening the page and starting play are separate [[wiki/concepts/state-across-events|states]]. Compare [[raw/books/head-first-csharp-5e/original.pdf#page=63|PDF 63]] with [[raw/books/head-first-csharp-5e/original.pdf#page=82|PDF 82]] and [[raw/books/head-first-csharp-5e/original.pdf#page=87|PDF 87]]. This plan follows the MAUI project. The Blazor alternative is a separate guide. [[raw/books/head-first-csharp-5e/original.pdf#page=60|PDF 60]]
