---
type: answer
status: example
---
# When can I override?

## Short answer
No for an ordinary non-virtual class method. Yes for a compatible abstract method, even without the word virtual. [[raw/microsoft/ms-override]]
## Example
A public abstract Speak() can be overridden by Dog.
## Evidence and limits
See [[wiki/concepts/method-overriding]]. The example assumes matching signatures and access.
