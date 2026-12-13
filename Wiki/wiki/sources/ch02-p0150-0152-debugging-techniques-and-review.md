---
type: source
status: verified
book: head-first-csharp-5e
unit: ch02
pdf_start: 150
pdf_end: 152
printed_pages: "108-110"
---
# Debugging tips, the fix and the chapter review

## Main idea
The first step in debugging is thinking: read the code, understand how it works, and imagine where the bug might be, to decide where to place breakpoints. The `AddBird_Clicked` method is the suspect because the button calls it. Useful debugger commands: Continue Debugging (F5), Step Over (F10), Stop Debugging (Shift+F5), and Toggle Breakpoint (F9). Use the Watch window, Locals window or hovering to track variable values. [[raw/books/head-first-csharp-5e/original.pdf#page=150|PDF 150]]

## Book observation
Setting a breakpoint on the `AddBird_Clicked` line and watching `Birds.Text` shows the value is `null` before the first call, then `\r\n` plus the picked bird after the first call (macOS shows `\n` instead of `\r\n`). The extra space comes from adding a line break to an empty string on the first click. The fix uses `String.IsNullOrEmpty(Birds.Text)` and `!` to negate it, so the line break is only added when the text is not empty, and `Birds.Text += BirdPicker.SelectedItem;` appends the bird. The bullet-point review recaps controls, code-behind, `x:Name`, accessibility, nested layouts and debugging as the chapter's reusable ideas. [[raw/books/head-first-csharp-5e/original.pdf#page=151|PDF 151]] [[raw/books/head-first-csharp-5e/original.pdf#page=152|PDF 152]]

## Recall
Why does the first click add extra space, and how does `String.IsNullOrEmpty` with `!` fix it?

## Limits
The `\r\n` vs `\n` difference is platform-specific (Windows vs macOS). The fix is described in code; the full MAUI app was not run. The "method can return a value" idea is deferred to the next chapter.