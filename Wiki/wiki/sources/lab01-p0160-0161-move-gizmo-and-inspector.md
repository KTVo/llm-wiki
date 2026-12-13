---
type: source
status: verified
book: head-first-csharp-5e
unit: lab01
pdf_start: 160
pdf_end: 161
printed_pages: "118-119"
---
# Unity Lab #1 · The Move Gizmo and the Inspector

## Main idea
The Tools panel lets you choose Transform tools. If the Move Tool isn't selected, click the sphere you added, then click the Move Tool in the Tools overlay. The Move Tool lets you use the Move Gizmo to move GameObjects around the 3D space. You'll see red, green, and blue arrows and a cube appear in the middle of the window—this is the Move Gizmo, which you can use to move the selected object around the scene. [[raw/books/head-first-csharp-5e/original.pdf#page=160|PDF 160]]

## Book observation
When you click on the upper-left face of the cube in the middle of the Move Gizmo, its X and Y arrows light up and you can drag the sphere around the X-Y plane. Click and drag each of the three arrows to drag along each plane individually; click each face of the cube to drag around all three planes. The sphere gets smaller as it moves farther from the scene camera, and larger as it gets closer. Using the Move Tool displays the Move Gizmo as arrows and a cube on top of the selected GameObject; clicking elsewhere deselects it. The Tools overlay lets you choose tools to manipulate GameObjects; in the Wide view it's vertical, and you can right-click to change its orientation or dock it. The Inspector window shows your GameObject's components: Transform, Sphere (Mesh Filter), Mesh Renderer, and Sphere Collider. Every GameObject has a Transform component that drives its location, rotation, and scale. The position values in the Transform component change as you move the sphere with the Move Gizmo. You can reset the Transform component to its default values ([0, 0, 0]) via the context menu. Holding Control while dragging causes the GameObject to snap to the grid. [[raw/books/head-first-csharp-5e/original.pdf#page=161|PDF 161]]

## Recall
What components does a sphere GameObject have in the Inspector, and what does the Transform component do?

## Limits
The Move Gizmo and Inspector setup are described in text; screenshots were not verified. The actual manipulation was not run.