---
type: source
status: verified
book: head-first-csharp-5e
unit: ch04
pdf_start: 279
pdf_end: 284
printed_pages: "237-242"
---
# Chapter 4 · Managing your app's data: arrays, Length and null

## Main idea
Arrays are a group of variables treated as one object. You declare an array with square brackets after the type (`bool[] myArray;`), create it with `new` (`myArray = new bool[15];`), and set elements using indexes (`myArray[4] = false;`). The `Length` property tells you how many elements are in an array (`prices.Length`). Arrays are zero-based—the first element has index 0. `null` means a reference points to nothing. `Console.ReadLine` can return null when there are no more lines. [[raw/books/head-first-csharp-5e/original.pdf#page=279|PDF 279]] [[raw/books/head-first-csharp-5e/original.pdf#page=283|PDF 283]]

## Book observation
The chapter explains arrays using the `prices` array example. You declare a `decimal[]` array, create it with `new decimal[7]`, and set elements using indexes. The `Length` property tells you the array size. The chapter also explains `null`—a reference set to `null` doesn't point to any object. `Console.ReadLine` returns null when there are no lines available. [[raw/books/head-first-csharp-5e/original.pdf#page=279|PDF 279]] [[raw/books/head-first-csharp-5e/original.pdf#page=284|PDF 284]]

## Recall
How do you declare, create, and set elements in an array, and what does the `Length` property tell you?

## Limits
The arrays, `Length` and `null` are described in text; screenshots were not verified. The actual code was not run. The `Console.ReadLine` null behavior is not verified against the PDF.