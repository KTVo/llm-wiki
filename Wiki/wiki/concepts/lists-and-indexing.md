---
type: concept
status: verified
book: head-first-csharp-5e
aliases: ["List<T>","List indexes","Collection expressions"]
---
# Lists and indexing

## Rule and evidence
A `List<string>` stores strings in order. A collection expression such as `["A", "B", "A"]` can initialize that list. Equal values can occupy different positions. The [[wiki/sources/ch01-p0084-0087-randomizing-animal-buttons|game's paired list]] relies on that distinction. [[raw/books/head-first-csharp-5e/original.pdf#page=84|PDF 84]] [[raw/books/head-first-csharp-5e/original.pdf#page=85|PDF 85]] [[raw/books/head-first-csharp-5e/original.pdf#page=86|PDF 86]] [[raw/books/head-first-csharp-5e/original.pdf#page=87|PDF 87]]

`Count` tells you how many entries remain. For a nonempty list, positions start at zero and end one below `Count`. The game uses `Random.Shared.Next` with the current count, reads the selected value by index and removes that position with `RemoveAt`. This is a draw without replacement. Compare the [[wiki/sources/ch01-p0088-0091-reading-and-tracing-code|statement exercise]] with the ordered code. [[raw/books/head-first-csharp-5e/original.pdf#page=86|PDF 86]] [[raw/books/head-first-csharp-5e/original.pdf#page=87|PDF 87]] [[raw/books/head-first-csharp-5e/original.pdf#page=89|PDF 89]] [[raw/books/head-first-csharp-5e/original.pdf#page=90|PDF 90]]

## Original example
**Original C# method · tested in memory on .NET 10.** Call this method with a nonempty list such as `List<string> names = ["Ada", "Bo", "Cy"];`. The caller keeps the same list between draws.

```csharp
static string Draw(List<string> names)
{
    int index = Random.Shared.Next(names.Count);
    string chosen = names[index];
    names.RemoveAt(index);
    return chosen;
}
```

## Recall
After two draws, which index can still be used? What would the caller need to check before asking for a fourth name?

## Related concepts
- Start with [[wiki/concepts/csharp-statements-and-methods|statements and methods]] to trace the order of read, removal and return.
- Compare the changing list with the buttons visited by [[wiki/concepts/foreach-loops|foreach]].
- Use [[wiki/concepts/boolean-conditions|a condition]] to decide whether a draw is possible before indexing the list.
