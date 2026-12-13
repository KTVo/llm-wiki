---
type: source
status: verified
book: head-first-csharp-5e
unit: ch02
pdf_start: 138
pdf_end: 142
printed_pages: "96-100"
---
# Entry control, properties and event handlers

## Main idea
An `Entry` control displays a box for the user to enter text. Visual Studio's Toolbox window makes adding controls easy: open the Toolbox from the View menu and double-click `Entry` to add an `<Entry>` tag at the cursor. VS Code has no Toolbox, so the XAML must be typed by hand. Add a `Placeholder` property ("Enter some text") and a `SemanticProperties.Hint` for accessibility. [[raw/books/head-first-csharp-5e/original.pdf#page=138|PDF 138]] [[raw/books/head-first-csharp-5e/original.pdf#page=139|PDF 139]]

## Book observation
A third `Label` displays everything the Entry does. The nested tags explain placement: `ContentPage` holds `ScrollView`, which holds `VerticalStackLayout`, and controls appear in the order they appear in the file, so the Entry at the bottom of the file appears at the bottom of the page. The Properties window edits properties (e.g. `Margin="0,0,0,20"` for a 20-pixel bottom margin). A `TextChanged` event handler on the Entry generates `Entry_TextChanged`, which sets `EnteredText.Text = e.NewTextValue;`. Accessibility (semantic hints) makes apps and code better; understanding users helps build the right software. [[raw/books/head-first-csharp-5e/original.pdf#page=140|PDF 140]] [[raw/books/head-first-csharp-5e/original.pdf#page=141|PDF 141]] [[raw/books/head-first-csharp-5e/original.pdf#page=142|PDF 142]]

## Recall
Why does the Entry appear at the bottom of the page, and what does the `Entry_TextChanged` handler do?

## Limits
The Toolbox and Properties window are Visual Studio features; VS Code may not have them yet, so the XAML and event handler may need to be typed by hand. The MAUI template is described as part of .NET 8; a different .NET version may show different XAML.