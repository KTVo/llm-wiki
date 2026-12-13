---
type: concept
status: verified
book: head-first-csharp-5e
aliases: ["semantic properties","SetValue","SemanticProperties.DescriptionProperty","screen readers","accessibility","Narrator","VoiceOver"]
---
# Semantic properties, SetValue and accessibility

## Rule and evidence
Semantic properties let the screen reader narrate controls that generate text at runtime. `SetValue` sets a control's semantic properties in code. `SemanticProperties.DescriptionProperty` is a semantic property that lets the screen reader read generated text. Setting `SemanticProperties.Description` on a control that has children can prevent the screen reader from reaching those children. Setting it on a `Label` causes the screen reader to read that description instead of the label text. The correct approach is to use `SetValue` to combine the description with the label text. [[raw/books/head-first-csharp-5e/original.pdf#page=297|PDF 297]] [[raw/books/head-first-csharp-5e/original.pdf#page=298|PDF 298]]

Accessibility features include screen readers (Windows Narrator, macOS VoiceOver). Narrator reads the contents of a window when you hold the Narrator key and press arrows. VoiceOver reads the contents of a window when you hold the VoiceOver activation key and press A. [[raw/books/head-first-csharp-5e/original.pdf#page=296|PDF 296]]

## Original example
**Original C# code · not run.** Set semantic properties:

```csharp
public MainPage()
{
    InitializeComponent();
    MakeTheMenu();
    item1.SetValue(SemanticProperties.DescriptionProperty,
        "Here are the items on the menu. " + item1.Text);
}
```

## Recall
How do you set semantic properties in code, and why is `SetValue` preferred over `SemanticProperties.Description` in XAML?

## Related concepts
- Use [[wiki/concepts/grid-layout|Grid layout]] to lay out controls that need semantic properties.
- Compare with [[wiki/concepts/xaml-control-trees|XAML control trees and layouts]], which covers control hierarchy.
- Trace semantic properties during [[wiki/concepts/build-errors-and-logic-bugs|debugging]].