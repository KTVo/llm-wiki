---
type: source
status: verified
book: head-first-csharp-5e
unit: ch04
pdf_start: 292
pdf_end: 298
printed_pages: "250-256"
---
# Chapter 4 · Managing your app's data: the Sloppy Joe's menu app and semantic properties

## Main idea
The `Sloppy Joe` menu app uses a `Grid` layout with seven rows and two columns. The `MenuItem` class has three array fields (Proteins, Condiments, Breads) using collection expressions (`[ "Roast beef", "Salami", "Turkey", "Ham", "Pastrami", "Tofu" ]`). The `Generate` method picks random items and sets the price. Semantic properties (`SetValue(SemanticProperties.DescriptionProperty, ...)`) let the screen reader narrate the menu. Accessibility features include screen readers (Windows Narrator, macOS VoiceOver). [[raw/books/head-first-csharp-5e/original.pdf#page=292|PDF 292]] [[raw/books/head-first-csharp-5e/original.pdf#page=298|PDF 298]]

## Book observation
The chapter explains the `Sloppy Joe` menu app step by step. The `Grid` layout has seven equal-sized rows and two columns (the first column is 5 times wider than the second). The `MenuItem` class uses collection expressions to initialize array fields. The `Generate` method uses `Random.Shared` to choose random items and prices. The chapter explains semantic properties and accessibility—how to make the app accessible to screen reader users. [[raw/books/head-first-csharp-5e/original.pdf#page=292|PDF 292]] [[raw/books/head-first-csharp-5e/original.pdf#page=297|PDF 297]]

## Recall
How does the `MenuItem` class generate random sandwiches, and how do semantic properties make the app accessible?

## Limits
The `Sloppy Joe` menu app, `MenuItem` class and semantic properties are described in text; screenshots were not verified. The actual code was not run. The screen reader behavior (Narrator, VoiceOver) is not verified against the PDF.