---
type: concept
status: verified
book: head-first-csharp-5e
aliases: ["Arithmetic operators","Comparison operators","Assignment"]
---
# Operators: arithmetic, comparison and logical

## Rule and evidence
Operators act on the data stored in variables. Arithmetic operators `+`, `-`, `*` and `/` add, subtract, multiply and divide; `++` increments a variable by one. With strings, `+` concatenates ("abc" + "def" becomes "abcdef"). A `bool` converts to a string as True or False. [[raw/books/head-first-csharp-5e/original.pdf#page=115|PDF 115]]

The central distinction is assignment versus comparison. One `=` sets a variable's value; two `==` compare two values. Confusing them causes many bugs, and the IDE may complain "cannot implicitly convert type 'int' to 'bool" when `=` was used instead of `==`. Equality operators `==` and `!=` test equality; relational operators `<`, `>`, `>=`, `<=` compare numbers; logical operators `&&` (and) and `||` (or) combine tests. [[raw/books/head-first-csharp-5e/original.pdf#page=119|PDF 119]]

This concept overlaps with [[wiki/concepts/boolean-conditions|Boolean conditions]], which already covers `==`, `!=`, `&&`, `||` and `!` from Chapter 1. The new material here is the arithmetic catalog and the `=` versus `==` warning. [[raw/books/head-first-csharp-5e/original.pdf#page=119|PDF 119]]

## Original example
**Original C# method · tested in memory on .NET 10.** Call `OperatorDemo(3)`.

```csharp
static string OperatorDemo(int n)
{
    n++;                        // ++ adds one to n (n becomes 4)
    int doubled = n * 2;        // * multiplies (doubled = 8)
    bool isSix = n == 6;        // == compares; = would assign
    return "doubled: " + doubled + " | isSix: " + isSix;
}
```

Tested output for `OperatorDemo(3)`: `doubled: 8 | isSix: False`.

## Recall
If you replace `n == 6` with `n = 6`, what happens to the method and why?

## Related concepts
- Read [[wiki/concepts/csharp-statements-and-methods|statements and methods]] to see where an operator call sits.
- Use [[wiki/concepts/boolean-conditions|Boolean conditions]] for the logical and equality side of operators.
- Compare `=` assignment with `==` comparison during [[wiki/concepts/build-errors-and-logic-bugs|debugging]].