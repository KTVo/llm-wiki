---
type: source
status: verified
book: head-first-csharp-5e
unit: ch01
pdf_start: 48
pdf_end: 50
printed_pages: "6–8"
---
# Run a first console app in Visual Studio

## Main idea
After [[wiki/sources/ch01-p0046-0047-visual-studio-setup|setting up Visual Studio]], choose the C# Console App template and give the project its own name and location. In the example, Visual Studio creates `MyFirstConsoleApp` and opens `Program.cs`. The [[wiki/concepts/dotnet-project-templates|template]] supplies a runnable starting point. [[raw/books/head-first-csharp-5e/original.pdf#page=48|PDF 48]] [[raw/books/head-first-csharp-5e/original.pdf#page=49|PDF 49]]

## Book observation
The project wizard in the book shows .NET 8. The generated `Console.WriteLine` call produces a greeting. The Debug Console also reports a process path, exit code and instructions for closing the window. Those lines come from the surrounding tooling. [[raw/books/head-first-csharp-5e/original.pdf#page=49|PDF 49]] [[raw/books/head-first-csharp-5e/original.pdf#page=50|PDF 50]]

**Try it.** Run the starter twice. On the second run, look for a connection between the text inside the [[wiki/concepts/csharp-statements-and-methods|method call]] and the line printed above the exit information. [[raw/books/head-first-csharp-5e/original.pdf#page=50|PDF 50]] [[raw/books/head-first-csharp-5e/original.pdf#page=51|PDF 51]]

## Recall
If you changed just the greeting in `Program.cs`, which parts of the console window would you expect to change?

## Limits
The exact template and output window reflect the book's version of Visual Studio. Use [[wiki/sources/ch01-p0051-0053-exploring-the-ide|the IDE exercise]] to locate the source and explain it. The [[wiki/sources/ch01-p0056-0059-vscode-console-projects|VS Code route]] reaches the same application through different controls. [[raw/books/head-first-csharp-5e/original.pdf#page=49|PDF 49]] [[raw/books/head-first-csharp-5e/original.pdf#page=50|PDF 50]] [[raw/books/head-first-csharp-5e/original.pdf#page=58|PDF 58]]
