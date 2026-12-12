---
type: source
status: verified
book: head-first-csharp-5e
unit: ch01
pdf_start: 101
pdf_end: 103
printed_pages: "59–61"
---
# Schedule the game timer and generate its callback

## Main idea
After [[wiki/sources/ch01-p0098-0100-debugging-unexpected-matches|checking the win condition]], time a round by scheduling a [[wiki/concepts/dispatcher-timers|recurring callback]]. In the replay [[wiki/concepts/event-handlers|handler]], the timer starts after [[wiki/sources/ch01-p0084-0087-randomizing-animal-buttons|the dealing loop]] finishes. That placement schedules it once for the whole board. [[raw/books/head-first-csharp-5e/original.pdf#page=101|PDF 101]] [[raw/books/head-first-csharp-5e/original.pdf#page=102|PDF 102]]

## Book observation
The call to `Dispatcher.StartTimer` receives `TimeSpan.FromSeconds(.1)` and the method name `TimerTick`. The first argument requests a tenth of a second between ticks. The second identifies the method the timer should call. [[raw/books/head-first-csharp-5e/original.pdf#page=102|PDF 102]]

**Practice.** Find the closing brace of the loop and the closing brace of the replay method. Predict what would happen if the timer were scheduled inside the loop. Then inspect the diagnostic for the missing [[wiki/concepts/csharp-statements-and-methods|method]] on [[raw/books/head-first-csharp-5e/original.pdf#page=102|PDF 102]] and the Quick Actions preview on [[raw/books/head-first-csharp-5e/original.pdf#page=103|PDF 103]].

## Recall
What return type does the IDE propose for `TimerTick`? What work remains after accepting that suggestion?

## Limits
The introductory page sketch mentions the first animal click, but the implemented timer starts with the replay action. Compare [[raw/books/head-first-csharp-5e/original.pdf#page=68|PDF 68]] with [[raw/books/head-first-csharp-5e/original.pdf#page=102|PDF 102]]. The generated method throws `NotImplementedException`. Resolving the [[wiki/concepts/build-errors-and-logic-bugs|missing name]] is only the first step. Replace that stub with [[wiki/sources/ch01-p0104-0105-understanding-timer-ticks|the callback behavior]]. [[raw/books/head-first-csharp-5e/original.pdf#page=103|PDF 103]] [[raw/books/head-first-csharp-5e/original.pdf#page=104|PDF 104]]
