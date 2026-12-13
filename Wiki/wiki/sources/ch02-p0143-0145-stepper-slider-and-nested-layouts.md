---
type: source
status: verified
book: head-first-csharp-5e
unit: ch02
pdf_start: 143
pdf_end: 145
printed_pages: "101-103"
---
# Stepper, Slider and nested layouts

## Main idea
The exercise solution adds six controls to `MainPage.xaml`: a `Stepper` (`Minimum="0" Maximum="10" Increment="1`), two `Label` controls showing the stepper value (`StepperValue`, `BackgroundColor="LightBlue"`), a `Slider` (`Minimum="0" Maximum="1`), and two more `Label` controls showing the slider value (`SliderValue`). The event handlers `Stepper_ValueChanged` and `Slider_ValueChanged` set the label text via `e.NewValue.ToString();`. [[raw/books/head-first-csharp-5e/original.pdf#page=143|PDF 143]] [[raw/books/head-first-csharp-5e/original.pdf#page=144|PDF 144]]

## Book observation
`ToString()` converts a numeric value to text because Stepper and Slider provide numeric values while Labels display text. A `HorizontalStackLayout` stacks controls horizontally next to each other, unlike `VerticalStackLayout` which stacks vertically. Nesting one layout inside another creates more complex layouts: a `HorizontalStackLayout` holds two `VerticalStackLayout` controls side by side. [[raw/books/head-first-csharp-5e/original.pdf#page=145|PDF 145]]

## Recall
What does `.ToString()` do, and how does nesting a `HorizontalStackLayout` inside a `VerticalStackLayout` change the layout?

## Limits
The solution page gives the full XAML and event handlers. The `Slider` default `Maximum="1"` is a decimal bound; the Stepper uses whole numbers. The nested layout diagram is a screenshot description, not a rendered UI.