---
type: concept
status: verified
book: head-first-csharp-5e
aliases: ["Grid control","Grid.Row","Grid.Column","Grid.RowSpan","Grid.ColumnSpan","Grid.RowDefinitions","Grid.ColumnDefinitions"]
---
# Grid layout: rows, columns, proportional and absolute sizing

## Rule and evidence
The `Grid` control lays out content with rows and columns. You use `Grid.Row` and `Grid.Column` properties to put a child control in a specific row and column. `Grid.RowSpan` and `Grid.ColumnSpan` let a control span multiple rows or columns. Row and column definitions are in `<Grid.RowDefinitions>` and `<Grid.ColumnDefinitions>` sections. Each row or column can have proportional sizes (`2*`, `1.5*`) or absolute sizes in device-independent pixels. The Grid preserves row and column proportions when you change the window size. [[raw/books/head-first-csharp-5e/original.pdf#page=289|PDF 289]] [[raw/books/head-first-csharp-5e/original.pdf#page=291|PDF 291]]

The `Grid` control is for layouts, not data. It contains other controls and gives you a way to design more interesting or intricate layouts than stack panels. [[raw/books/head-first-csharp-5e/original.pdf#page=289|PDF 289]]

This concept overlaps with [[wiki/concepts/xaml-control-trees|XAML control trees and layouts]], which already covers `VerticalStackLayout` and `FlexLayout`. The new material here is the `Grid` control with rows, columns, and proportional/absolute sizing. [[raw/books/head-first-csharp-5e/original.pdf#page=289|PDF 289]]

## Original example
**Original MAUI fragment · XML structure checked, UI not run.** Define rows and columns:

```xml
<Grid>
    <Grid.RowDefinitions>
        <RowDefinition/>
        <RowDefinition Height="2*"/>
    </Grid.RowDefinitions>
    <Grid.ColumnDefinitions>
        <ColumnDefinition Width="2*"/>
        <ColumnDefinition/>
        <ColumnDefinition Width="1.5*"/>
    </Grid.ColumnDefinitions>
    <Border BackgroundColor="DarkGray"/>
    <Border Grid.Column="1"/>
    <Border Grid.Column="2" BackgroundColor="Gray"/>
    <Border Grid.Row="1" Grid.ColumnSpan="2" BackgroundColor="LightGray"/>
    <Border Grid.Row="1" Grid.Column="2"/>
</Grid>
```

## Recall
How do you define rows and columns in a Grid, and what is the difference between proportional (`2*`) and absolute sizing?

## Related concepts
- Compare with [[wiki/concepts/xaml-control-trees|XAML control trees and layouts]], which covers stack panels and flex layouts.
- Use [[wiki/concepts/event-handlers|Event handlers]] to connect Grid controls to behavior in C#.
- Trace Grid layout during [[wiki/concepts/build-errors-and-logic-bugs|debugging]].