---
type: source
status: verified
book: head-first-csharp-5e
unit: ch03
pdf_start: 211
pdf_end: 213
printed_pages: "169-171"
---
# Chapter 3 · Heap memory, good names and readable code

## Main idea
Your code makes choices about how to structure your code—do you use one method to do something, do you split it into more than one, or do you even need a new method at all? The choices you make about methods can make your code much more intuitive—or if you're not careful, much more convoluted. [[:raw/books/head-first-csharp-5e/original.pdf#page=212|PDF 212]]

## Book observation
The statement `Clown oneClown = new Clown();` is actually two statements combined into one—a statement that declares a variable called `oneClown` of type `Clown`, and a statement that creates a new object and assigns it to the `oneClown` variable. When your program creates an object, it lives in a part of the computer's memory called the heap. After each group of statements is executed, the heap looks different—each instance has its own fields with their own values. Extremely compact code can be especially problematic—terrible variable names like `tb`, `ics`, `m` give no idea what they do, and methods like `chkTemp` and `clsTrpV` are difficult to understand. C# and .NET are everywhere—you can run C# code on Raspberry Pi computers thanks to Windows IoT (or Internet of Things), and Microsoft has a free Raspberry Pi simulator. Most code doesn't come with a manual—it's up to you to figure out the reason for the code. Adding comments can definitely help us understand what code is supposed to do, and adding extra line breaks to your code in some places can make it easier to read. [[:raw/books/head-first-csharp-5e/original.pdf#page=211|PDF 211]] [[:raw/books/head-first-csharp-5e/original.pdf#page=213|PDF 213]]

## Recall
What makes code readable, and why are good names important?

## Limits
The heap memory, good names and readable code are described in text; screenshots were not verified. The actual code was not run.