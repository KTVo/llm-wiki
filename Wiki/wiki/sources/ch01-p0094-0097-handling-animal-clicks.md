---
type: source
status: verified
book: head-first-csharp-5e
unit: ch01
pdf_start: 94
pdf_end: 97
printed_pages: "52–55"
---
# Follow two clicks through the match handler

## Main idea
After [[wiki/sources/ch01-p0084-0087-randomizing-animal-buttons|dealing the board]] and [[wiki/sources/ch01-p0088-0091-reading-and-tracing-code|tracing the setup]], follow a different [[wiki/concepts/event-handlers|handler]] for animal clicks. Each invocation receives one sender. A comparison needs information from two clicks, so the page keeps [[wiki/concepts/state-across-events|state between events]]. [[raw/books/head-first-csharp-5e/original.pdf#page=94|PDF 94]] [[raw/books/head-first-csharp-5e/original.pdf#page=95|PDF 95]]

On a first selection, watch the background turn red. On the next click, follow the button comparison and then the reset to light blue. The end-of-round check ties the number of matches to whether the board or the replay button is visible. [[raw/books/head-first-csharp-5e/original.pdf#page=94|PDF 94]] [[raw/books/head-first-csharp-5e/original.pdf#page=95|PDF 95]] [[raw/books/head-first-csharp-5e/original.pdf#page=96|PDF 96]]

## Book observation
**Trace first.** On [[raw/books/head-first-csharp-5e/original.pdf#page=95|PDF 95]], make a row for each click and columns for `lastClicked`, `findingMatch`, `matchesFound`, button colors and displayed text. Try two different animals, the same button twice and a genuine pair. Mark which [[wiki/concepts/boolean-conditions|conditions]] each case reaches. Predict the screen after the eighth match.

**Check afterward.** Compare your rows with the marked blocks on [[raw/books/head-first-csharp-5e/original.pdf#page=96|PDF 96]]. Pay attention to the fields above the method, the statements inside the match test and the color changes outside that inner test. A cleared button contains a space. [[raw/books/head-first-csharp-5e/original.pdf#page=95|PDF 95]] [[raw/books/head-first-csharp-5e/original.pdf#page=96|PDF 96]]

**Build experiment.** The book temporarily inserts `Xyz` on its own line. Inspect the Error List, remove that line and build again. Record what the [[wiki/concepts/build-errors-and-logic-bugs|build diagnostics]] can tell you about the code. [[raw/books/head-first-csharp-5e/original.pdf#page=97|PDF 97]]

## Recall
Which values must survive after the handler returns? Which changes would you expect after a mismatch, even though the match count stays the same?

## Limits
The overview describes searching a list. The listing directly compares two buttons and changes their `Text` properties. Inspect the implementation on [[raw/books/head-first-csharp-5e/original.pdf#page=95|PDF 95]] and [[raw/books/head-first-csharp-5e/original.pdf#page=96|PDF 96]] alongside the diagram on [[raw/books/head-first-csharp-5e/original.pdf#page=94|PDF 94]]. This first version intentionally contains the [[wiki/sources/ch01-p0098-0100-debugging-unexpected-matches|unexpected-match bug]]. [[raw/books/head-first-csharp-5e/original.pdf#page=98|PDF 98]]
