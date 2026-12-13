---
type: source
status: verified
book: head-first-csharp-5e
unit: ch03
pdf_start: 169
pdf_end: 172
printed_pages: "127-130"
---
# Chapter 3 · Organizing your code: namespaces, classes and methods

## Main idea
Great developers keep their code and data organized. Classes let you organize your code around the features you're creating and the problems the app needs to solve. Classes can help you organize your data too, by using them to create objects that represent any "thing" your app needs to know about—and the classes that you design serve as "blueprints" for the objects used in your app. Every C# program's code is structured in exactly the same way: all programs use namespaces, classes, and methods to make your code easier to manage. [[raw/books/head-first-csharp-5e/original.pdf#page=169|PDF 169]]

## Book observation
When you create your app, all of the code is inside a namespace, which helps keep your classes separate from the ones that come with .NET. A class has one or more methods; your methods must live inside a class, and the order of the methods in the class file doesn't matter. Methods are made up of statements—like the ones you used in your apps in the last two chapters. A class contains a piece of your program; some very small programs can have just one class, but most have more. Classes help you organize your code, especially when you have a lot of code—when your classes are organized in a way that's intuitive, it helps you figure out where to add new methods and makes sleuthing out bugs a lot easier. A class can have fields; a field is a variable, except that it's declared outside of the methods so all of the methods in the class can use it. If code is useful, classes can help you reuse it—developers have been reusing code since the earliest days of programming. [[raw/books/head-first-csharp-5e/original.pdf#page=170|PDF 170]] [[raw/books/head-first-csharp-5e/original.pdf#page=171|PDF 171]]

## Recall
What is a namespace, a class, a method, and a field in C#?

## Limits
The class and namespace organization is described in text; screenshots were not verified. The actual code organization was not run.