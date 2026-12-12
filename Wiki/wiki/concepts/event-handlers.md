---
type: concept
status: verified
book: head-first-csharp-5e
aliases: ["Event handling","Event handler methods","Click handlers"]
---
# Event handlers

## Rule and evidence
An event handler is a method the application invokes in response to an event. In [[wiki/sources/ch01-p0072-0075-buttons-labels-and-events|the replay control]], `Clicked` names the handler. The control's `x:Name` identifies the control itself. A generated empty method gives you a place to put the response. [[raw/books/head-first-csharp-5e/original.pdf#page=72|PDF 72]] [[raw/books/head-first-csharp-5e/original.pdf#page=73|PDF 73]] [[raw/books/head-first-csharp-5e/original.pdf#page=74|PDF 74]]

The [[wiki/sources/ch01-p0076-0079-flexlayout-button-grid|animal buttons]] share a method. In [[wiki/sources/ch01-p0094-0097-handling-animal-clicks|the click logic]], `sender` carries the event source, and `sender is Button buttonClicked` checks that source and gives the method a button to work with. The signature also accepts `EventArgs e`. The game gets the animal from the button's text. [[raw/books/head-first-csharp-5e/original.pdf#page=79|PDF 79]] [[raw/books/head-first-csharp-5e/original.pdf#page=95|PDF 95]] [[raw/books/head-first-csharp-5e/original.pdf#page=96|PDF 96]]

Compare that shared method with [[wiki/sources/ch01-p0080-0083-controlling-game-visibility|the replay handler]], which changes the visibility of two controls it already knows by name. The replay handler also [[wiki/sources/ch01-p0084-0087-randomizing-animal-buttons|deals a fresh board]]. An animal click should select one animal without dealing again. [[raw/books/head-first-csharp-5e/original.pdf#page=81|PDF 81]] [[raw/books/head-first-csharp-5e/original.pdf#page=82|PDF 82]] [[raw/books/head-first-csharp-5e/original.pdf#page=87|PDF 87]]

## Original example
**Original MAUI fragment · not run.** Imagine two buttons labeled Blue and Gold wired to the same `Clicked` handler and a label named `Choice` on the page.

```csharp
private void ChooseColor(object sender, EventArgs e)
{
    if (sender is Button selected)
    {
        Choice.Text = selected.Text;
    }
}
```

## Recall
How would you connect a third color to the same behavior? Which value would let you predict what the label shows?

## Related concepts
- First locate the controls in the [[wiki/concepts/xaml-control-trees|XAML tree]] and the handler body in [[wiki/concepts/csharp-statements-and-methods|a method]].
- Use [[wiki/concepts/state-across-events|state across events]] when a later click depends on an earlier one.
- Read [[wiki/concepts/boolean-conditions|conditions]] to understand the test on the sender.
- Compare a click with [[wiki/concepts/dispatcher-timers|a timer callback]] to identify who triggers each method.
