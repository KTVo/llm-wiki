---
type: source
status: verified
book: head-first-csharp-5e
unit: ch01
pdf_start: 68
pdf_end: 71
printed_pages: "26–29"
---
# Connect the XAML page to its C# code-behind

## Main idea
From [[wiki/sources/ch01-p0064-0067-creating-a-maui-project|the running MAUI starter]], identify which file describes the screen and which file responds to it. `MainPage.xaml` contains the [[wiki/concepts/xaml-control-trees|control tree]]. Expand it in Solution Explorer to find `MainPage.xaml.cs`, the companion C# file. [[raw/books/head-first-csharp-5e/original.pdf#page=68|PDF 68]] [[raw/books/head-first-csharp-5e/original.pdf#page=69|PDF 69]]

## Book observation
The target screen has a replay control, a time display and a board. To reuse the page shell, the book clears the children inside `VerticalStackLayout` while preserving its opening and closing tags and the surrounding `ScrollView`. [[raw/books/head-first-csharp-5e/original.pdf#page=68|PDF 68]] [[raw/books/head-first-csharp-5e/original.pdf#page=70|PDF 70]]

The starter's counter [[wiki/concepts/event-handlers|handler]] depends on a control that has just been removed. Remove the obsolete counter method and field together, keeping the `MainPage` constructor, its `InitializeComponent()` call and the class's final brace. Then add the first button inside the stack. [[raw/books/head-first-csharp-5e/original.pdf#page=71|PDF 71]]

## Recall
If deleting a visible control leads to an error in a C# file, what connection between the two files would you inspect?

## Limits
The book's editors differ in how much markup and handler code they generate. Use the structure of the remaining [[wiki/concepts/csharp-statements-and-methods|methods]] to guide the edit if line counts differ. Classes and namespaces are introduced more fully in Chapter 3. Continue with [[wiki/sources/ch01-p0072-0075-buttons-labels-and-events|naming the new controls]]. [[raw/books/head-first-csharp-5e/original.pdf#page=69|PDF 69]] [[raw/books/head-first-csharp-5e/original.pdf#page=70|PDF 70]] [[raw/books/head-first-csharp-5e/original.pdf#page=71|PDF 71]]
