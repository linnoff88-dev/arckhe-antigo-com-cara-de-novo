# Playbook: from an empty folder to a working kit

For anyone who wants to build their own kit with Codex or Claude Code, understanding each part. If you just want to use it, you can start from `antigo.py`. The project is called Antigo com Cara de Novo ("Old with a New Look").

## The design

```mermaid
flowchart LR
  C[Device card] -->|copy| K[Verified copy]
  K -->|x-ray| R[Summary without contents]
  R -->|request| I[Your AI]
  I -->|smallest test| A[Device]
  A -->|button log| I
  I -->|new screens| T[Check size]
  T --> A
  K -->|restore| C
```

The copy is the center. Everything comes from it, and it's what lets you go back.

## The folder

```
antigo-com-cara-de-novo/
  antigo.py        the program: 8 commands, no dependencies
  bancada/         the simulated dashboard: index.html, bancada.css, textos.js, bancada.js
  testes/          test_antigo.py
  VISTORIA.md      the inspection sheet for those who do this for other people
```

## Step 1: the copy that proves itself

```
Create a Python program, with no dependencies, with the commands copiar, conferir and devolver. Copiar saves the files to a new folder along with the SHA-256 fingerprint of each one. Conferir compares everything. Devolver only writes with --sim, refuses if the copy has changed, puts back only what changed and never deletes a new file. Do not follow symlinks or paths that lead outside the folder.
```

Done when: you change a file on the pretend card, restore it, and it comes back identical.

## Step 2: the x-ray

```
Create the raiox command. Read only the beginning of each file. In the header of Windows programs, a "subsystem" field equal to 9 means Windows CE; read the processor too. Recognize ELF programs, signs of Android and QNX, and the size and colors of BMP, PNG, GIF and JPG files. List separately the names that may contain personal data and those related to security. The summary includes names, never contents.
```

Done when: the summary of the example says “Windows CE, processador ARM” (Windows CE, ARM processor).

## Step 3: the buttons

```
Create the botoes command. The log has a MARK_NOME line before each press, followed by the signals that arrived. A signal belongs to a button if it appears in all of that button's presses and in no other button's. Say when no signal arrived and when the signal is shared with another button. Do not guess.
```

Done when: a signal that appears in every button, such as a clock, is not assigned to any of them.

## Step 4: the screens

```
Create the telas command, which compares the new images with the originals by name, format, width, height and colors, and says what is different.
```

Done when: it finds the bar that is 90 pixels tall instead of 72.

## Step 5: the request

```
Create the pedido command. It combines the device, what I want and the x-ray into a text for the AI, with rules: work on the copy, smallest test first, one change at a time, how to go back, separate what was tested from what is a guess, and stop when close to anything that could hurt someone.
```

## Step 6: the simulated dashboard

```
Create a page with no dependencies that has a simulated car dashboard: old screen, new screen, steering wheel buttons, backup camera and a signal recorder. The next-song button fails on the new screen until I record its signal. The backup camera appears on top of everything and the previous screen comes back on its own. Make it work on a phone and with the keyboard.
```

## Step 7: the tests

```bash
python3 -m unittest discover -s testes
python3 antigo.py exemplo pratica
```

## When something fails

| What happens | What to check |
|---|---|
| “já tem conteúdo” (already has contents) | choose a new folder for the copy |
| “saiu diferente na cópia” (came out different in the copy) | the card may be faulty; try another reader |
| The x-ray finds no program | the system is inside the device; the card only holds data |
| “Nenhum sinal chegou” (No signal arrived) | the button uses another wire; stop before opening up the steering wheel |
| “só chegaram sinais que outros botões também mandam” (only signals that other buttons also send arrived) | record again, one button at a time |
| The new screen doesn't open on the device | check the system, processor, name and size of the images; restore the original |

## Maintenance

Keep the copy of the original for the lifetime of the device. If you change the device again, make a new copy first.
