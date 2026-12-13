---
type: source
status: verified
book: head-first-csharp-5e
unit: ch03
pdf_start: 203
pdf_end: 206
printed_pages: "161-164"
---
# Chapter 3 · Instantiating classes, arrays of objects and the Random class

## Main idea
When you create a new instance of a class, it's called instantiating that class. Ana used objects to reuse the code in the Enemy class without all that messy copying that would've left duplicate code all over her project. She used a loop that called `new` statements to create new instances of the Enemy class for the level and add them to an array of enemies. [[raw/books/head-first-csharp-5e/original.pdf#page=203|PDF 203]]

## Book observation
Ana created a Level class that stored the enemies in an Enemy array called `enemyArray`, just like you used string arrays to store cards and animal emoji. She called methods of each Enemy instance during every frame update to implement the enemy behavior. The `foreach` loop iterates through the array of Enemy objects. You're using the `new` keyword to create an array of Enemy objects, just like you did earlier with strings—use the name of a class to declare an array of instances of that class. Some game prototypes are really simple, while others are much more complicated—but complicated programs follow the same patterns as simple ones. Ana's game program is an example of how someone would use objects in real life, and this doesn't just apply to game development—no matter what kind of program you're building, you'll use objects in exactly the same way that Ana did. The book introduces a concept or idea over the course of a few pages, using pictures and short code excerpts to demonstrate the idea. The `Random` class has methods `Next`, `NextBytes`, `NextDouble`, `NextInt64`, `NextSingle`. A `double` is another type that's used for numbers with decimal places—the computer science term for a number with decimal places is a floating-point number. `Random.Shared.NextDouble()` returns a random floating-point number that is greater than or equal to 0.0, and less than 1.0. [[raw/books/head-first-csharp-5e/original.pdf#page=204|PDF 204]] [[raw/books/head-first-csharp-5e/original.pdf#page=205|PDF 205]] [[raw/books/head-first-csharp-5e/original.pdf#page=206|PDF 206]]

## Recall
What is instantiating a class, and how do you create an array of class instances?

## Limits
The instantiating classes, Enemy arrays and Random class are described in text; screenshots were not verified. The actual code was not run.