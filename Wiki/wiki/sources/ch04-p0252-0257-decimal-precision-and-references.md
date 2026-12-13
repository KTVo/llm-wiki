---
type: source
status: verified
book: head-first-csharp-5e
unit: ch04
pdf_start: 252
pdf_end: 257
printed_pages: "210-215"
---
# Chapter 4 · Managing your app's data: decimal precision and references

## Main idea
Decimal precision matters when doing floating-point arithmetic. `0.1D * 0.1D` produces `0.010000000000000002` (not exactly `0.01`), while `0.1M * 0.1M` produces exactly `0.01`. The compiler may warn about unreachable code. References and garbage collection are introduced: `Guy joe = new Guy() { Cash = 50, Name = "Joe" };` and `Guy bob = new Guy() { Cash = 100, Name = "Bob" };` show how to create object references. [[raw/books/head-first-csharp-5e/original.pdf#page=252|PDF 252]] [[raw/books/head-first-csharp-5e/original.pdf#page=254|PDF 254]]

## Book observation
The chapter explains decimal precision using the example `0.1D * 0.1D` = `0.010000000000000002` vs `0.1M * 0.1M` = `0.01`. The book shows how to use references to create objects (`Guy joe`, `Guy bob`), and how garbage collection works. The compiler may warn about unreachable code when a branch is never reached. [[raw/books/head-first-csharp-5e/original.pdf#page=252|PDF 252]] [[raw/books/head-first-csharp-5e/original.pdf#page=257|PDF 257]]

## Recall
Why does `0.1D * 0.1D` produce `0.010000000000000002` instead of exactly `0.01`, and how does `decimal` avoid this problem?

## Limits
The decimal precision examples and the references/garbage collection are described in text; screenshots were not verified. The actual code was not run. The unreachable-code warning is not verified against the PDF.