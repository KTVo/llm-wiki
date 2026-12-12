---
type: source
status: verified
book: head-first-csharp-5e
unit: ch01
pdf_start: 72
pdf_end: 75
printed_pages: "30–33"
---
# Name controls and connect the replay button

## Main idea
In the [[wiki/sources/ch01-p0068-0071-xaml-and-code-behind|cleared page]], distinguish three jobs on a button. `Text` gives the player a caption, `x:Name` gives C# a way to refer to the control, and `Clicked` connects an action to an [[wiki/concepts/event-handlers|event handler]]. [[raw/books/head-first-csharp-5e/original.pdf#page=72|PDF 72]] [[raw/books/head-first-csharp-5e/original.pdf#page=73|PDF 73]]

## Book observation
The replay button has a large caption. Its name, `PlayAgainButton`, differs from the method name, `PlayAgainButton_Clicked`. The generated method initially has an empty body. A button can be visible and wired up before it does anything useful. [[raw/books/head-first-csharp-5e/original.pdf#page=72|PDF 72]] [[raw/books/head-first-csharp-5e/original.pdf#page=73|PDF 73]]

**Exercise.** Add a `Label` named `TimeElapsed` for the initial elapsed time. Predict its position in the [[wiki/concepts/xaml-control-trees|vertical stack]]. Then sketch where a group of sixteen animal buttons could fit. [[raw/books/head-first-csharp-5e/original.pdf#page=73|PDF 73]] [[raw/books/head-first-csharp-5e/original.pdf#page=75|PDF 75]]

**Check afterward.** Compare the result with the markup and running page on [[raw/books/head-first-csharp-5e/original.pdf#page=74|PDF 74]]. Check the ending `/>` visually when reading a self-closing tag. [[raw/books/head-first-csharp-5e/original.pdf#page=72|PDF 72]] [[raw/books/head-first-csharp-5e/original.pdf#page=73|PDF 73]] [[raw/books/head-first-csharp-5e/original.pdf#page=75|PDF 75]]

## Recall
Which attribute would you change to reword a button without changing how C# finds it? Which one would you inspect if a click did nothing?

## Limits
The exercise introduction describes the label as above the button. Its placement instructions and the finished page show it below. Use the ordered markup to resolve that discrepancy. The [[wiki/sources/ch01-p0076-0079-flexlayout-button-grid|board exercise]] continues underneath the label. [[raw/books/head-first-csharp-5e/original.pdf#page=73|PDF 73]] [[raw/books/head-first-csharp-5e/original.pdf#page=74|PDF 74]] [[raw/books/head-first-csharp-5e/original.pdf#page=76|PDF 76]]
