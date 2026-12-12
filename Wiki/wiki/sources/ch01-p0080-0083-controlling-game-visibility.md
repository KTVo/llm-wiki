---
type: source
status: verified
book: head-first-csharp-5e
unit: ch01
pdf_start: 80
pdf_end: 83
printed_pages: "38–41"
---
# Switch from the start screen to the board

## Main idea
With the [[wiki/sources/ch01-p0076-0079-flexlayout-button-grid|board]] in place, give the [[wiki/concepts/event-handlers|replay handler]] one job you can check immediately. Show the board and hide the replay button. The flowchart puts this transition before any animals are dealt. [[raw/books/head-first-csharp-5e/original.pdf#page=80|PDF 80]] [[raw/books/head-first-csharp-5e/original.pdf#page=81|PDF 81]] [[raw/books/head-first-csharp-5e/original.pdf#page=82|PDF 82]]

## Book observation
Set `IsVisible="false"` on the `AnimalButtons` layout in [[wiki/concepts/xaml-control-trees|XAML]] for the initial screen. On a replay click, two C# [[wiki/concepts/csharp-statements-and-methods|assignment statements]] set the layout's `IsVisible` to `true` and the button's to `false`. The elapsed-time label is outside that layout. [[raw/books/head-first-csharp-5e/original.pdf#page=76|PDF 76]] [[raw/books/head-first-csharp-5e/original.pdf#page=82|PDF 82]]

**Try it.** Draw the two screens before running the app. Compare your prediction with the screenshots on [[raw/books/head-first-csharp-5e/original.pdf#page=83|PDF 83]]. IntelliSense offers members after a dot, while the book's IntelliCode suggests longer completions. Check the suggested name, capitalization and value against your intended change. [[raw/books/head-first-csharp-5e/original.pdf#page=81|PDF 81]] [[raw/books/head-first-csharp-5e/original.pdf#page=83|PDF 83]]

## Recall
If the board is already visible when the app opens, which part of the application should you inspect before changing the click handler?

## Limits
The nearby annotation on [[raw/books/head-first-csharp-5e/original.pdf#page=87|PDF 87]] can be read as assigning startup visibility to C#. The initial value is in the markup on [[raw/books/head-first-csharp-5e/original.pdf#page=82|PDF 82]]. A successful build also leaves room for [[wiki/concepts/build-errors-and-logic-bugs|incorrect behavior]]. Keep this [[wiki/concepts/incremental-development|checkpoint]] separate from [[wiki/sources/ch01-p0084-0087-randomizing-animal-buttons|dealing the animals]]. [[raw/books/head-first-csharp-5e/original.pdf#page=83|PDF 83]]
