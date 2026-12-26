# Antigo com Cara de Novo ("old with a new look"): modernize an old device with AI

[![Antigo com Cara de Novo: a 15-year-old car got CarPlay with the help of AI](capa/capa.png)](https://linnoff88-dev.github.io/arckhe-antigo-com-cara-de-novo/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

You have a device that still works but is stuck in the past. This free kit helps you and your AI give it a new screen or a new function without losing the original. The idea comes from a real case: with the help of AI, a driver added CarPlay and a new dashboard to a 15-year-old car while keeping the factory head unit. The kit includes a program that copies, examines, checks and restores the device's files, a simulated car dashboard to practice on, and a ready-made prompt for the AI. You need a computer with Python, an AI that can code, and a device of your own with a card or USB. The kit was tested on a simulated device, not on a real car.

## 📖 User guide

Full guide: **https://linnoff88-dev.github.io/arckhe-antigo-com-cara-de-novo/guia/en/** · Simulated dashboard: **https://linnoff88-dev.github.io/arckhe-antigo-com-cara-de-novo/bancada/?l=en** · Build it from scratch: **[PLAYBOOK.en.md](PLAYBOOK.en.md)**

## Ask your AI to do it with you

```
Read the repository https://github.com/linnoff88-dev/arckhe-antigo-com-cara-de-novo (README and antigo.py). Explain to me in plain language what the kit does and what it doesn't do. Don't install anything before I say yes.
After I say yes:
1. Download the kit into this folder, run the tests and create the pretend device with the exemplo command. Show me the copy, the X-ray, the buttons and the screens, one at a time.
2. Ask me what my device is, what it controls and whether it's mine. If it controls something that could hurt someone, stop and explain why.
3. Guide me through copying its card. Only continue once the copy has been verified.
4. Run the X-ray and tell me what is certain, what is a guess and what may contain my personal data.
5. Propose the smallest possible test, alongside the original. Tell me how to test it and how to go back.
One change at a time. Don't replace the original programs, don't break any protection and don't tell me to buy parts before the first test works.
```

## How much it costs

The guide, the kit and the simulated dashboard are free. You need an AI that can code: Codex, which comes with ChatGPT plans, or Claude Code, which comes with Claude's paid plans; check the price on the official website. The kit doesn't call any paid service. The cost of a part, if you need one, depends on the device.

## What's in the kit

This kit is for modernizing an old device with the help of AI, without losing the original. For that, you get:

**A program that does 7 things (`antigo.py`, output in Portuguese):**

| Part | What it's for |
|---|---|
| Copy and verify | saves the card's contents and proves the copy is identical |
| Restore | puts the original files back, only with your yes |
| X-ray | shows the system, the images and what may contain your personal data |
| Buttons | reads the log and tells you which signal belongs to which button |
| Screens | checks whether the new images fit in place of the old ones |
| Prompt | writes the text for the AI with 10 safety rules |
| Example | creates a pretend device to practice on |

**And what comes with it:**

- **[Simulated dashboard](https://linnoff88-dev.github.io/arckhe-antigo-com-cara-de-novo/bancada/?l=en)**: the old screen, the new one, the button that fails and the backup camera, plus the "will it work on my device?" test.
- **[Inspection sheet](VISTORIA.en.md)**: for anyone who wants to offer this as a service.
- **[Playbook](PLAYBOOK.en.md)**: how to build everything from scratch.
- **[12 automated tests](testes/)** for the program.

---

## Technical installation

Python 3.9 or newer, no dependencies. Tested on Linux with Python 3.12 (December 25, 2026); Mac and Windows have not been tested.

```bash
git clone https://github.com/linnoff88-dev/arckhe-antigo-com-cara-de-novo
cd antigo-com-cara-de-novo
python3 -m unittest discover -s testes

python3 antigo.py exemplo pratica
python3 antigo.py copiar pratica/cartao pratica/copia
python3 antigo.py raiox pratica/copia --salvar pratica/raiox.md
python3 antigo.py botoes pratica/registro.txt
python3 antigo.py telas pratica/cartao pratica/telas-novas
python3 antigo.py pedido --aparelho "car head unit, 2011" --quero "phone map on the screen" --raiox pratica/raiox.md
```

| Command | Where it writes | Exits with 1 when |
|---|---|---|
| `copiar <cartão> <cópia>` | only to the copy, which must be a new folder | something prevents a faithful copy |
| `conferir <cópia> [--cartao <pasta>]` | nowhere | the copy has changed |
| `raiox <cópia> [--salvar x.md]` | only to the `--salvar` file, outside the copy | the folder is empty |
| `botoes <registro.txt>` | nowhere | a button has no signal of its own |
| `telas <originais> <novas>` | nowhere | format, size or colors don't match |
| `devolver <cópia> <cartão> [--sim]` | to the card, only with `--sim` | the copy is not intact |

**Button log format:** a `MARK_NOME` line before each press and, below it, what came in (`WM_KEYDOWN 0x000000D2`). A time at the start of the line is ignored. A signal only counts for a button if it appears in every press of that button and in no other.

**What the X-ray recognizes:** Windows CE, Windows, Linux, Android and QNX from the program headers; BMP, PNG, GIF and JPG images. These are clues, not certainties.

## The process, from start to finish

1. 🧠 **You** answer the four questions in the [simulated dashboard](https://linnoff88-dev.github.io/arckhe-antigo-com-cara-de-novo/bancada/?l=en) and decide whether it makes sense to go ahead.
2. ⚙️ `antigo.py copiar` and `conferir` preserve the original.
3. ⚙️ `antigo.py raiox` tells you what's inside. 🧠 You remove anything that contains your personal data.
4. ⚙️ `antigo.py pedido` writes the prompt. 🤖 The AI creates the smallest test.
5. 🧠 You test it on the device and report what you saw.
6. 🧠 You record the buttons. ⚙️ `antigo.py botoes` finds the signal for each one. 🤖 The AI connects the signals.
7. 🤖 The AI redesigns the screens. ⚙️ `antigo.py telas` checks the size.
8. ⚙️ If anything fails, `antigo.py devolver` puts the original back.

## Precautions

Only screens, music, maps and files. Nothing involving brakes, steering, airbags, engines, pressure, heat or medical devices. Test with the car parked and the backup camera working. CarPlay is a trademark of Apple, Windows is a trademark of Microsoft; this project is not affiliated with them or with any car or adapter manufacturers.

## More at ARCKHÉ AI

Free and open content at [arckhe](https://arckhe). License: see [LICENSE](LICENSE).
