---
type: source
status: verified
book: head-first-csharp-5e
unit: lab01
pdf_start: 162
pdf_end: 164
printed_pages: "120-122"
---
# Unity Lab #1 · Materials, textures and the 8 Ball

## Main idea
Unity uses materials to provide color, patterns, textures, and other visual effects. Your sphere looks boring right now because it just has the default material, which renders it in a plain, off-white color. Let's make it look like a billiard ball. Select the sphere, then add a texture—a simple image file wrapped around a 3D shape, almost like printing a picture on a rubber sheet and stretching it around the object. [[raw/books/head-first-csharp-5e/original.pdf#page=162|PDF 162]]

## Book observation
When the sphere is selected, you can see its material as a component in the Inspector window. Go to the Billiard Ball Textures page on GitHub (https://github.com/head-first-csharp/fifth-edition) and download the 8 Ball Texture.png file—a 1200 × 600 PNG image designed to look like an 8 ball when Unity "wraps" it around a sphere. Right-click on the Assets folder in the Project window, choose Import New Asset, and import the texture file. Click on 8 Ball Texture in the Project window to select it, then drag it onto your sphere. The sphere now looks like an 8 ball, and the Inspector shows a new material component. Unity created a new Materials folder in the Assets window and added a material called 8 Ball Texture. Unity is a great way to "get" C#: programming is a skill, and practice writing C# code improves your coding skills. The Unity Labs are designed to reinforce C# tools and concepts from each chapter, with lots of options for experimentation. Unity Version Control is a version control system that backs up projects to free cloud storage built into the Unity editor. [[raw/books/head-first-csharp-5e/original.pdf#page=163|PDF 163]] [[raw/books/head-first-csharp-5e/original.pdf#page=164|PDF 164]]

## Recall
What is a texture in Unity, and how do you add one to a sphere?

## Limits
The texture import and material setup are described in text; screenshots were not verified. The actual 8 Ball transformation was not run.