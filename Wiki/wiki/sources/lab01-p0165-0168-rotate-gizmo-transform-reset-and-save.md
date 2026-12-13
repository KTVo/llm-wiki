---
type: source
status: verified
book: head-first-csharp-5e
unit: lab01
pdf_start: 165
pdf_end: 168
printed_pages: "123-126"
---
# Unity Lab #1 · Rotate Gizmo, Transform reset and saving the scene

## Main idea
Click the sphere you added, then click the Rotate Tool in the Tools panel. You'll see the Rotate Gizmo with red, blue, and green circles appear on top of the sphere, which you can use to rotate the sphere around the scene. You'll also learn how to reset your Transform components, save your scene, and explore the scene camera. [[raw/books/head-first-csharp-5e/original.pdf#page=165|PDF 165]]

## Book observation
When you click the sphere and the Rotate Tool, the Rotate Gizmo shows red, blue, and green circles. You can rotate the sphere by clicking and dragging each circle. The Transform component drives the location, rotation, and scale of a GameObject; its values change as you move and rotate the sphere. You can reset the Transform component to its default values ([0, 0, 0]) via the context menu. The Tools overlay lets you switch between vertical and horizontal orientations by right-clicking on the two lines; you can also dock it. Use `File >> Save` (or `Ctrl+S` / `⌘S`) to save your scene. The scene camera is the perspective from which the Scene view displays objects; the sphere gets smaller as it moves farther from the camera, and larger as it gets closer. Unity is a powerful tool for game design, and the Unity Labs are designed to reinforce C# tools and concepts from each chapter. [[raw/books/head-first-csharp-5e/original.pdf#page=166|PDF 166]]

## Recall
What is the Rotate Gizmo, and how does the scene camera affect how the sphere looks?

## Limits
The Rotate Gizmo, Transform reset, and scene camera setup are described in text; screenshots were not verified. The actual rotation was not run.