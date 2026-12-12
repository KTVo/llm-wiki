---
type: concept
status: verified
book: head-first-csharp-5e
aliases: ["C# statements","Method bodies"]
---
# C# statements and methods

## Rule and evidence
Read a method as a named unit of work. Its body groups statements inside braces. In [[wiki/sources/ch01-p0051-0053-exploring-the-ide|the first console program]], a `//` comment addresses the reader and a call to `Console.WriteLine` asks the program to produce output. [[raw/books/head-first-csharp-5e/original.pdf#page=51|PDF 51]] [[raw/books/head-first-csharp-5e/original.pdf#page=52|PDF 52]] [[raw/books/head-first-csharp-5e/original.pdf#page=81|PDF 81]]

Inside [[wiki/sources/ch01-p0080-0083-controlling-game-visibility|the replay handler]], an assignment changes a property. The order and spelling of the statements matter. The diagram on [[raw/books/head-first-csharp-5e/original.pdf#page=81|PDF 81]] overgeneralizes the semicolon rule. The assignments and calls shown here end in semicolons. The `if` blocks in the [[wiki/sources/ch01-p0094-0097-handling-animal-clicks|animal handler]] finish at their closing braces. [[raw/books/head-first-csharp-5e/original.pdf#page=82|PDF 82]] [[raw/books/head-first-csharp-5e/original.pdf#page=83|PDF 83]] [[raw/books/head-first-csharp-5e/original.pdf#page=95|PDF 95]]

A `void` click handler performs work without returning a value. The [[wiki/sources/ch01-p0104-0105-understanding-timer-ticks|timer callback]] returns a `bool` that determines whether another tick is requested. Trace the first `return` reached on a particular path. [[raw/books/head-first-csharp-5e/original.pdf#page=81|PDF 81]] [[raw/books/head-first-csharp-5e/original.pdf#page=104|PDF 104]] [[raw/books/head-first-csharp-5e/original.pdf#page=105|PDF 105]]

## Original example
**Original C# method · tested in memory on .NET 10.** Place this method inside a class and call it with `Greet("Mina")`.

```csharp
static void Greet(string name)
{
    // Keep the greeting on its own line.
    Console.WriteLine("Welcome, " + name);
    Console.WriteLine("Ready to start?");
}
```

## Recall
How many output lines would two calls produce? What would change if you moved the second call to `WriteLine` above the first?

## Related concepts
- Use a [[wiki/concepts/dotnet-project-templates|console project]] to observe the effect of a method call.
- Look at [[wiki/concepts/event-handlers|event handlers]] for methods invoked by an action.
- Compare [[wiki/concepts/foreach-loops|loops]], which repeat work, with [[wiki/concepts/boolean-conditions|conditions]], which select a path.
- Trace [[wiki/concepts/dispatcher-timers|a timer callback]] to see why a caller might need a return value.
