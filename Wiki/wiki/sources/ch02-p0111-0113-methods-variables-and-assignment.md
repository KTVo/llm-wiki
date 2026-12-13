---
type: source
status: verified
book: head-first-csharp-5e
unit: ch02
pdf_start: 111
pdf_end: 113
printed_pages: "69-71"
---
# Methods, variable declarations and assignment

## Main idea
A method is a named unit of work made of statements. Calling it means writing the method's name followed by parentheses and a semicolon; information can be passed inside the parentheses. The program runs the first statement in the method, then the next, until the method runs out of statements or hits a `return`, after which execution resumes after the calling statement. [[raw/books/head-first-csharp-5e/original.pdf#page=111|PDF 111]]

## Book observation
Declaring a variable tells C# its type and name, so the compiler can stop the build when something does not make sense (like subtracting "Fido" from 48353). A variable's value varies over time; `int myHeight = 63;` then `myHeight = 12;` changes what C# substitutes for the name. Combining declaration and assignment in one statement avoids the "not assigned a value" build error. The three popular types are `int` for whole numbers, `string` for text and `bool` for true/false. [[raw/books/head-first-csharp-5e/original.pdf#page=112|PDF 112]] [[raw/books/head-first-csharp-5e/original.pdf#page=113|PDF 113]]

## Recall
Why does declaring `string z;` and then using it in `"The answer is " + z` stop the build, and what is the simplest fix?

## Limits
The page defers the full catalog of C# types to Chapter 4. The Brain Power questions on method organization and naming are prompts, not settled answers.