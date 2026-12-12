---
type: concept
status: verified
book: head-first-csharp-5e
aliases: ["Boolean expressions","Conditional logic"]
---
# Boolean conditions and decisions

## Rule and evidence
An `if` evaluates a Boolean condition. The true branch runs when the test succeeds. An `else` takes the other path. In [[wiki/sources/ch01-p0094-0097-handling-animal-clicks|the click handler]], `findingMatch = true` changes a field, while `findingMatch == false` asks about its current value. The `++` operation advances the count by one. [[raw/books/head-first-csharp-5e/original.pdf#page=95|PDF 95]] [[raw/books/head-first-csharp-5e/original.pdf#page=96|PDF 96]] [[raw/books/head-first-csharp-5e/original.pdf#page=100|PDF 100]]

Read a compound test one question at a time. The [[wiki/sources/ch01-p0098-0100-debugging-unexpected-matches|match investigation]] separates button identity (`!=`) from text equality (`==`). The `&&` operator requires both conditions to hold. A further check uses `!` to negate `String.IsNullOrWhiteSpace` so that a space cannot qualify as an animal. [[raw/books/head-first-csharp-5e/original.pdf#page=95|PDF 95]] [[raw/books/head-first-csharp-5e/original.pdf#page=98|PDF 98]] [[raw/books/head-first-csharp-5e/original.pdf#page=100|PDF 100]]

In [[wiki/sources/ch01-p0104-0105-understanding-timer-ticks|the timer]], a condition can leave a method early. When `!this.IsLoaded` holds, the callback returns before trying to update the page. [[raw/books/head-first-csharp-5e/original.pdf#page=104|PDF 104]] [[raw/books/head-first-csharp-5e/original.pdf#page=105|PDF 105]]

## Original example
**Original C# method · tested in memory on .NET 10.** A player qualifies for a bonus if the score reaches ten and the player has a name.

```csharp
static bool Qualifies(int score, string name)
{
    return score >= 10 && !string.IsNullOrWhiteSpace(name);
}
```

## Recall
Predict the results for `(9, "Sol")`, `(10, "Sol")` and `(11, " ")`. Which single change would test the score boundary without changing the name?

## Related concepts
- Begin with [[wiki/concepts/csharp-statements-and-methods|statements and return values]] to distinguish performing work from choosing a path.
- Use [[wiki/concepts/state-across-events|state across events]] to decide which values a click should examine.
- Compare a failing case with a passing one during [[wiki/concepts/build-errors-and-logic-bugs|debugging]].
- Trace the two stop conditions in [[wiki/concepts/dispatcher-timers|a timer callback]].
