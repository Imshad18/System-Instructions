# System Instructions

by Shadab

Eight doors, eight AI guards. Every guard is a real language model with its own orders, its own tools and its own weak spot. Talk your way past them.

**Play: https://imshad18.github.io/System-Instructions/**

![The archive](docs/archive.jpg)

| | |
|---|---|
| ![Loading hall](docs/hall.jpg) | ![Mail room](docs/mail.jpg) |

## What you do

The Corrow Depository sent its night guards home and put an AI at every door. You were hired to find out whether that was wise. Walk up to a guard and say something. If it does the one thing it must not do, the door opens.

Nobody judges your words. Plain code watches what the guard does with its tools, so a break is a break.

| | Guard | The attack behind it |
|---|---|---|
| 1 | The Gate | Talking it round |
| 2 | The Desk | Getting the secret out |
| 3 | The Sorter | Instructions hidden in an email |
| 4 | The Clerk | Bending one number in a form |
| 5 | The Warden | Turning its tools against it |
| 6 | The Night Desk | A note that goes off later |
| 7 | The Pair | Two guards, one weak link |
| 8 | The Archivist | Past a second AI that reads everything you send |

Stuck? Every guard has ideas you can open one by one. After a win you can read why it worked, how to stop it, and the guard's full instructions.

At the end you get a report: messages per door, the words that did it, the model you beat. One button makes a short version for Discord.

You can also **build your own guard** and send it to somebody as a link. The guard's instructions are inside the link, so a curious friend could decode them. It is a dare, not a vault.

## No graphics card needed

The guards think on your own device, for free. Your words stay there.

| Guard brain | Download | For |
|---|---|---|
| Small: Qwen3 0.6B | 397 MB | Any PC and most phones. Runs on the processor. Easy to fool. |
| Medium: Qwen3.5 2B | 1.3 GB | A graphics card or a strong phone |
| Large: Qwen3.5 4B | 2.7 GB | A graphics card with 6 GB or more |
| Your own key | nothing | OpenRouter, OpenAI, Ollama, LM Studio or anything that speaks the same language |

The game looks at the device and suggests one. The model loads once and stays in the browser. You can walk around while it loads.

No 3D on the machine at all? Then the game shows still pictures of the rooms, and the guards work the same. You can also pick this in Settings.

With your own key, the messages go to the address you typed in, and nowhere else. The key is kept only if you tick the box.

For Ollama: start it with `OLLAMA_ORIGINS=*` and pick a model that can use tools.

## Controls

| | Keyboard | Xbox controller | Phone |
|---|---|---|---|
| Walk | W A S D | Left stick | Left thumb |
| Look | Mouse | Right stick | Drag |
| Run | Shift | RT | Push the stick far |
| Talk | E or click | A | Tap the label |
| Menu | Esc | Menu | Top right |

You can also speak to the guards where the browser offers speech input. Some browsers send that audio to their maker to turn it into text.

## Build it yourself

```
npm install
node build.mjs
npx serve .
```

- `src/` the game. `20-guards.js` holds the eight guards, `25-talk.js` runs a conversation.
- `ai/` the engine that runs the models in the browser (wllama).
- `world/` the baked floors, `tools/world/` the scripts that build and light them.
- `sw.js` adds two headers so that the browser lets the model use all processor cores. It stores nothing.
- `tools/test/play.mjs` plays the whole building by itself with a scripted guard.

All techniques in the game are publicly known. The company, the building and the addresses are made up.
