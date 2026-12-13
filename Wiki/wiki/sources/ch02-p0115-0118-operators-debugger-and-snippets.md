---
type: source
status: verified
book: head-first-csharp-5e
unit: ch02
pdf_start: 115
pdf_end: 118
printed_pages: "73-76"
---
# Operators, the debugger and loop snippets

## Main idea
The `OperatorExamples` method body shows operators in action: `width++` increments, `int height = 2 + 4` and `int area = width * height` use `+` and `*`, string variables concatenate with `+` ("The area" + " is " + area), and a `bool truthValue` prints as True or False when converted to a string. Delete the `throw new NotImplementedException()` placeholder and replace it with the book's code. [[raw/books/head-first-csharp-5e/original.pdf#page=115|PDF 115]]

## Book observation
The debugger pauses the program at breakpoints and lets you examine variable values. Step Into (F11) jumps into a method; Step Over (F10) executes the current statement and breaks on the next. The Locals window (Visual Studio) shows declared variables' values, and the Watch window tracks a chosen variable. `width` starts at 0 before the first statement and becomes 3 after `width++`. [[raw/books/head-first-csharp-5e/original.pdf#page=116|PDF 116]] [[raw/books/head-first-csharp-5e/original.pdf#page=117|PDF 117]] Loop snippets (Ctrl+K, Ctrl+X) add `while` and `do` templates; the `while` checks the condition first and can skip the loop, while `do/while` runs once then checks. VS Code may not support C# snippets. [[raw/books/head-first-csharp-5e/original.pdf#page=118|PDF 118]]

## Recall
What value does `width` hold after `width++`, and which loop runs its body at least once even when its condition is false?

## Limits
The Sharpen exercise asks for three console output lines but the book gives no solution. VS Code lacks a Locals window and may not support snippets; the debugger behaves the same with the same shortcut keys.