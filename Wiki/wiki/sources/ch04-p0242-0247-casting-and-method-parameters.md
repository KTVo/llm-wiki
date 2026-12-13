---
type: source
status: verified
book: head-first-csharp-5e
unit: ch04
pdf_start: 242
pdf_end: 247
printed_pages: "200-205"
---
# Chapter 4 · Managing your app's data: casting and method parameters

## Main idea
Casting converts a value from one type to another. The book shows `(int) myFloatValue` as an example of casting a `float` to an `int`. The compiler may warn "are you missing a cast?" (CS0266) when a method parameter doesn't match the argument type. The `AbilityScoreCalculator` project uses four inputs: a 4d6 roll, a divide-by value, an add-amount, and a minimum. The defaults are `[14]` and `[1.75]`. [[raw/books/head-first-csharp-5e/original.pdf#page=242|PDF 242]] [[raw/books/head-first-csharp-5e/original.pdf#page=244|PDF 244]]

## Book observation
The chapter explains casting and method parameter compatibility. `Random.Shared.Next(1, 5)` takes `int` parameters, but `1.0` is a `double`, so the compiler warns. `int MyMethod(bool add3)` takes a `bool` parameter, but `3` is an `int`, so the compiler warns. The `AbilityScoreCalculator` project shows how to use casting to fix these issues. [[raw/books/head-first-csharp-5e/original.pdf#page=242|PDF 242]] [[raw/books/head-first-csharp-5e/original.pdf#page=247|PDF 247]]

## Recall
What does casting do, and when does the compiler warn "are you missing a cast?" (CS0266)?

## Limits
The casting examples and the `AbilityScoreCalculator` project are described in text; screenshots were not verified. The actual code was not run. The CS0266 warning is not verified against the PDF.