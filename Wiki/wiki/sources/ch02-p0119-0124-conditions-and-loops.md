---
type: source
status: verified
book: head-first-csharp-5e
unit: ch02
pdf_start: 119
pdf_end: 124
printed_pages: "77-82"
---
# Comparison operators, conditions and loops

## Main idea
Operators let code act on variable values. Equality operators `==` and `!=` compare two things; relational operators `<`, `>`, `>=`, `<=` compare numbers; logical operators `&&` (and) and `||` (or) combine tests. The key warning: one `=` sets a variable's value, two `==` compare values, and confusing them causes many bugs (the IDE may complain "cannot implicitly convert type 'int' to 'bool"). [[raw/books/head-first-csharp-5e/original.pdf#page=119|PDF 119]]

## Book observation
An `if` statement tests a condition in parentheses and runs statements in braces only if the test passes; an `if/else` adds a second block for when the test fails. `while (x > 5)` loops while the condition is true; `do { } while (x > 5);` runs once then checks; `for (int i = 0; i < 8; i = i + 2)` has an initializer, a conditional test and an iterator, and its body runs four times. A loop whose test never becomes false runs forever (an infinite loop). [[raw/books/head-first-csharp-5e/original.pdf#page=120|PDF 120]] [[raw/books/head-first-csharp-5e/original.pdf#page=121|PDF 121]] [[raw/books/head-first-csharp-5e/original.pdf#page=123|PDF 123]] The Sharpen solutions: Loop #1 runs once, Loop #4 and #5 run forever, Loop #2 runs seven times (inner statement six times), Loop #3 runs eight times (inner statement three times). [[raw/books/head-first-csharp-5e/original.pdf#page=124|PDF 124]]

## Recall
Why is `==` different from `=`, and which of the three loop forms guarantees at least one execution?

## Limits
The loop practice solutions are given on the next page after the exercise. The "cannot implicitly convert" error is a likely symptom of `=` used instead of `==`, not a guaranteed diagnosis.