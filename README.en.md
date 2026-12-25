# Freedom to Create

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

[![Freedom to Create](guia/assets/banner-en.jpg)](https://inematds.github.io/liberdade-de-criar/guia/en/)

![The tool changes. The freedom to create remains.](aguia.png)

## What it is

How can you tell whether an automation has improved? Two rules generate the same number of sales alerts, but one misses the drop in rice sales. This kit lets you compare the decisions, change the criteria, and check the results using four fictional cases. The example accompanies Nei Maldaner's reflection on the future of work.

You want to use AI while keeping the ability to decide how the work gets done, check the results, and switch tools. This kit includes two PDFs (what Bill Gates said about AI and work in his Decoder interview, and Nei Maldaner's perspective), a browser-based lab with four fictional stores and three alert rules, and a playbook for repeating the test with your own spreadsheet. You can read and experiment for free without an account.

## 📖 User guide

Full guide (landing page + step-by-step instructions): **https://inematds.github.io/liberdade-de-criar/guia/en/**

## Reading and video

- [Bill Gates and the Future of Work · PDF, 3 pages](pdf/Bill_Gates_IA_e_Trabalho.pdf) (in Portuguese) — estimated timelines, income, control, and purpose.
- [INEMA — Freedom to Create · PDF, 6 pages](pdf/INEMA_Liberdade_de_Criar.pdf) (in Portuguese) — from talking with AI to building independent systems.
- [Episode 1 · Bill Gates and AI · 3 min 25 s · audio in Portuguese](https://www.youtube.com/watch?v=eRKnCsWFVrc)
- [Episode 2 · How to keep your independence with AI · 4 min 20 s · audio in Portuguese](https://www.youtube.com/watch?v=_gE0Xv9NQQU)
- [Implementation playbook](PLAYBOOK.en.md)

The timelines are Bill Gates's estimates from his interview with Nilay Patel on Decoder (The Verge). The autonomy levels reflect INEMA's interpretation. AL6 is a hypothesis. The demo compares rules chosen by a person.

## How much it costs

The guide, the lab, the reading materials, and the playbook are free, and the kit doesn't charge for use. You only need an AI subscription, for Claude or Codex, if you want to paste the ready-made prompt. Check the price on the official site.

- **🧠 AI:** Reads the kit, explains the rules, runs the test with your go-ahead, suggests a fifth case, and writes a new test. This uses up your plan's limit.
- **⚙️ Software, no AI:** The lab runs in your browser, and the test of the three rules runs in Python 3 on your computer. Neither one uses AI.

## What’s in the kit

This kit helps you learn to check an alert rule before handing the work over to AI, using a small test to see what each choice gets right and what it misses. Here’s what you get:

**The main pieces**

- **[Alert lab (screen in Portuguese)](laboratorio/index.html)**: compares three rules across four fictional stores and shows alerts, false alarms, and missed alerts.
- **[Reading (in Portuguese): Bill Gates, AI, and work](pdf/Bill_Gates_IA_e_Trabalho.pdf)**: sums up Bill Gates's interview in 3 pages: his estimated timelines, income, control, and purpose.
- **[Reading (in Portuguese): The freedom to create](pdf/INEMA_Liberdade_de_Criar.pdf)**: shares Nei Maldaner's take in 6 pages: why it's still worth building things and how to go from chat to your own systems.
- **[Test playbook](PLAYBOOK.en.md)**: teaches you how to set up the test, find where it fails, and run it again with other cases before automating alerts.

**What else is included**

- **[Python test for the three rules](laboratorio/alertas.py)**: reads the sales spreadsheet and shows, for each rule, the products that got alerts, the false alarms, and the missed alerts.
- **[Sample spreadsheet](laboratorio/vendas.csv)**: lists four fictional products with yesterday's and today's sales, whether the store was open or closed, and whether the drop is real.
- **[Ready-made prompt for your AI](PLAYBOOK.en.md)**: asks the AI for a fifth case, with an out-of-stock product, and a test that fails if missing sales count as zero.
- **[Playbook in English and Spanish](PLAYBOOK.en.md)**: brings the same step-by-step test to anyone who reads English or Spanish.
- **[File check for the readings](SHA256SUMS)**: stores the verification code for each PDF, so you can check that the file you downloaded is intact.

## Installation and use

Download the ZIP using **Code → Download ZIP**, extract its contents, and open [laboratorio/index.html](laboratorio/index.html) in your browser. It works offline without an account. To repeat the test in Python 3, use the standard library.

## The process from start to finish

1. 🧠 Read both PDFs. Choose a decision you would like to check before delegating it.
2. 🧠 Open the lab. Compare **"Volume mínimo"** (Minimum volume) and **"Calendário"** (Calendar). Identify the error before reading the explanation.
3. ⚙️ Run `python3 laboratorio/alertas.py` to check the three rules against the [CSV](laboratorio/vendas.csv).
4. 🧠 With **"Calendário"** (Calendar) enabled, raise the minimum from four to five and see which alert is missed. Undo the change and explain the result.
5. ⚙️ Verify the integrity of the PDFs from the project root with `sha256sum -c SHA256SUMS`.

## Technical setup

- **Requirements:** a browser and, for the command-line test, Python 3 (standard library only).
- **Files:** `laboratorio/index.html` (offline lab with all four cases built in), `laboratorio/vendas.csv` (fictional data), `laboratorio/alertas.py` (compares the three rules), `pdf/` (the two original readings in Portuguese), `SHA256SUMS` (PDF checksums), `guia/` (guide page in PT, `en/`, and `es/`).
- **Test:** `python3 laboratorio/alertas.py` should print `Original • Café, Pão, Arroz` (1 false alert, 0 missed alerts), `Volume mínimo • Café, Pão` (1 false alert, 1 missed alert), and `Com calendário • Café, Arroz` (0 false alerts, 0 missed alerts). `sha256sum -c SHA256SUMS` verifies the PDFs.