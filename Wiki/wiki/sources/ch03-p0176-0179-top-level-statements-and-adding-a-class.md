---
type: source
status: verified
book: head-first-csharp-5e
unit: ch03
pdf_start: 176
pdf_end: 179
printed_pages: "134-137"
---
# Chapter 3 · Top-level statements and adding a class

## Main idea
Top-level statements are a very useful feature of C# that lets you start creating a console app with a simple file that contains a set of statements that get executed in order. A good way to understand what they do for you and how they work is to create a C# app that doesn't use top-level statements. The PickRandomCards app uses a Main method instead of top-level statements, with a Program class containing the Main method. [[raw/books/head-first-csharp-5e/original.pdf#page=176|PDF 176]]

## Book observation
The entry point in an app with top-level statements is the first statement in Program.cs; in an app without top-level statements, the entry point is the Main method. When you create your app, Visual Studio generates a Program.cs file with a class called Program and one method called Main. Your app can only have one entry point—if you add another class with a Main method, your code won't build. Visual Studio remembers your checkbox choices; make sure the "Do not use top-level statements" box is unchecked when you create a console app. The compiler reads all of the lines in the top-level statement and adds them to a class, creating a Program class with a Main method. In an app with top-level statements, the code in your Program.cs file is not in a namespace. Every method in a C# program must be inside a class, but it's OK for classes to be outside of namespaces. VSCode does not have the option to create a console app that does not use top-level statements—replace the contents of Program.cs with the code shown. The top-level statements in this app are in the global namespace, a default namespace that contains any classes that aren't explicitly put into a namespace. [[raw/books/head-first-csharp-5e/original.pdf#page=177|PDF 177]]

## Recall
What is a top-level statement, and how does the entry point differ between apps with and without top-level statements?

## Limits
The top-level statements and class addition are described in text; screenshots were not verified. The actual PickRandomCards app was not run.