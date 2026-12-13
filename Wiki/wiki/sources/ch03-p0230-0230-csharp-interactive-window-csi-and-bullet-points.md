---
type: source
status: verified
book: head-first-csharp-5e
unit: ch03
pdf_start: 230
pdf_end: 230
printed_pages: "188"
---
# Chapter 3 · C# Interactive window, csi and chapter bullet points

## Main idea
If you just want to run some C# code, you don't always need to create a new project in Visual Studio. Any C# code entered into the C# Interactive window is run immediately. You can open it by choosing View >> Other Windows >> C# Interactive. [[:raw/books/head-first-csharp-5e/original.pdf#page=230|PDF 230]]

## Book observation
VSCode doesn't have a C# Interactive window, but you can run `csi` from Terminal to use the dotnet C# interactive compiler. You can also run an interactive C# session from the command line—on Windows, search the Start menu for Developer Command Prompt, start it, and then type `csi`; on macOS or Linux, run `csi` from the Terminal. Paste in each class and you'll see periods for each pasted line—only the first pasted line is printed, so paste each `Console.WriteLine` statement separately to see the output. Bullet points: use the `new` keyword to create instances of a class (a program can have many instances of the same class); each instance has all of the methods from the class and gets its own copies of each of the fields; `new Random()` creates an instance of the `Random` class; use the `static` keyword to declare a field or method as static (you don't need an instance to access static methods or fields); when a field is static, there's only one copy of it shared by all instances; fields and methods of a class are called its members; if you remove the `static` keyword from a static field, it becomes an instance field; when your program creates an object, it lives in a part of the computer's memory called the heap; Visual Studio helps you add XML documentation (or XMLDoc) to your fields and methods, and displays it in its IntelliSense window; class diagrams help you plan out your classes and make them easier to work with; when you change the structure of your code without altering its behavior, it's called refactoring—advanced developers constantly refactor their code; object initializers save you time and make your code more compact and easier to read. [[:raw/books/head-first-csharp-5e/original.pdf#page=230|PDF 230]]

## Recall
What is the C# Interactive window, and what are the chapter bullet points?

## Limits
The C# Interactive window, csi and bullet points are described in text; screenshots were not verified. The actual code was not run.