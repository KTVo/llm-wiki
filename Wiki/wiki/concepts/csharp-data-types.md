---
type: concept
status: verified
book: head-first-csharp-5e
aliases: ["integer types","floating-point types","decimal","bool","char","string","literal suffixes","casting"]
---
# C# data types: integers, floating-point, decimal, bool, char and string

## Rule and evidence
C# offers several integer types: `byte` (0–255), `sbyte` (-128–127), `short`, `ushort`, `int`, `uint`, `long`, and `ulong`. Each has a different size and range. Floating-point types include `float` (32 bits), `double` (64 bits), and `decimal` (128 bits). The `bool` type holds `true` or `false`, the `char` type holds a single character, and the `string` type holds a sequence of characters with a maximum length of 2,147,483,647. Literal suffixes (`10D`, `14.7F`, `14.7M`) specify the type of a numeric constant. [[raw/books/head-first-csharp-5e/original.pdf#page=231|PDF 231]] [[raw/books/head-first-csharp-5e/original.pdf#page=238|PDF 238]]

Casting converts a value from one type to another. `(int) myFloatValue` casts a `float` to an `int`. The compiler warns "are you missing a cast?" (CS0266) when a method parameter doesn't match the argument type. [[raw/books/head-first-csharp-5e/original.pdf#page=242|PDF 242]]

This concept overlaps with [[wiki/concepts/operators|Operators]], which already covers arithmetic and comparison operators. The new material here is the specific data types, literal suffixes, and casting. [[raw/books/head-first-csharp-5e/original.pdf#page=242|PDF 242]]

## Original example
**Original C# code · not run.** Declare variables with different types:

```csharp
byte smallNumber = 255;
sbyte signedNumber = -128;
int bigNumber = 1000000;
long veryBigNumber = 1000000000L;
float approximate = 14.7F;
double precise = 14.7D;
decimal exact = 14.7M;
bool flag = true;
char letter = 'A';
string text = "Hello";
```

## Recall
What are the eight integer types in C#, and what is the difference between `byte` and `sbyte`?

## Related concepts
- Compare with [[wiki/concepts/operators|Operators]], which covers arithmetic and comparison operators acting on these types.
- Use [[wiki/concepts/lists-and-indexing|Lists and indexing]] to store collections of these types.
- Trace casting and type conversions during [[wiki/concepts/build-errors-and-logic-bugs|debugging]].