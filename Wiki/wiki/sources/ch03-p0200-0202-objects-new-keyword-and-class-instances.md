---
type: source
status: verified
book: head-first-csharp-5e
unit: ch03
pdf_start: 200
pdf_end: 202
printed_pages: "158-160"
---
# Chapter 3 · Objects, the new keyword and class instances

## Main idea
Objects are C#'s tool that you use to work with a bunch of similar things. Ana can use objects to program her Enemy class just once, and use it as many times as she wants in a program. All you need to create an object is the `new` keyword and the name of a class. [[raw/books/head-first-csharp-5e/original.pdf#page=200|PDF 200]]

## Book observation
A class is like a blueprint for an object—if you wanted to build five identical houses in a suburban housing development, you wouldn't ask an architect to draw up five identical sets of blueprints; you'd just use one blueprint to build five houses. A class defines its members, just like a blueprint defines the layout of the house—you can use one blueprint to make any number of houses, and you can use one class to make any number of objects. When you create a new object from a class, it's called an instance of that class. You use the `new` keyword to create an object; all you need is a variable to use with it. Use the class as the variable type to declare the variable—instead of `int` or `bool`, you'll use a class like `House` or `Enemy`. The statement `House oakDrive115 = new House();` creates a new House object and assigns it to a variable called `oakDrive115`. You've already created instances in your own code—go back to your animal matching program and look for `Random random = new Random();`, and look at your CardPicker class and find the `new` statement. [[raw/books/head-first-csharp-5e/original.pdf#page=201|PDF 201]] [[raw/books/head-first-csharp-5e/original.pdf#page=202|PDF 202]]

## Recall
What is a class instance, and how does the `new` keyword create an object?

## Limits
The objects, `new` keyword and class instances are described in text; screenshots were not verified. The actual code was not run.