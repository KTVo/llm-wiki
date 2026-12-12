---
type: concept
status: verified
book: head-first-csharp-5e
aliases: ["Dispatcher.StartTimer","Timer callbacks"]
---
# Dispatcher timers and callbacks

## Rule and evidence
A dispatcher timer schedules a method to run repeatedly. In [[wiki/sources/ch01-p0101-0103-starting-a-game-timer|the game's scheduling call]], the interval is a `TimeSpan` and `TimerTick` is the callback. The replay method starts one timer after the entire loop finishes. The IDE generates a `bool` method stub whose behavior still needs to be written. [[raw/books/head-first-csharp-5e/original.pdf#page=101|PDF 101]] [[raw/books/head-first-csharp-5e/original.pdf#page=102|PDF 102]] [[raw/books/head-first-csharp-5e/original.pdf#page=103|PDF 103]]

Read [[wiki/sources/ch01-p0104-0105-understanding-timer-ticks|one tick]] as a decision about future calls. Returning `true` requests another tick. Returning `false` stops repetition. The book checks whether the page is loaded before touching its controls and later uses the replay button's visibility to recognize the end of a round. [[raw/books/head-first-csharp-5e/original.pdf#page=104|PDF 104]] [[raw/books/head-first-csharp-5e/original.pdf#page=105|PDF 105]]

A requested interval and actual elapsed time can diverge. If ten ticks take longer than a second to arrive, the game still adds just one second to the display. Delayed callbacks make this clock run slow. [[raw/books/head-first-csharp-5e/original.pdf#page=105|PDF 105]]

## Original example
**Original C# class fragment · tested in memory on .NET 10.** Imagine a three-tick countdown. Call the method on the same instance and stop calling it when it returns `false`. This example isolates the callback from the UI scheduler.

```csharp
int remaining = 3;

public bool CountDownTick()
{
    remaining--;
    Console.WriteLine(remaining);
    return remaining > 0;
}
```

## Recall
Predict the value printed and the Boolean returned at each call. If a callback runs late, what changes about the count and what changes about elapsed time?

## Related concepts
- Review [[wiki/concepts/csharp-statements-and-methods|method return values]] to see what the dispatcher receives.
- Use [[wiki/concepts/state-across-events|a field]] to carry a count across calls.
- Read [[wiki/concepts/boolean-conditions|the conditions]] that allow work to continue.
- Compare the scheduler with [[wiki/concepts/event-handlers|user-triggered events]] to distinguish starting a timer from handling one tick.
- Revisit [[wiki/concepts/build-errors-and-logic-bugs|diagnostics]] if the callback is missing or still contains a generated placeholder.
