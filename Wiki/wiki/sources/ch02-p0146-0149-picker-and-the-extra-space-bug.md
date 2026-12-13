---
type: source
status: verified
book: head-first-csharp-5e
unit: ch02
pdf_start: 146
pdf_end: 149
printed_pages: "104-107"
---
# Picker, AddBird and the extra-space bug

## Main idea
A `Picker` control displays a list of items in a dropdown so the user can pick one. The app adds a `HorizontalStackLayout` (with `Spacing="20")` containing two `VerticalStackLayout` controls: one with a "Pick a bird" label and a `BirdPicker`, another with a "Some birds" label and a `Birds` label. A button named `AddBird` with `Clicked="AddBird_Clicked"` appends the picked bird to the label. The `MainPage` constructor sets `BirdPicker.ItemsSource` to a string array of birds (Duck, Pigeon, Penguin, Ostrich, Owl). [[raw/books/head-first-csharp-5e/original.pdf#page=146|PDF 146]]

## Book observation
`AddBird_Clicked` appends `Environment.NewLine` (a line break) and `BirdPicker.SelectedItem` to `Birds.Text`. The app then shows a bug: extra space at the top of the label. Reproducing the bug is the first step to fixing it: run the app, pick birds in a set sequence, and confirm the extra space appears every time. The bug is reproducible, so it can be investigated deliberately. [[raw/books/head-first-csharp-5e/original.pdf#page=147|PDF 147]] [[raw/books/head-first-csharp-5e/original.pdf#page=148|PDF 148]] [[raw/books/head-first-csharp-5e/original.pdf#page=149|PDF 149]]

## Recall
What does `Environment.NewLine` add, and why is reproducing a bug an important first step?

## Limits
The bug investigation is a detective narrative, not a settled diagnosis. The Picker's maximum-height property is posed as a question, not answered on these pages.