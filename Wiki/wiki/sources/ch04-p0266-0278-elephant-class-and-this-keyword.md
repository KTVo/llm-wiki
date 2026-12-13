---
type: source
status: verified
book: head-first-csharp-5e
unit: ch04
pdf_start: 266
pdf_end: 278
printed_pages: "224-236"
---
# Chapter 4 · Managing your app's data: the Elephant class and the `this` keyword

## Main idea
The `Elephant` class has `SpeakTo` and `HearMessage` methods that use the `this` keyword. `public void SpeakTo(Elephant whoToTalkTo, string message) { whoToTalkTo.HearMessage(message, this); }` shows how `this` lets an object get a reference to itself. The `this` keyword is a reference that points to the object that calls it. Objects can call one another's methods using references. [[raw/books/head-first-csharp-5e/original.pdf#page=276|PDF 276]] [[raw/books/head-first-csharp-5e/original.pdf#page=278|PDF 278]]

## Book observation
The chapter explains the `this` keyword using the `Elephant` class. When an object uses `this`, it's referring to itself—it's a reference that points to the object that calls it. The `SpeakTo` method uses `this` to send a reference to itself to another object. The `HearMessage` method receives the message and the sender reference. The debugger investigation shows how `this` and `whoToTalkTo` work during execution. [[raw/books/head-first-csharp-5e/original.pdf#page=276|PDF 276]] [[raw/books/head-first-csharp-5e/original.pdf#page=277|PDF 277]]

## Recall
What does the `this` keyword do, and how does it let an object get a reference to itself?

## Limits
The `Elephant` class and the `this` keyword are described in text; screenshots were not verified. The actual code was not run. The debugger investigation is not verified against the PDF.