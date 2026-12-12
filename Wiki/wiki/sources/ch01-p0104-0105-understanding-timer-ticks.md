---
type: source
status: verified
book: head-first-csharp-5e
unit: ch01
pdf_start: 104
pdf_end: 105
printed_pages: "62–63"
---
# Trace a timer tick through update, stop and reset

## Main idea
The [[wiki/sources/ch01-p0101-0103-starting-a-game-timer|scheduled callback]] has two responsibilities. Update the displayed time when the page is available, then tell the dispatcher whether to schedule another tick. The `bool` returned by `TimerTick` carries that decision. [[raw/books/head-first-csharp-5e/original.pdf#page=104|PDF 104]] [[raw/books/head-first-csharp-5e/original.pdf#page=105|PDF 105]]

## Book observation
Trace the [[wiki/concepts/boolean-conditions|branches]] in order. An unloaded page causes an early `return false`. Otherwise the method increments the `tenthsOfSecondsElapsed` [[wiki/concepts/state-across-events|field]], divides by `10F` and formats the result with `"0.0s"` for `TimeElapsed.Text`. The line break in the listing splits one assignment across two printed lines. [[raw/books/head-first-csharp-5e/original.pdf#page=104|PDF 104]] [[raw/books/head-first-csharp-5e/original.pdf#page=105|PDF 105]]

The callback checks `PlayAgainButton.IsVisible` after updating the label. When replay is visible, it resets the counter and returns `false`. Otherwise it returns `true`. This order lets a final value stay on the label even though the counter is ready for a new round. [[raw/books/head-first-csharp-5e/original.pdf#page=104|PDF 104]] [[raw/books/head-first-csharp-5e/original.pdf#page=105|PDF 105]]

## Recall
Trace a tick with the counter at 24, the page loaded and replay newly visible. What will the player see, what will the field hold, and will another tick be requested?

## Limits
One sentence in the callout on [[raw/books/head-first-csharp-5e/original.pdf#page=105|PDF 105]] reverses the game-state description. The condition and both listings put the reset in the replay-visible branch. The [[wiki/concepts/dispatcher-timers|timer]] can also run late, so counting ticks gives an estimate. Keep that limitation in mind during [[wiki/sources/ch01-p0106-0106-review-and-improvements|the final review]]. [[raw/books/head-first-csharp-5e/original.pdf#page=104|PDF 104]] [[raw/books/head-first-csharp-5e/original.pdf#page=105|PDF 105]]
