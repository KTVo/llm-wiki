---
type: concept
status: verified
book: head-first-csharp-5e
aliases: ["references","this keyword","null","string?","garbage collection","reference reassignment"]
---
# References, the this keyword, null and garbage collection

## Rule and evidence
References are the way you use all of the methods and fields in an object. When you create a reference to a `Dog` object, you can use that reference to access any methods or fields. The `this` keyword is a special variable that you can only use inside an object—it refers to the object that calls it. `null` means a reference points to nothing. The default value for any reference variable is `null`. Setting a reference to `null` marks the object for garbage collection. The `string?` type holds a string that's allowed to be null. `Console.ReadLine` can return null when there are no more lines. [[raw/books/head-first-csharp-5e/original.pdf#page=276|PDF 276]] [[raw/books/head-first-csharp-5e/original.pdf#page=283|PDF 283]]

Reference reassignment lets you change which object a reference points to. You can reassign a reference to point to a different object, or set it to `null`. The "coffee/tea" hint suggests using a temporary variable to hold one value during a swap. [[raw/books/head-first-csharp-5e/original.pdf#page=258|PDF 258]]

## Original example
**Original C# code · not run.** Create references and reassign them:

```csharp
Dog fido;                    // fido starts as null
Dog lucky = new Dog();       // lucky points to a new Dog object
fido = new Dog();            // fido now points to a new Dog object
lucky = null;                // lucky no longer points to its object
```

## Recall
What does the `this` keyword do, and how does `null` relate to garbage collection?

## Related concepts
- Use [[wiki/concepts/csharp-data-types|C# data types]] to understand reference variables and their default values.
- Compare with [[wiki/concepts/arrays|Arrays]], which holds multiple references in one object.
- Trace reference reassignment during [[wiki/concepts/build-errors-and-logic-bugs|debugging]].