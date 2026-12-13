---
type: source
status: verified
book: head-first-csharp-5e
unit: ch04
pdf_start: 285
pdf_end: 291
printed_pages: "243-249"
---
# Chapter 4 · Managing your app's data: string? type, the Random class and the Grid control

## Main idea
The `string?` type holds a string that's allowed to be null. `public string? Name;` is a nullable string. `int.TryParse` takes a `string?` parameter, so if `Console.ReadLine` returns null, `int.TryParse` just returns false. The `Random` class generates random numbers: `Random.Shared.Next()` returns a random int, `Random.Shared.Next(10)` returns 0–9, `Random.Shared.Next(1, 7)` returns 1–6, and `Random.Shared.NextDouble()` returns 0.0–1.0. The `Grid` control lays out content with rows and columns using `Grid.Row`, `Grid.Column`, `Grid.RowSpan`, and `Grid.ColumnSpan`. [[raw/books/head-first-csharp-5e/original.pdf#page=285|PDF 285]] [[raw/books/head-first-csharp-5e/original.pdf#page=289|PDF 289]]

## Book observation
The chapter explains the `string?` type using the `Name` field in the `Elephant` class. The `Random` class test drive shows how to generate random ints, doubles, and coin tosses. The `Grid` control example shows how to define rows and columns with proportional sizes (`2*`, `1.5*`) and absolute sizes (device-independent pixels). The `GridExample` app demonstrates the `Grid` layout. [[raw/books/head-first-csharp-5e/original.pdf#page=285|PDF 285]] [[raw/books/head-first-csharp-5e/original.pdf#page=291|PDF 291]]

## Recall
What is the `string?` type, how does the `Random` class generate random numbers, and how does the `Grid` control lay out content?

## Limits
The `string?` type, `Random` class and `Grid` control are described in text; screenshots were not verified. The actual code was not run. The `GridExample` app is not verified against the PDF.