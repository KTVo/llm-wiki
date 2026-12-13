---
type: source
status: verified
book: head-first-csharp-5e
unit: ch04
pdf_start: 258
pdf_end: 265
printed_pages: "216-223"
---
# Chapter 4 · Managing your app's data: the Dog class and reference reassignment

## Main idea
The `Dog` class example shows reference reassignment: `Dog rover`, `Dog fido`, `Dog spot`, and `Dog lucky` are all references to the same or different objects. The class has a `GetPet` method: `public partial class Dog { public void GetPet() { Console.WriteLine("Woof!"); } }`. The `Elephant` swap exercise uses `Name = ""`, `EarSize`, and `WhoAmI`. Lloyd has 40 in. ears, Lucinda has 33 in. ears. A third reference hints at "coffee/tea". [[raw/books/head-first-csharp-5e/original.pdf#page=258|PDF 258]] [[raw/books/head-first-csharp-5e/original.pdf#page=262|PDF 262]]

## Book observation
The chapter explains reference reassignment using the `Dog` class. You can reassign a reference to point to a different object. The `Elephant` swap exercise shows how to swap references between two objects. The third reference hint ("coffee/tea") suggests using a temporary variable to hold one value during the swap. [[raw/books/head-first-csharp-5e/original.pdf#page=258|PDF 258]] [[raw/books/head-first-csharp-5e/original.pdf#page=265|PDF 265]]

## Recall
How does reference reassignment work, and what is the "coffee/tea" hint for swapping references?

## Limits
The `Dog` class example and the `Elephant` swap exercise are described in text; screenshots were not verified. The actual code was not run. The third-reference hint is not verified against the PDF.