---
type: concept
status: verified
book: head-first-csharp-5e
aliases: ["Random class","Random.Shared","Next","NextDouble","Convert.ToBoolean"]
---
# The Random class: Random.Shared, Next, NextDouble and Convert

## Rule and evidence
The `Random` class generates random numbers. `Random.Shared` returns an instance of the `Random` class. `Random.Shared.Next()` returns a random int. `Random.Shared.Next(10)` returns random numbers from 0 to 9. `Random.Shared.Next(1, 7)` returns random numbers from 1 to 6. `Random.Shared.NextDouble()` generates a floating-point number from 0.0 up to 1.0. You can multiply a random double to generate much larger random double values. `Convert.ToBoolean` converts an int to a bool—use `Random.Shared.Next(2)` to simulate a coin toss (0 or 1). [[raw/books/head-first-csharp-5e/original.pdf#page=287|PDF 287]]

The `Random` class is used throughout the book. You'll use it to generate random numbers for games, menus, and other apps. [[raw/books/head-first-csharp-5e/original.pdf#page=287|PDF 287]]

This concept overlaps with [[wiki/concepts/lists-and-indexing|Lists and indexing]], which already covers `Random.Shared.Next` with count. The new material here is `Next()` (no parameters), `Next(int, int)` (min and max), `NextDouble()`, and `Convert.ToBoolean`. [[raw/books/head-first-csharp-5e/original.pdf#page=287|PDF 287]]

## Original example
**Original C# code · not run.** Generate random numbers:

```csharp
int randomInt = Random.Shared.Next();
int zeroToNine = Random.Shared.Next(10);
int dieRoll = Random.Shared.Next(1, 7);
double randomDouble = Random.Shared.NextDouble();
Console.WriteLine(randomDouble * 100);
int zeroOrOne = Random.Shared.Next(2);
bool coinFlip = Convert.ToBoolean(zeroOrOne);
```

## Recall
How does `Random.Shared.Next` generate random numbers with and without parameters, and how does `NextDouble` work?

## Related concepts
- Compare with [[wiki/concepts/lists-and-indexing|Lists and indexing]], which uses `Random.Shared.Next` with list count.
- Use [[wiki/concepts/csharp-data-types|C# data types]] to understand the types returned by `Next` and `NextDouble`.
- Trace random number generation during [[wiki/concepts/build-errors-and-logic-bugs|debugging]].