---
type: source
status: verified
book: head-first-csharp-5e
unit: ch03
pdf_start: 218
pdf_end: 221
printed_pages: "176-179"
---
# Chapter 3 · Class design tips and the Guy class

## Main idea
You're building your program to solve a problem—spend some time thinking about that problem. Does it break down into pieces easily? How would you explain that problem to someone else? These are good things to think about when designing your classes. Use descriptive names for classes and methods—someone should be able to figure out what your classes and methods do just by looking at their names. [[:raw/books/head-first-csharp-5e/original.pdf#page=219|PDF 219]]

## Book observation
The `Class23` class is part of the candy manufacturing system—the class name doesn't describe what the class does, and a programmer who sees a line of code that calls `Class23.Go` will have no idea what that line does. The `DeliveryGuy` and `DeliveryGirl` classes both do the same thing—they represent a delivery person who's out delivering pizzas to customers; a better design would replace them with a single class that adds a field for gender (though the book decided NOT to add a Gender field because there's actually no reason for this pizza delivery class to keep track of the gender of the people delivering pizza—always look out for ways that bias can sneak into your code). The `CashRegister` class has a method `PumpGas` that doesn't belong—pull that method out and stick it in another class. It's easy to get caught up in syntax problems, like missing parentheses or quotes—one missing bracket can cause many build errors. It's much better to look at the solution than to get frustrated with a problem—when you're frustrated, your brain doesn't like to learn. If your solution just won't build, try downloading it from the GitHub repository for the book: https://github.com/head-first-csharp/fifth-edition. The `Guy` class has `Name` and `Cash` fields, and methods `WriteMyInfo`, `GiveCash` and `ReceiveCash`. The `GiveCash` method verifies that the amount is valid—it won't give more cash than the guy has. The `ReceiveCash` method adds the cash to the guy's pocket. [[:raw/books/head-first-csharp-5e/original.pdf#page=218|PDF 218]] [[:raw/books/head-first-csharp-5e/original.pdf#page=220|PDF 220]] [[:raw/books/head-first-csharp-5e/original.pdf#page=221|PDF 221]]

## Recall
What are the class design tips, and how does the Guy class work?

## Limits
The class design tips and Guy class are described in text; screenshots were not verified. The actual code was not run.