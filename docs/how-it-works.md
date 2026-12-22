<p align="center"><img src="../assets/icon-art.svg" width="25" alt=""><br>
<sub>THE BIG PICTURE</sub></p>

<h1 align="center">How it works</h1>

<p align="center"><a href="#so-what-is-a-skill">What is a skill?</a> · <a href="#the-whole-trip">The whole trip</a> · <a href="#eight-books-one-publication">Eight books</a> · <a href="#now-explain-it-back">Explain it back</a></p>

## So what is a skill?

It is a folder of written instructions that a coding agent can pick up when a job calls for it. Think of the ring binder a workshop hands to a new hire. Nobody reads it at breakfast. You open it when you are about to use the lathe.

**What's an agent?** An AI model that can read files and run commands in your project, as well as chat.

**Does the skill write the documentation?** No, your agent does. The skill changes what it looks at, what it asks and what it refuses to leave out.

**Does it run anything?** The folder contains Markdown and pictures. There is no program in it.

| You may have heard | What is going on |
| --- | --- |
| "It makes docs simpler." | It makes them easier to use. Hard subjects keep their hard parts, in an order you can follow. |
| "It gives every project the same look." | It asks the agent to find what belongs to *your* project. The reading room is our look. |
| "Installing it changes my docs." | Nothing changes until you ask the agent to work on a page. |

## The whole trip

<p align="center"><img src="../assets/how-it-works.svg" width="780" alt="Four sources go in: your code and tests, the pages you have, questions people asked, and your request. The agent loops through four stages: find the reader's question, choose who should answer, write and draw, check against the source. When a check fails it goes back to the evidence. Pages that teach, look up, explain and warn come out."></p>

**Follow the red arrow.** A check that fails sends the work back to the evidence, and the page changes. Without that arrow you have a writing style. With it you have a method.

**Look at the left side too.** Three of the four sources are things you already have. Old issues are especially valuable, because each one is a reader telling you what they asked and where the page failed them.

## Eight books, one publication

A good computer book had a lesson, a reference, a cartoon, a margin full of warnings and an essay somewhere near the front. One author's voice held them together, and each part did a different job for a different moment.

A repository needs the same variety. The skill asks which moments your readers have, then gives each its own page, or its own paragraph if the project is small. This repository is laid out that way. You can learn the skill from [a lesson](your-first-page.md), you can [look up the exact rules](reference.md), and [the traps have a page](what-the-manual-leaves-out.md). There's [an essay](why-documentation-loses-people.md) for when you wonder whether any of this matters, and [a list to laugh at](ten-ways-to-lose-a-reader.md), a little nervously.

<sub>RELATED &nbsp; [One subject written eight ways](../skills/human-first-technical-markdown/references/influences.md) · [What a repository can do](../skills/human-first-technical-markdown/references/publishing.md) · [The books we studied](../skills/human-first-technical-markdown/references/sources.md)</sub>

## Now explain it back

Try this without scrolling up. *What does the skill do that the request "write better documentation" does not?*

A first answer might be: "It makes the agent write in a human-friendly way." Look hard at *human-friendly*. It is a label standing where an explanation should be. What would the agent do differently on Tuesday?

A second answer: "It makes the agent work out what a particular reader is asking, choose a form that suits the question, and test each claim against the code before I see it." Now you can predict things. Here is one to predict.

**Your project has no tests, no issues and one page of notes. What will the skill do well, and what will it do badly?**

<details>
<summary>Check your prediction</summary>

It can still read the code, so commands, defaults and errors should come out right. It has no record of what confuses people, so its guesses about readers will be weaker, and it should tell you so. You could help more by typing three questions people have asked you than by asking for a better tone.

If you predicted that from the picture, you have it. If not, go back to the left side of the picture and imagine three of the boxes empty.

</details>

<p align="center"><img src="../assets/colophon.svg" width="400" alt=""></p>

<p align="center"><a href="your-first-page.md">← Your first page</a> · <a href="../README.md#reading-room">Reading room</a> · <a href="ten-ways-to-lose-a-reader.md">Ten ways to lose a reader →</a></p>
