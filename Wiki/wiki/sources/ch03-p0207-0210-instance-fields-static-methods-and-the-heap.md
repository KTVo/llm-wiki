---
type: source
status: verified
book: head-first-csharp-5e
unit: ch03
pdf_start: 207
pdf_end: 210
printed_pages: "165-168"
---
# Chapter 3 · Instance fields, static methods and the heap

## Main idea
You've seen how classes can contain fields as well as methods. When you use the `static` keyword to declare a field or method in a class, you don't need an instance of that class to access it. Methods are what an object does; fields are what an object knows. [[raw/books/head-first-csharp-5e/original.pdf#page=207|PDF 207]]

## Book observation
If you take away the `static` keyword from a field declaration, the field becomes an instance field, and every time you instantiate the class, the new instance that was created gets its own copy of that field. When we want to include fields in a class diagram, we'll draw a horizontal line in the box—the fields go above the line, and methods go below the line. Every instance keeps separate copies of the same data—setting a field on the `enemy2` instance won't have any effect on the `enemy1` or `enemy3` instances. An object's behavior is defined by its methods, and it uses fields to keep track of its state. Class diagrams typically list all of the fields and methods in the class—we call them the class members. When a field is static, there's only one copy of it, and it's shared by all instances. If you take away the `static` keyword from a method declaration, then you'll have to create an instance of the class to use to call the method. Other than that distinction, static methods are just like instance methods—they can take arguments, they can return values, and they live in classes. When your program creates an object, it lives in a part of the computer's memory called the heap—when your code creates an object with a `new` statement, C# immediately reserves space in the heap so it can store the data for that object. The `Clown` class has two fields, `Name` and `Height`, and a method called `WhoAreYou` that uses those fields to write a line to the console. The `*=` operator tells C# to take whatever's on the left of the operator and multiply it by whatever's on the right. [[raw/books/head-first-csharp-5e/original.pdf#page=208|PDF 208]] [[raw/books/head-first-csharp-5e/original.pdf#page=209|PDF 209]] [[raw/books/head-first-csharp-5e/original.pdf#page=210|PDF 210]]

## Recall
What is the difference between static and instance fields, and what is the heap?

## Limits
The instance fields, static methods and heap are described in text; screenshots were not verified. The actual Clown class code was not run.