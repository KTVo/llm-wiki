---
type: source
status: verified
book: head-first-csharp-5e
unit: lab02
pdf_start: 310
pdf_end: 312
printed_pages: "268-270"
---
# Unity Lab 2 · Rotate around a point, experiment, and bullet points

## Main idea
You'll learn to rotate a GameObject around a point in the scene (not just its own center) using transform.RotateAround, then experiment on your own with the Unity tools and methods from the first two labs. [[raw/books/head-first-csharp-5e/original.pdf#page=310|PDF 310]]

## Book observation
The transform.Rotate method rotates a GameObject around its own center, but transform.RotateAround rotates a GameObject around a point in the scene. Its first parameter is the point to rotate around — use Vector3.zero, a shortcut for new Vector3(0, 0, 0). [[raw/books/head-first-csharp-5e/original.pdf#page=310|PDF 310]] Change the sphere's X position to 5 so it rotates in place away from the scene center, then switch to RotateAround so it rotates in a big circle around the center point. [[raw/books/head-first-csharp-5e/original.pdf#page=311|PDF 311]] Experiment with changing the rotation field values, resetting the Transform component, and moving the sphere to see how rotation works in 3D. [[raw/books/head-first-csharp-5e/original.pdf#page=312|PDF 312]] The lab ends with a "Get creative" section and a set of bullet points summarizing the key concepts: scripts attach to GameObjects, Update is called once per frame, Time.deltaTime turns values into per-second values, the Visual Studio debugger attaches to Unity, Hit Count conditions, fields retain values between method calls, public fields show input boxes in the Script component, new Vector3 creates 3D vectors, Debug.DrawRay draws vectors in the Scene view, and transform.RotateAround rotates around a point in the scene.

## Recall
What is the difference between transform.Rotate and transform.RotateAround, and what does Vector3.zero do?

## Limits
The RotateAround method, experimentation, and bullet points are described in text; screenshots were not verified. The actual code was not run.