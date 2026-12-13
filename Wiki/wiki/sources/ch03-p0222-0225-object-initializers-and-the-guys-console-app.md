---
type: source
status: verified
book: head-first-csharp-5e
unit: ch03
pdf_start: 222
pdf_end: 225
printed_pages: "180-183"
---
# Chapter 3 · Object initializers and the Guys console app

## Main idea
Almost every object that you create needs to be initialized in some way. The Guy object is no exception—it's useless until you set its `Name` and `Cash` fields. It's so common to have to initialize fields that C# gives you a shortcut for doing that—it's called an object initializer, and the IDE's IntelliSense will help you add one. [[:raw/books/head-first-csharp-5e/original.pdf#page=222|PDF 222]]

## Book observation
You could use one `new` statement and two more statements to set the fields: `joe = new Guy();` `joe.Name = "Joe";` `joe.Cash = 50;` Instead, type this: `Guy joe = new Guy() { Cash = 50, Name = "Joe" };`—a single statement that initializes your object. Object initializers save you time and make your code more compact and easier to read, and the IDE helps you write them. The `Guys` console app uses two instances of the `Guy` class—`joe` with 50 bucks and `bob` with 100 bucks. It uses an infinite loop (`while (true)`) to keep asking the user how much cash to move between the Guy objects. If the user enters a blank line for an amount, the method executes a `return` statement, which causes `Main` to exit and the program to end. The app calls each Guy object's `WriteMyInfo` method, reads an amount from the input, asks who to give the cash to, then calls one Guy object's `GiveCash` method and the other Guy object's `ReceiveCash` method. The betting game uses `Random.Shared` to pick a random double value between 0 and 1—if the random value is greater than the odds (.75), the player receives the pot; otherwise the player loses the amount they bet. The loop ends when the player runs out of money, then the app prints a message: "The house always wins." [[:raw/books/head-first-csharp-5e/original.pdf#page=223|PDF 223]] [[:raw/books/head-first-csharp-5e/original.pdf#page=224|PDF 224]] [[:raw/books/head-first-csharp-5e/original.pdf#page=225|PDF 225]]

## Recall
What is an object initializer, and how does the Guys console app work?

## Limits
The object initializers and Guys console app are described in text; screenshots were not verified. The actual code was not run.