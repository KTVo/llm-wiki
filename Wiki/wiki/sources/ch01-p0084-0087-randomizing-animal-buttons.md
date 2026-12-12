---
type: source
status: verified
book: head-first-csharp-5e
unit: ch01
pdf_start: 84
pdf_end: 87
printed_pages: "42–45"
---
# Deal eight pairs across sixteen buttons

## Main idea
Extend the [[wiki/sources/ch01-p0080-0083-controlling-game-visibility|replay handler]] with a fresh `List<string>` containing two entries for each of eight animals. The [[wiki/concepts/lists-and-indexing|list]] is a pool of unused entries. Each button receives one entry, then that entry leaves the pool. [[raw/books/head-first-csharp-5e/original.pdf#page=84|PDF 84]] [[raw/books/head-first-csharp-5e/original.pdf#page=85|PDF 85]] [[raw/books/head-first-csharp-5e/original.pdf#page=86|PDF 86]] [[raw/books/head-first-csharp-5e/original.pdf#page=87|PDF 87]]

## Book observation
The [[wiki/concepts/foreach-loops|foreach loop]] visits `AnimalButtons.Children.OfType<Button>()`. For the current button, `Random.Shared.Next(animalEmoji.Count)` selects a position among the remaining entries. Read the string at that index, assign it to `button.Text`, then call `RemoveAt(index)` on the list. The button collection stays in place. [[raw/books/head-first-csharp-5e/original.pdf#page=86|PDF 86]] [[raw/books/head-first-csharp-5e/original.pdf#page=87|PDF 87]]

**Practice.** Put two copies of each of two symbols on four slips of paper. Deal one slip per button and track the number left. Then inspect the printed list on [[raw/books/head-first-csharp-5e/original.pdf#page=86|PDF 86]]. The quoted strings form a collection expression inside square brackets, ending in `];`. Check commas and quotes against the full method on [[raw/books/head-first-csharp-5e/original.pdf#page=87|PDF 87]].

## Recall
Why can the same animal appear twice even though the selected entry is removed after each draw? What would break if you began with only eight entries?

## Limits
The flowchart on [[raw/books/head-first-csharp-5e/original.pdf#page=80|PDF 80]] calls for sixteen pairs. The listing and displayed board show sixteen entries forming eight pairs. The PDF also resolves missing emoji in the extracts and imprecise bracket wording on [[raw/books/head-first-csharp-5e/original.pdf#page=84|PDF 84]] and [[raw/books/head-first-csharp-5e/original.pdf#page=86|PDF 86]]. Follow the rendered listing on [[raw/books/head-first-csharp-5e/original.pdf#page=87|PDF 87]] and [[wiki/sources/ch01-p0088-0091-reading-and-tracing-code|trace it against the board]] on [[raw/books/head-first-csharp-5e/original.pdf#page=88|PDF 88]].
