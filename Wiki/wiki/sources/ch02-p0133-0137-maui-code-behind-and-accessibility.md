---
type: source
status: verified
book: head-first-csharp-5e
unit: ch02
pdf_start: 133
pdf_end: 137
printed_pages: "91-95"
---
# MAUI code-behind, the counter button and accessibility

## Main idea
The `ExperimentWithControls` MAUI project is created like the Chapter 1 project and run; it shows a robot image, two labels and a "Click me" button. The XAML for the page starts with a `ContentPage` tag containing a `ScrollView`, which contains a `VerticalStackLayout` holding the `Image`, two `Label` tags and the `Button`. Each tag corresponds to one control. [[raw/books/head-first-csharp-5e/original.pdf#page=133|PDF 133]]

## Book observation
The C# code for a MAUI page is called code-behind (`MainPage.xaml.cs`); the XAML and code-behind work together. Clicking the button increments `count` and sets the button text via `CounterBtn.Text = $"Clicked {count} time";` (string interpolation, deferred to Chapter 5). The `x:Name` property gives the control a name (`CounterBtn`) usable in C#. The button's five properties are `x:Name`, `Text`, `SemanticProperties.Hint`, `Clicked` and `HorizontalOptions`. `SemanticProperties` help screen readers; `Clicked="OnCounterClicked"` names the event handler method. Windows uses Narrator; macOS uses VoiceOver. [[raw/books/head-first-csharp-5e/original.pdf#page=134|PDF 134]] [[raw/books/head-first-csharp-5e/original.pdf#page=135|PDF 135]] [[raw/books/head-first-csharp-5e/original.pdf#page=136|PDF 136]] [[raw/books/head-first-csharp-5e/original.pdf#page=137|PDF 137]]

## Recall
What does the `x:Name` property do, and which property tells the app which method to run when the button is clicked?

## Limits
String interpolation (`$` and `{}`) is deferred to Chapter 5. The screen-reader instructions are platform-specific (Windows Narrator, macOS VoiceOver) and describe current OS behavior, not book tooling.