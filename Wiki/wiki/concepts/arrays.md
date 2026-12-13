---
type: concept
status: verified
book: head-first-csharp-5e
aliases: ["arrays","array indexing","Length property","zero-based"]
---
# Arrays: declaring, creating, indexing and Length

## Rule and evidence
Arrays are a group of variables treated as one object. You declare an array with square brackets after the type (`bool[] myArray;`), create it with `new` (`myArray = new bool[15];`), and set elements using indexes (`myArray[4] = false;`). Arrays are zero-based—the first element has index 0. The `Length` property tells you how many elements are in an array (`prices.Length`). [[raw/books/head-first-csharp-5e/original.pdf#page=279|PDF 279]] [[raw/books/head-first-csharp-5e/original.pdf#page=282|PDF 282]]

Arrays can contain reference variables. You can create an array of `Dog` objects: `Dog[] dogs = new Dog[7];`. The array itself is an object, but its elements are references. [[raw/books/head-first-csharp-5e/original.pdf#page=279|PDF 279]]

This concept overlaps with [[wiki/concepts/lists-and-indexing|Lists and indexing]], which covers `List<string>` and collection expressions. Arrays are distinct from lists—they have a fixed size and a `Length` property. [[raw/books/head-first-csharp-5e/original.pdf#page=279|PDF 279]]

## Original example
**Original C# code · not run.** Declare and fill an array:

```csharp
decimal[] prices = new decimal[7];
prices[0] = 12.37M;
prices[1] = 6193.70M;
prices[3] = 1193.60M;
prices[4] = 58000000000M;
prices[5] = 72.19M;
prices[6] = 74.8M;
// prices[2] remains the default value of 0
```

## Recall
How do you declare, create, and set elements in an array, and what does the `Length` property tell you?

## Related concepts
- Compare with [[wiki/concepts/lists-and-indexing|Lists and indexing]], which uses `List<T>` instead of fixed-size arrays.
- Use [[wiki/concepts/csharp-data-types|C# data types]] to choose the right type for array elements.
- Trace array indexing during [[wiki/concepts/build-errors-and-logic-bugs|debugging]].