---
type: source
status: verified
book: head-first-csharp-5e
unit: ch01
pdf_start: 88
pdf_end: 91
printed_pages: "46–49"
---
# Trace the replay handler by hand

## Main idea
Use the output of the [[wiki/sources/ch01-p0084-0087-randomizing-animal-buttons|deal]] to test your reading of the code. Repeated starts should give boards with eight pairs, even as their positions vary. Compare the properties that must hold every time with the details that can change. [[raw/books/head-first-csharp-5e/original.pdf#page=88|PDF 88]] [[raw/books/head-first-csharp-5e/original.pdf#page=89|PDF 89]]

## Book observation
**Practice first.** On [[raw/books/head-first-csharp-5e/original.pdf#page=89|PDF 89]], match the shuffled C# statements with their effects. Then close the page and reconstruct the `PlayAgainButton_Clicked` method on paper in execution order. Write a short explanation beside each operation. Track both the current button and the remaining [[wiki/concepts/lists-and-indexing|list entries]].

**Check afterward.** Inspect the connecting lines and the separate handwritten exercise on [[raw/books/head-first-csharp-5e/original.pdf#page=90|PDF 90]]. The matching puzzle arranges statements for the exercise. Use [[raw/books/head-first-csharp-5e/original.pdf#page=87|PDF 87]] to verify their order inside the actual [[wiki/concepts/foreach-loops|loop]]. On [[raw/books/head-first-csharp-5e/original.pdf#page=91|PDF 91]] the authors connect this practice to understanding and later improving code.

## Recall
Which operations happen once per round, and which happen once per button? What would you check if the grid appeared with the right number of buttons but incorrect pairs?

## Limits
One screenshot cannot establish how often a particular layout will recur. Treat the running board as an [[wiki/concepts/incremental-development|incremental checkpoint]]. You can [[wiki/sources/ch01-p0092-0093-git-and-project-history|record it in Git]] before adding [[wiki/sources/ch01-p0094-0097-handling-animal-clicks|the click behavior]]. [[raw/books/head-first-csharp-5e/original.pdf#page=88|PDF 88]] [[raw/books/head-first-csharp-5e/original.pdf#page=92|PDF 92]] [[raw/books/head-first-csharp-5e/original.pdf#page=94|PDF 94]]
