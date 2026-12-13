---
type: source
status: verified
book: head-first-csharp-5e
unit: ch03
pdf_start: 186
pdf_end: 189
printed_pages: "144-147"
---
# Chapter 3 · The Main method solution and game prototypes

## Main idea
The Main method for your console app prompts the user for the number of cards to pick, attempts to convert it to an int, and then uses the PickSomeCards method in the CardPicker class to pick that number of cards. PickSomeCards returns each of the picked cards in an array of strings, so it uses a foreach loop to write each of them to the console. A prototype is an early version of your game that you can play, test, learn from, and improve. [[raw/books/head-first-csharp-5e/original.pdf#page=186|PDF 186]]

## Book observation
The Main method uses `Console.Write` to ask the user for the number of cards to pick, `Console.ReadLine` to read a line of input into a string variable called line, and `int.TryParse` to try to convert it to an int variable called numberOfCards. If the user input could be converted to an int value, use your CardPicker class to pick the number of cards that the user specified: `CardPicker.PickSomeCards(numberOfCards)`, save the results in a string array, and use a foreach loop to call `Console.WriteLine` on each card. If the user input could not be converted, write a message indicating that the number was not valid. Ana's game is evolving—she's thinking about different prototypes (humans versus aliens, pirates, or zombie survival), and she wants them all to have the same code for the enemies, with the SearchForPlayer, StopSearching, SpottedPlayer, CommunicatePlayerLocation, and CapturePlayer methods. She puts all of the enemy behavior methods into a single Enemy class and reuses the class in each of her three different game prototypes. Prototypes are especially useful because they let you rapidly experiment with a lot of different ideas before you've made permanent decisions. Prototyping is a skill, and just like any other skill, you get better at it with practice. [[raw/books/head-first-csharp-5e/original.pdf#page=187|PDF 187]] [[raw/books/head-first-csharp-5e/original.pdf#page=188|PDF 188]] [[raw/books/head-first-csharp-5e/original.pdf#page=189|PDF 189]]

## Recall
What is a prototype, and how does Ana's Enemy class help her reuse code across game prototypes?

## Limits
The Main method solution and game prototypes are described in text; screenshots were not verified. The actual PickRandomCards app was not run.