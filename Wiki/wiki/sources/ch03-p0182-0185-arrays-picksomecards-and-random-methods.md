---
type: source
status: verified
book: head-first-csharp-5e
unit: ch03
pdf_start: 182
pdf_end: 185
printed_pages: "140-143"
---
# Chapter 3 · Arrays, PickSomeCards and the RandomSuit/RandomValue methods

## Main idea
Use the `new` keyword to create an array of strings. You can create your array of five strings like this: `string myStrings = new string[5];` You can also use a variable, field, or method parameter instead of a number. The PickSomeCards method will pick five random cards, and each of the cards will have a random value and a random suit, so the class will also have two more methods that generate the value and suit for each card. [[raw/books/head-first-csharp-5e/original.pdf#page=182|PDF 182]]

## Book observation
The PickSomeCards method has a parameter called numberOfCards—you'll use that parameter in your new statement: `new string[numberOfCards];` The method creates a new array of strings, stores it in a variable called pickedCards, and uses a foreach loop to set the value of each card in the array by calling two methods called RandomValue and RandomSuit. The RandomSuit method picks a suit at random (hearts, clubs, spades, or diamonds) and returns it, using `Random.Shared.Next(1, 5)` to return a random number from 1 to 4. The RandomValue method generates a random value (ace, 2 through 10, jack, queen, or king), using `Random.Shared.Next(1, 14)` and returning `value.ToString()` when the value isn't one of the special cards. A method can have more than one return statement, and when it executes one of those statements it immediately returns, and does not execute any more statements in the method. You can add `.ToString()` to any variable or value to convert it to a string. [[raw/books/head-first-csharp-5e/original.pdf#page=183|PDF 183]] [[raw/books/head-first-csharp-5e/original.pdf#page=184|PDF 184]]

## Recall
What is an array, and how do the RandomSuit and RandomValue methods generate random cards?

## Limits
The arrays, PickSomeCards method and RandomSuit/RandomValue methods are described in text; screenshots were not verified. The actual PickRandomCards app was not run.