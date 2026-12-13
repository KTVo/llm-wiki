---
type: source
status: verified
book: head-first-csharp-5e
unit: ch03
pdf_start: 192
pdf_end: 195
printed_pages: "150-153"
---
# Chapter 3 · The MAUI card picker app and reusing the CardPicker class

## Main idea
All of the code for picking random cards is conveniently organized into a class called CardPicker. Now you'll reuse that class in a .NET MAUI app. The app will let the user enter the number of cards they want to pick into an entry, and when the user clicks the button, the app will pick the number of cards they asked for and display them in a multiline label. [[raw/books/head-first-csharp-5e/original.pdf#page=192|PDF 192]]

## Book observation
Accessibility is really important—paying attention to accessibility is a great way to focus on important skills, like understanding your users and their needs. The Label and Entry controls each have a `SemanticProperties.Description` property so the screen reader will read it out loud. The Button control has a `SemanticProperties.Hint` property because the screen reader will read the contents of the button but we still want to give people who use accessibility tools additional context for the control. The XAML for the card picker app uses a `ScrollView` containing a `VerticalStackLayout` with `Spacing="25"` and `Padding="30,0"`. The `AppShell.xaml` file tells your MAUI app what to do when it first starts up—the `ShellContent`'s `Route` property tells it to load the page in your `MainPage.xaml` file. When your MAUI app builds, the code in the XAML file and the C# code in the code-behind file are combined together to create a new class that makes the page work. Once you have code organized into a class, you can use that same class in two projects—copy the `CardPicker.cs` file from your Console App project into your .NET MAUI project, and you'll be able to call its `PickSomeCards` method when the user clicks the button. [[raw/books/head-first-csharp-5e/original.pdf#page=193|PDF 193]] [[raw/books/head-first-csharp-5e/original.pdf#page=194|PDF 194]] [[raw/books/head-first-csharp-5e/original.pdf#page=195|PDF 195]]

## Recall
How does the MAUI card picker app reuse the CardPicker class, and what accessibility properties does it use?

## Limits
The MAUI card picker app and CardPicker class reuse are described in text; screenshots were not verified. The actual MAUI app was not run.