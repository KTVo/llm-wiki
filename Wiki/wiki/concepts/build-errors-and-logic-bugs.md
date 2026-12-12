---
type: concept
status: verified
book: head-first-csharp-5e
aliases: ["Build errors","Logic bugs","Debugging"]
---
# Build errors and logic bugs

## Rule and evidence
A build error prevents the edited program from building. A logic bug can survive a successful build and appear only under particular inputs. Compare [[wiki/sources/ch01-p0080-0083-controlling-game-visibility|the misplaced-brace warning]], [[wiki/sources/ch01-p0094-0097-handling-animal-clicks|the deliberate invalid line]] and [[wiki/sources/ch01-p0098-0100-debugging-unexpected-matches|the early win]]. [[raw/books/head-first-csharp-5e/original.pdf#page=83|PDF 83]] [[raw/books/head-first-csharp-5e/original.pdf#page=97|PDF 97]] [[raw/books/head-first-csharp-5e/original.pdf#page=98|PDF 98]]

For a build failure, use the diagnostic, file and location to inspect the relevant statement. In the [[wiki/sources/ch01-p0101-0103-starting-a-game-timer|timer example]], the missing `TimerTick` name leads to a Quick Action that creates a method. The generated body still throws `NotImplementedException`. Supplying the method's name and signature leaves its behavior to implement. [[raw/books/head-first-csharp-5e/original.pdf#page=97|PDF 97]] [[raw/books/head-first-csharp-5e/original.pdf#page=102|PDF 102]] [[raw/books/head-first-csharp-5e/original.pdf#page=103|PDF 103]]

For incorrect behavior, write down the shortest sequence you can reproduce, identify the value that diverges from your expectation and trace where it changes. Make a focused correction, then repeat the failure case and a case that already worked. [[raw/books/head-first-csharp-5e/original.pdf#page=98|PDF 98]] [[raw/books/head-first-csharp-5e/original.pdf#page=99|PDF 99]] [[raw/books/head-first-csharp-5e/original.pdf#page=100|PDF 100]]

## Original example
**Original C# method · deliberately faulty, tested in memory on .NET 10.** A receipt should add a delivery charge once per order. Compare orders of one and three items at five units each, with a delivery charge of two.

```csharp
static int Total(int count, int price, int delivery)
{
    return count * (price + delivery);
}
```

## Recall
Which order could conceal the mistake? What evidence would distinguish an arithmetic rule that is wrong from a compiler error?

## Related concepts
- First build a [[wiki/concepts/dotnet-project-templates|starter project]] to establish that the tools work.
- Read the [[wiki/concepts/csharp-statements-and-methods|statement]] named in a diagnostic and its surrounding block.
- Use [[wiki/concepts/incremental-development|small changes]] to narrow the search.
- Compare [[wiki/concepts/state-across-events|stored state]] before and after the [[wiki/concepts/boolean-conditions|condition]] that allows a change.
