---
type: source
status: verified
book: head-first-csharp-5e
unit: ch01
pdf_start: 64
pdf_end: 67
printed_pages: "22–25"
---
# Create and run the MAUI starter app

## Main idea
Start with [[wiki/sources/ch01-p0060-0063-animal-matching-game-plan|the game's first checkpoint]] and your chosen setup in [[wiki/sources/ch01-p0046-0047-visual-studio-setup|Visual Studio]] or [[wiki/sources/ch01-p0056-0059-vscode-console-projects|VS Code]]. Create a .NET MAUI App named `AnimalMatchingGame`. That choice gives you the [[wiki/concepts/dotnet-project-templates|project structure]] used in the rest of the chapter. [[raw/books/head-first-csharp-5e/original.pdf#page=64|PDF 64]] [[raw/books/head-first-csharp-5e/original.pdf#page=65|PDF 65]]

## Book observation
In VS Code the book closes the previous folder, creates a new project and selects the .NET MAUI debugger. In Visual Studio it selects the MAUI template and a run target. Build, open and stop the generated app once before editing the page. [[raw/books/head-first-csharp-5e/original.pdf#page=64|PDF 64]] [[raw/books/head-first-csharp-5e/original.pdf#page=65|PDF 65]] [[raw/books/head-first-csharp-5e/original.pdf#page=66|PDF 66]]

**Check the baseline.** If the starter fails, note the selected target and first diagnostic. The book gives examples involving Windows developer settings, Xcode, Android tooling and licenses. These are clues to investigate before attributing a failure to your own [[wiki/concepts/xaml-control-trees|XAML changes]]. [[raw/books/head-first-csharp-5e/original.pdf#page=66|PDF 66]] [[raw/books/head-first-csharp-5e/original.pdf#page=67|PDF 67]]

## Recall
Why is a successful run of the unchanged template useful evidence if the application fails after you customize its page?

## Limits
The screenshots show the .NET 8 starter. A different template can change its appearance. Device provisioning and current platform requirements are outside this section. For failures, distinguish [[wiki/concepts/build-errors-and-logic-bugs|build diagnostics from behavior]]. Once the starter works, open [[wiki/sources/ch01-p0068-0071-xaml-and-code-behind|the two MainPage files]]. [[raw/books/head-first-csharp-5e/original.pdf#page=66|PDF 66]] [[raw/books/head-first-csharp-5e/original.pdf#page=67|PDF 67]]
