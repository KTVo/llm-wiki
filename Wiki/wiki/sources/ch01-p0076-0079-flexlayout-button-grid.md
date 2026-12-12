---
type: source
status: verified
book: head-first-csharp-5e
unit: ch01
pdf_start: 76
pdf_end: 79
printed_pages: "34–37"
---
# Build a wrapping grid of animal buttons

## Main idea
Use the [[wiki/sources/ch01-p0072-0075-buttons-labels-and-events|named button and label]] as landmarks. A `FlexLayout` below them groups the sixteen animal buttons. With wrapping enabled, its children continue onto another row when the available width runs out. [[raw/books/head-first-csharp-5e/original.pdf#page=76|PDF 76]] [[raw/books/head-first-csharp-5e/original.pdf#page=77|PDF 77]]

## Book observation
In the [[wiki/concepts/xaml-control-trees|layout diagram]], each button requests 100 units of width and the parent requests a maximum of 400. Four buttons fit across at that width. A narrower window can produce fewer columns. The upper bound matters here, so check `MaximumWidthRequest` carefully. [[raw/books/head-first-csharp-5e/original.pdf#page=60|PDF 60]] [[raw/books/head-first-csharp-5e/original.pdf#page=76|PDF 76]] [[raw/books/head-first-csharp-5e/original.pdf#page=78|PDF 78]]

**Exercise.** Create the `AnimalButtons` layout, configure one animal button, then use it as the model for the remaining fifteen. Connect each to the same [[wiki/concepts/event-handlers|click handler]]. Resize the page and compare the result with your prediction. [[raw/books/head-first-csharp-5e/original.pdf#page=77|PDF 77]]

**Check afterward.** The listing on [[raw/books/head-first-csharp-5e/original.pdf#page=78|PDF 78]] continues on [[raw/books/head-first-csharp-5e/original.pdf#page=79|PDF 79]]. Check nesting, names and all sixteen `Clicked` attributes as well as the screenshot.

## Recall
Why could an apparently correct four-by-four board still contain a button that will never respond like its neighbors?

## Limits
The layout controls arrangement. At this stage the animal handler can still be empty. Next, [[wiki/sources/ch01-p0080-0083-controlling-game-visibility|switch visibility]] at the container level before [[wiki/sources/ch01-p0084-0087-randomizing-animal-buttons|assigning animals]] to individual children. [[raw/books/head-first-csharp-5e/original.pdf#page=79|PDF 79]] [[raw/books/head-first-csharp-5e/original.pdf#page=82|PDF 82]] [[raw/books/head-first-csharp-5e/original.pdf#page=86|PDF 86]]
