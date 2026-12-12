---
type: concept
status: verified
book: head-first-csharp-5e
aliases: ["foreach","Collection traversal"]
---
# foreach loops

## Rule and evidence
A `foreach` loop takes each item in a sequence in turn and runs its body for that item. In [[wiki/sources/ch01-p0084-0087-randomizing-animal-buttons|the animal deal]], `AnimalButtons.Children.OfType<Button>()` supplies the buttons. Read `var button` here as the current `Button` from that sequence. [[raw/books/head-first-csharp-5e/original.pdf#page=86|PDF 86]] [[raw/books/head-first-csharp-5e/original.pdf#page=87|PDF 87]] [[raw/books/head-first-csharp-5e/original.pdf#page=106|PDF 106]]

To [[wiki/sources/ch01-p0088-0091-reading-and-tracing-code|trace the loop]], draw two columns. The left column identifies the current button. The right tracks the number of emoji still available. Assigning a string changes the button's text, and removing an entry changes the separate list. The loop advances through the buttons. [[raw/books/head-first-csharp-5e/original.pdf#page=86|PDF 86]] [[raw/books/head-first-csharp-5e/original.pdf#page=87|PDF 87]] [[raw/books/head-first-csharp-5e/original.pdf#page=89|PDF 89]] [[raw/books/head-first-csharp-5e/original.pdf#page=90|PDF 90]]

The [[wiki/sources/ch01-p0106-0106-review-and-improvements|chapter review]] highlights iteration as a reusable idea. The book defers more loop forms to Chapter 2. [[raw/books/head-first-csharp-5e/original.pdf#page=86|PDF 86]] [[raw/books/head-first-csharp-5e/original.pdf#page=106|PDF 106]]

## Original example
**Original C# method · tested in memory on .NET 10.** Imagine passing a list containing tea, pears and rice to this method.

```csharp
static void PrintList(List<string> items)
{
    foreach (var item in items)
    {
        Console.WriteLine("- " + item);
    }
    Console.WriteLine("End of list");
}
```

## Recall
Which line still prints when the list is empty? How would moving the final statement inside the braces change the output?

## Related concepts
- Review [[wiki/concepts/csharp-statements-and-methods|blocks of statements]] to identify the repeated work.
- Use [[wiki/concepts/lists-and-indexing|lists and indexing]] to distinguish visiting an item from selecting one by position.
- Find the buttons in the [[wiki/concepts/xaml-control-trees|control tree]] to see where the game's sequence comes from.
- Compare repetition with [[wiki/concepts/boolean-conditions|a conditional decision]] inside one iteration.
