---
type: concept
status: verified
book: head-first-csharp-5e
aliases: ["Project templates",".NET project","Console App"]
---
# .NET projects and templates

## Rule and evidence
A project organizes the files and settings for an application. A template chooses the initial set of files. In the book's [[wiki/sources/ch01-p0048-0050-first-console-app|Visual Studio console project]], the language and application type determine what the IDE generates. The project name also appears in paths and generated code. [[raw/books/head-first-csharp-5e/original.pdf#page=48|PDF 48]] [[raw/books/head-first-csharp-5e/original.pdf#page=49|PDF 49]] [[raw/books/head-first-csharp-5e/original.pdf#page=50|PDF 50]]

The [[wiki/sources/ch01-p0056-0059-vscode-console-projects|VS Code walkthrough]] starts from a folder. Solution Explorer shows the projects and their files, while the .NET SDK supplies tools needed to create and run them. Leaving a previous folder open can put the next project in the same solution. [[raw/books/head-first-csharp-5e/original.pdf#page=56|PDF 56]] [[raw/books/head-first-csharp-5e/original.pdf#page=57|PDF 57]] [[raw/books/head-first-csharp-5e/original.pdf#page=58|PDF 58]] [[raw/books/head-first-csharp-5e/original.pdf#page=65|PDF 65]]

Compare a console project's `Program.cs` with the [[wiki/sources/ch01-p0064-0067-creating-a-maui-project|MAUI starter project's]] page and companion C# file. Run the untouched template once to establish what the tools already provide. [[raw/books/head-first-csharp-5e/original.pdf#page=64|PDF 64]] [[raw/books/head-first-csharp-5e/original.pdf#page=65|PDF 65]] [[raw/books/head-first-csharp-5e/original.pdf#page=66|PDF 66]]

## Original example
**Original comparison exercise · not run.** Imagine two projects named `TripLog` and `TripDashboard`. The first prints a distance to the terminal. The second shows a page with a button that changes a distance label. Sketch the starting files you would look for in each.

## Recall
Which decisions belong to the template, which belong to the SDK setup, and which behavior must you supply yourself?

## Related concepts
- Start with [[wiki/sources/ch01-p0043-0045-learning-by-building|the IDE's role]] to distinguish editing code from creating a project.
- Use [[wiki/concepts/incremental-development|incremental development]] to test the generated starting point before making changes.
- Read [[wiki/concepts/xaml-control-trees|XAML control trees]] to see what the MAUI page describes.
- Consult [[wiki/concepts/build-errors-and-logic-bugs|build errors and logic bugs]] if the starter fails before you edit it.
