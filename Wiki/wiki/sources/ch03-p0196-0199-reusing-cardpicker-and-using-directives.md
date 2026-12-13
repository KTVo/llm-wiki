---
type: source
status: verified
book: head-first-csharp-5e
unit: ch03
pdf_start: 196
pdf_end: 199
printed_pages: "154-157"
---
# Chapter 3 · Reusing the CardPicker class with a using directive

## Main idea
You took the time to put all of the random card picking code into a convenient class. Now it's time to reuse that class by copying the file with the C# code into your new MAUI project. Choose `Add Existing Item` in Visual Studio or manually copy the file in VSCode. This feature in the IDE will copy an existing file into your project. [[raw/books/head-first-csharp-5e/original.pdf#page=196|PDF 196]]

## Book observation
The reason your `MainPage` class can't access the methods in your `CardPicker` class is because they're in different namespaces. C# has an easy way to deal with this—you'll add a `using` directive in your code that calls the methods in `CardPicker`, a special line that you put at the top of a class file to tell it to use code in another namespace. Add `using PickRandomCards;` to the top of your `MainPage.xaml.cs` file. The `PickCardsButton_Clicked` event handler method calls `int.TryParse` to convert `NumberOfCards.Text` to a number, calls `CardPicker.PickSomeCards` if the number is valid, and sets `PickedCards.Text` to display the picked cards. Classes have methods that contain statements that perform actions; well-designed classes have sensible method names. Some methods have a return type—you set a method's return type in its declaration. When a method has a return type, it must have a `return` statement that returns a value that matches the return type. As soon as a `return` statement in a method executes, your program jumps back to the statement that called the method. Not all methods have a return type—a method with a declaration that starts with `public void` doesn't return anything at all, but you can still use a `return` statement to exit a void method. Developers often reuse the same code in multiple programs; classes can help you make your code more reusable. [[raw/books/head-first-csharp-5e/original.pdf#page=197|PDF 197]] [[raw/books/head-first-csharp-5e/original.pdf#page=198|PDF 198]]

## Recall
What is a `using` directive, and how does it help you reuse a class from another namespace?

## Limits
The CardPicker class reuse and `using` directive are described in text; screenshots were not verified. The actual MAUI app was not run.