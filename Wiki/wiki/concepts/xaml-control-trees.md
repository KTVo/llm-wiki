---
type: concept
status: verified
book: head-first-csharp-5e
aliases: ["XAML hierarchy","MAUI layouts","FlexLayout"]
---
# XAML control trees and layouts

## Rule and evidence
The [[wiki/sources/ch01-p0064-0067-creating-a-maui-project|MAUI starter app]] introduces XAML, an XML-based language for describing an interface. A page is also a control. Parent controls determine how their children are arranged. A pair of tags encloses nested content, while a leaf such as the book's button can close with `/>`. See [[wiki/sources/ch01-p0068-0071-xaml-and-code-behind|the page shell]] and [[wiki/sources/ch01-p0072-0075-buttons-labels-and-events|its named children]]. [[raw/books/head-first-csharp-5e/original.pdf#page=67|PDF 67]] [[raw/books/head-first-csharp-5e/original.pdf#page=68|PDF 68]] [[raw/books/head-first-csharp-5e/original.pdf#page=69|PDF 69]] [[raw/books/head-first-csharp-5e/original.pdf#page=70|PDF 70]] [[raw/books/head-first-csharp-5e/original.pdf#page=75|PDF 75]]

Read the [[wiki/sources/ch01-p0076-0079-flexlayout-button-grid|board diagram]] from the outside in. `ContentPage` holds a `ScrollView`. Inside it a `VerticalStackLayout` puts the replay button, elapsed-time label and `FlexLayout` in order. Only the animal buttons belong to the wrapping layout. This is why [[wiki/sources/ch01-p0080-0083-controlling-game-visibility|hiding that group]] can leave the label on screen. [[raw/books/head-first-csharp-5e/original.pdf#page=76|PDF 76]] [[raw/books/head-first-csharp-5e/original.pdf#page=77|PDF 77]] [[raw/books/head-first-csharp-5e/original.pdf#page=78|PDF 78]] [[raw/books/head-first-csharp-5e/original.pdf#page=79|PDF 79]] [[raw/books/head-first-csharp-5e/original.pdf#page=82|PDF 82]]

A property such as `Text` specifies what a control shows. A name such as `TimeElapsed` lets code find a particular label later. [[raw/books/head-first-csharp-5e/original.pdf#page=72|PDF 72]] [[raw/books/head-first-csharp-5e/original.pdf#page=73|PDF 73]] [[raw/books/head-first-csharp-5e/original.pdf#page=74|PDF 74]]

## Original example
**Original MAUI fragment · XML structure checked, UI not run.** Inside a page that already declares the MAUI namespaces, imagine this small settings panel.

```xml
<VerticalStackLayout>
    <Label Text="Reading settings" />
    <FlexLayout Wrap="Wrap">
        <Button Text="Smaller" />
        <Button Text="Larger" />
    </FlexLayout>
</VerticalStackLayout>
```

## Recall
If you hide just the inner layout, which text should remain visible? How would moving the label inside that layout change the result?

## Related concepts
- Find the page inside a [[wiki/concepts/dotnet-project-templates|MAUI project]] before tracing its nested tags.
- Use [[wiki/concepts/event-handlers|event handlers]] to connect a control to behavior in C#.
- Compare the layout's initial properties with [[wiki/concepts/state-across-events|state that changes during play]].
