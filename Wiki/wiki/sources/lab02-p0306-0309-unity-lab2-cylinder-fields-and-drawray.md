---
type: source
status: verified
book: head-first-csharp-5e
unit: lab02
pdf_start: 306
pdf_end: 309
printed_pages: "264-267"
---
# Unity Lab 2 · A cylinder, fields in the class, and Debug.DrawRay

## Main idea
You'll add a cylinder to show the Y axis, add fields to your class so the Script component displays adjustable input boxes, and use Debug.DrawRay to visualize 3D vectors in the Scene view. [[raw/books/head-first-csharp-5e/original.pdf#page=306|PDF 306]]

## Book observation
Create a tall, skinny cylinder from the GameObject menu to make the Y axis visible. Use the Scale tool (R key) to drag the cylinder's scale along each axis; you can type values like 0.1 into the Inspector. [[raw/books/head-first-csharp-5e/original.pdf#page=306|PDF 306]] Add public fields to the BallBehaviour class — XRotation, YRotation, ZRotation (values 0 to 1, combined into a Vector3), and DegreesPerSecond (180). When you add public fields to a Unity script, the Script component shows input boxes that let you modify them; if you change them while the game is stopped, the values save with the scene, but they revert when you stop the game. [[raw/books/head-first-csharp-5e/original.pdf#page=307|PDF 307]] Debug.DrawRay draws a ray — a vector from one point to another — and takes parameters for its start point, end point, and color. The ray only appears in the Scene view, not the Game view. Unity's Debug class methods don't interfere with gameplay. [[raw/books/head-first-csharp-5e/original.pdf#page=308|PDF 308]] Add a fourth argument (.5f) to make each ray stay on screen for half a second, leaving a trail. [[raw/books/head-first-csharp-5e/original.pdf#page=309|PDF 309]]

## Recall
Why do public fields in a Unity script make the Script component show input boxes, and what happens to those values when you stop the game?

## Limits
The cylinder, fields, Script component input boxes, and Debug.DrawRay are described in text; screenshots were not verified. The actual code was not run.