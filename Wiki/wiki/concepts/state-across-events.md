---
type: concept
status: verified
book: head-first-csharp-5e
aliases: ["Game state","State between callbacks"]
---
# State across events

## Rule and evidence
A field belongs to the page instance in this example. It can carry a value from one invocation to the next. In [[wiki/sources/ch01-p0094-0097-handling-animal-clicks|the matching handler]], `lastClicked` keeps a button reference, `findingMatch` records whether a choice is pending, and `matchesFound` counts completed pairs. The three declarations sit outside the method body. [[raw/books/head-first-csharp-5e/original.pdf#page=94|PDF 94]] [[raw/books/head-first-csharp-5e/original.pdf#page=95|PDF 95]] [[raw/books/head-first-csharp-5e/original.pdf#page=96|PDF 96]]

Trace the difference between remembering a button and changing its contents. After a match, a reference can still point to a button whose `Text` has been cleared. That detail matters when investigating [[wiki/sources/ch01-p0098-0100-debugging-unexpected-matches|a repeated click on a blank]]. [[raw/books/head-first-csharp-5e/original.pdf#page=95|PDF 95]] [[raw/books/head-first-csharp-5e/original.pdf#page=98|PDF 98]] [[raw/books/head-first-csharp-5e/original.pdf#page=100|PDF 100]]

The [[wiki/sources/ch01-p0104-0105-understanding-timer-ticks|timer]] uses another field to accumulate tenths over successive calls. It resets the field for the next round after writing the displayed time. A value on screen and a value held for future calls can differ. [[raw/books/head-first-csharp-5e/original.pdf#page=104|PDF 104]] [[raw/books/head-first-csharp-5e/original.pdf#page=105|PDF 105]]

## Original example
**Original C# class fragment · tested in memory on .NET 10.** Put these members inside a scorekeeper class and use one instance for the round.

```csharp
int points = 0;

public int RecordClick(bool earnedPoint)
{
    if (earnedPoint)
    {
        points++;
    }
    return points;
}
```

## Recall
Predict the three return values for `true`, `false`, `true`. What changes if you move `int points = 0;` into the first line of the method body?

## Related concepts
- Review [[wiki/concepts/csharp-statements-and-methods|method boundaries]] to locate declarations that sit outside a method.
- Follow [[wiki/concepts/event-handlers|event handlers]] to see when stored information is read again.
- Use [[wiki/concepts/boolean-conditions|conditions]] to decide which transitions are allowed.
- During [[wiki/concepts/build-errors-and-logic-bugs|debugging]], track the first unexpected change in a field.
- Compare a click counter with the repeated calls of a [[wiki/concepts/dispatcher-timers|dispatcher timer]].
