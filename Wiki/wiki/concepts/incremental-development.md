---
type: concept
status: verified
book: head-first-csharp-5e
aliases: ["Project decomposition","Incremental testing"]
---
# Incremental development

## Rule and evidence
Break an application into changes small enough to check separately. The [[wiki/sources/ch01-p0060-0063-animal-matching-game-plan|game plan]] gives each stage an observable result. For example, check the [[wiki/sources/ch01-p0076-0079-flexlayout-button-grid|empty board]] at two window widths before you add any random choices. [[raw/books/head-first-csharp-5e/original.pdf#page=62|PDF 62]] [[raw/books/head-first-csharp-5e/original.pdf#page=63|PDF 63]] [[raw/books/head-first-csharp-5e/original.pdf#page=79|PDF 79]]

In the [[wiki/sources/ch01-p0080-0083-controlling-game-visibility|visibility checkpoint]], predict the initial screen and the screen after one click. Run that much, then move on to [[wiki/sources/ch01-p0088-0091-reading-and-tracing-code|checking the deal]]. If the new result differs from your prediction, start with the most recent change. [[raw/books/head-first-csharp-5e/original.pdf#page=83|PDF 83]] [[raw/books/head-first-csharp-5e/original.pdf#page=88|PDF 88]]

The [[wiki/sources/ch01-p0106-0106-review-and-improvements|end-of-project review]] brings the same habit back after a feature works. Describe a possible improvement and decide what you would need to observe to judge it. [[raw/books/head-first-csharp-5e/original.pdf#page=106|PDF 106]]

## Original example
**Original planning exercise · not run.** Build a two-number calculator in stages. First display two fixed inputs. Next display their sum. Then let the reader change one input. Before each change, write down a result that should stay the same and one that should change.

## Recall
If the total changes correctly on launch but stays fixed after an edit, which stage would you revisit first?

## Related concepts
- Start with [[wiki/concepts/dotnet-project-templates|a runnable project]] so the first comparison has a known starting point.
- Use [[wiki/sources/ch01-p0092-0093-git-and-project-history|Git history]] to find an earlier working version when an experiment fails.
- Apply [[wiki/concepts/build-errors-and-logic-bugs|debugging techniques]] to turn a failed checkpoint into a specific test.
