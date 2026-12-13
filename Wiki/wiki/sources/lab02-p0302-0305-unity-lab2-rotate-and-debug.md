---
type: source
status: verified
book: head-first-csharp-5e
unit: lab02
pdf_start: 302
pdf_end: 305
printed_pages: "260-263"
---
# Unity Lab 2 · Rotating the sphere, Time.deltaTime, and debugging

## Main idea
You'll write C# code to rotate your sphere, then use the Visual Studio debugger to understand Unity's frame-by-frame animation and the Time.deltaTime value. [[raw/books/head-first-csharp-5e/original.pdf#page=302|PDF 302]]

## Book observation
The BallBehaviour class has two empty methods: Start (called before the first frame update) and Update (called once per frame). Add `transform.Rotate(Vector3.up, 180 * Time.deltaTime)` to the Update method. Press the Play button to start the game — the 8 ball spins at half a rotation per second. Unity draws one still frame, then draws the next one very quickly, and your eye interprets the changes as movement. The Update method is called for every GameObject before each frame. Time.deltaTime is the fraction of a second since the last frame; multiplying any value by it turns it into that value per second. Time.deltaTime is static — you don't need an instance of the Time class to use it. [[raw/books/head-first-csharp-5e/original.pdf#page=303|PDF 303]] Add a breakpoint on the Update line and attach Visual Studio to Unity. Use a Hit Count condition (500 frames) to let the game run before the breakpoint hits. Hover over Time.deltaTime to see the elapsed fraction of a second, and add a watch for it. You can calculate your approximate FPS by dividing 1 ÷ Time.deltaTime. [[raw/books/head-first-csharp-5e/original.pdf#page=304|PDF 304]] The debugger stays attached to Unity even when the game is stopped. [[raw/books/head-first-csharp-5e/original.pdf#page=305|PDF 305]]

## Recall
What is Time.deltaTime, and why do you multiply a rotation value by it?

## Limits
The script code, breakpoint, Hit Count, and watch are described in text; screenshots were not verified. The actual code was not run.