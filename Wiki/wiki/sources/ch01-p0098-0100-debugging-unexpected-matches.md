---
type: source
status: verified
book: head-first-csharp-5e
unit: ch01
pdf_start: 98
pdf_end: 100
printed_pages: "56–58"
---
# Investigate a win with animals still on the board

## Main idea
A game can build and still declare victory too early. Begin with the [[wiki/sources/ch01-p0094-0097-handling-animal-clicks|first version of the click handler]]. Describe a repeatable sequence that separates what the player did from what the program counted. [[raw/books/head-first-csharp-5e/original.pdf#page=98|PDF 98]] [[raw/books/head-first-csharp-5e/original.pdf#page=99|PDF 99]]

## Book observation
**Reproduce.** Clear one real pair, then alternate clicks on those cleared buttons. Compare the apparent number of pairs removed with the point at which replay appears. Also try mismatches, clicking outside the buttons and clicking the elapsed-time label. [[raw/books/head-first-csharp-5e/original.pdf#page=98|PDF 98]]

**Investigate.** Work backward from the end-of-round test. Find the operation that advances `matchesFound` and predict whether it can run when the board loses no new animals. Track the remembered button as well as the current one. [[raw/books/head-first-csharp-5e/original.pdf#page=95|PDF 95]] [[raw/books/head-first-csharp-5e/original.pdf#page=99|PDF 99]]

**Check afterward.** Compare your hypothesis with the changed [[wiki/concepts/boolean-conditions|condition]] on [[raw/books/head-first-csharp-5e/original.pdf#page=100|PDF 100]]. Retest the original sequence, then confirm that two different buttons showing a real pair can still score. Treat both checks as part of [[wiki/concepts/incremental-development|the same change]].

## Recall
Which observation would distinguish an incorrect winning threshold from an incorrect increment? How would you show that a fix preserves valid matches?

## Limits
The example targets one error in the match test. The retest covers repeated clicks on cleared buttons. Other [[wiki/concepts/state-across-events|state transitions]] need their own tests. Compare this with [[wiki/concepts/build-errors-and-logic-bugs|a build failure]] before moving to [[wiki/sources/ch01-p0101-0103-starting-a-game-timer|the game timer]]. [[raw/books/head-first-csharp-5e/original.pdf#page=97|PDF 97]] [[raw/books/head-first-csharp-5e/original.pdf#page=98|PDF 98]] [[raw/books/head-first-csharp-5e/original.pdf#page=100|PDF 100]]
