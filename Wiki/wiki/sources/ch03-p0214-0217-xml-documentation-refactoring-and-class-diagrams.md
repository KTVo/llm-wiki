---
type: source
status: verified
book: head-first-csharp-5e
unit: ch03
pdf_start: 214
pdf_end: 217
printed_pages: "172-175"
---
# Chapter 3 · XML documentation, refactoring and class diagrams

## Main idea
Great developers write code that's as easy as possible to understand, even after they haven't looked at it for a long time. Comments can help, but nothing beats choosing intuitive names for your methods, classes, variables, and fields. When you change the structure of your code without altering its behavior, it's called refactoring. [[:raw/books/head-first-csharp-5e/original.pdf#page=216|PDF 216]]

## Book observation
The `///` comments above a method are called XML Documentation Comments (or XMLDoc)—the IDE uses those comments to show you documentation for methods, like the documentation you saw when you used the IntelliSense window to figure out which method from the `Random` class to use. Visual Studio helps you add XML documentation—put your cursor in the line above any method and type three slashes, and it will add an empty template for your documentation. If your method has parameters and a return type, it will add `<param>` and `<returns>` tags for them as well. You can create XML documentation for your fields too—go to the line just above any field and type three slashes in the IDE; anything you put after `<summary>` will show up in the IntelliSense window for the field. Rename the class "CandyBarMaker" and the method "CheckNougatTemperature" to make the code easier to understand—notice how the `C` in `CandyBarMaker` is uppercase; if you always start class names with an uppercase letter and variables with lowercase ones, it's easier to tell when you're calling a static method vs. using an instance. The `IsNougatTooHot` method returns a Boolean value, `true` if the nougat is too hot or `false` if it's OK. The `DoCICSVentProcedure` method performs the candy isolation cooling system vent procedure. A class diagram is a valuable tool for designing your code BEFORE you start writing it—write the name of the class at the top of the diagram, then write each method in the box at the bottom. You can see all of the parts of the class at a glance, and that's your first chance to spot problems that might make your code difficult to use or understand later. [[:raw/books/head-first-csharp-5e/original.pdf#page=215|PDF 215]] [[:raw/books/head-first-csharp-5e/original.pdf#page=217|PDF 217]]

## Recall
What is refactoring, and what are XML documentation comments?

## Limits
The XML documentation, refactoring and class diagrams are described in text; screenshots were not verified. The actual code was not run.