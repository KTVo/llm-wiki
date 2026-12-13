---
type: source
status: verified
book: head-first-csharp-5e
unit: ch03
pdf_start: 226
pdf_end: 229
printed_pages: "184-187"
---
# Chapter 3 · The betting game, AI chatbots and prompt engineering

## Main idea
AI chatbots like Copilot, ChatGPT, and Gemini can do more than answer questions—they can draw pictures, search for information, and even generate code for you. Use the betting game to explore how this works. [[:raw/books/head-first-csharp-5e/original.pdf#page=228|PDF 228]]

## Book observation
The working code for the betting game uses `using Guys;`, `double odds = .75;`, `Random random = new Random();`, and `Guy player = new Guy() { Cash = 100, Name = "The player" };` It writes a line welcoming the player and printing the odds, then runs a loop that calls the Guy object's `WriteMyInfo` method, asks the player how much to bet, reads the line, parses it into an int, and uses `Random.Shared.NextDouble()` to decide whether the player wins or loses. The loop ends when the player runs out of money, then the app prints "The house always wins." There are many different ways to write the same program—getting practice writing code is the best way to become a great developer. The `Pizzazz` class has a `Zippo` field and a `Bamboo` method; the `Abracadabra` class has a `Vavavoom` field and a `Lala` method. To use the complete text of Part 1 of the exercise as a prompt, download the PDF of the first four chapters from GitHub: https://github.com/head-first-csharp/fifth-edition. When the book tested its exercises by pasting them into different AI chatbots, all three AI chatbots generated working code, but one chatbot ignored the instruction to generate top-level statements and created a console app with a `Main` method. Two of the chatbots used object initializers, while one set the fields directly. Prompt engineering is an entire growing field of study—all about designing prompts to get an AI to do what you want it to do. A very small change in a prompt can make a huge difference in the output that the AI generates. [[:raw/books/head-first-csharp-5e/original.pdf#page=227|PDF 227]] [[:raw/books/head-first-csharp-5e/original.pdf#page=229|PDF 229]]

## Recall
What is prompt engineering, and how can AI chatbots generate code?

## Limits
The betting game, AI chatbots and prompt engineering are described in text; screenshots were not verified. The actual code was not run.