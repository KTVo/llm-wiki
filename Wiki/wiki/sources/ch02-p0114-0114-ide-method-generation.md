---
type: source
status: verified
book: head-first-csharp-5e
unit: ch02
pdf_start: 114
pdf_end: 114
printed_pages: "72"
---
# IDE generates a method for you

## Main idea
Replacing the starter lines with a call to `OperatorExamples();` produces a red squiggly underline because the method does not exist yet. The IDE offers a potential fix; pressing Alt+Enter (Visual Studio) or Ctrl+. / ⌘+. (VS Code) reveals it, and choosing "generate the method" adds three lines matching the preview. [[raw/books/head-first-csharp-5e/original.pdf#page=114|PDF 114]]

## Book observation
The generated body contains `throw new NotImplementedException();` as a placeholder, so running the program halts as soon as it hits that statement. The statement that calls a method is the method's name followed by opening and closing parentheses and a semicolon. [[raw/books/head-first-csharp-5e/original.pdf#page=114|PDF 114]]

## Recall
What two things does the IDE tell you when you call a method that does not exist, and what placeholder statement does the generated method contain?

## Limits
The preview window is described as Windows; VS Code may not show a preview and may say "Quick Fix" instead of "potential fixes." The generated method name in the text is given as `OperatorExamples` while the call is `OperatorExamples();`.