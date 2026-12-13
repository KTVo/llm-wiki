---
type: concept
status: verified
book: head-first-csharp-5e
aliases: ["while loops","do/while","for loops"]
---
# Condition-driven loops: while, do/while and for

## Rule and evidence
Loops repeat a block of statements while a condition is true or false. A `while` loop tests the condition first and runs its body only if the test is true, so it can skip the body entirely. A `do/while` loop runs its body once first, then tests the condition, so it always executes at least one iteration even when the condition is false from the start. A `for` loop has three parts: an initializer, a conditional test and an iterator; the test runs at the beginning of each iteration and the iterator at the end. [[raw/books/head-first-csharp-5e/original.pdf#page=121|PDF 121]]

A loop whose conditional test never becomes false runs forever (an infinite loop). Every loop should include code that eventually makes the test false. [[raw/books/head-first-csharp-5e/original.pdf#page=123|PDF 123]] This concept overlaps with [[wiki/concepts/foreach-loops|foreach loops]], which covers visiting each item in a sequence; the book defers the condition-driven loop forms to this chapter. [[raw/books/head-first-csharp-5e/original.pdf#page=121|PDF 121]]

## Original example
**Original C# method · tested in memory on .NET 10.** Call `LoopDemo(5)`.

```csharp
static void LoopDemo(int start)
{
    int n = start;
    while (n > 0) { n--; }            // while tests first; runs until n <= 0
    do { n--; } while (n > 0);        // do/while runs once, then tests
    for (int i = 0; i < 3; i++) { Console.WriteLine("i = " + i); }
}
```

Tested: `LoopDemo(5)` prints `i = 0`, `i = 1`, `i = 2` (only the for loop prints; the while and do/while change `n` without printing).

## Recall
With `start` set to 0, how many times does each of the three loops run, and which loop still executes a body?

## Related concepts
- Compare with [[wiki/concepts/foreach-loops|foreach loops]], which iterates over a sequence rather than a condition.
- Use [[wiki/concepts/boolean-conditions|Boolean conditions]] to reason about the loop's test.
- Trace loop iterations during [[wiki/concepts/build-errors-and-logic-bugs|debugging]] to find where a value diverges.