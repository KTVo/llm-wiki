---
type: source
status: verified
book: head-first-csharp-5e
unit: ch03
pdf_start: 173
pdf_end: 175
printed_pages: "131-133"
---
# Chapter 3 · Parameters, return values and arrays

## Main idea
Methods can do more than just do things—they can use parameters to get input, do something with that input, and then generate output with a return value that can be used by the statement that called the method. Parameters are values that the method uses as input, declared as variables included in the method declaration between the parentheses. The return value is a value that's calculated or generated inside the method, and sent back to the statement that called that method. The type of the return value (like string or int) is called the return type; if a method has a return type, then it must use a return statement. [[raw/books/head-first-csharp-5e/original.pdf#page=173|PDF 173]] [[raw/books/head-first-csharp-5e/original.pdf#page=172|PDF 172]]

## Book observation
The debugger helps you explore parameters and return values: when a method runs out of statements, it returns to the statement that called it and continues executing the next statement after that. A method can also include a return statement, which causes it to immediately exit without executing any of its other statements. Visual Studio's Quick Info window is a really useful part of the IntelliSense system—read it carefully and use it throughout the book as a learning tool (VS Code has a similar pop-up). The PickRandomCards console app lets you pick random playing cards, using a Main method instead of top-level statements, with a CardPicker class containing the code for picking random cards. You'll use an array to store the cards—arrays let you use a single variable to store multiple values, and you can use a collection expression to create an array of values by putting comma-separated values between two square brackets. After your array is generated, you can use a foreach loop to write each of the cards to the console. [[raw/books/head-first-csharp-5e/original.pdf#page=174|PDF 174]] [[raw/books/head-first-csharp-5e/original.pdf#page=175|PDF 175]]

## Recall
What is a parameter, a return value, and an array in C#?

## Limits
The parameters, return values and arrays are described in text; screenshots were not verified. The actual PickRandomCards app was not run.