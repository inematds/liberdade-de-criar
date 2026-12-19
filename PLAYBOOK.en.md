# From a spreadsheet to an alert you can verify

**🇧🇷 [Português](PLAYBOOK.md) · 🇺🇸 [English](PLAYBOOK.en.md) · 🇪🇸 [Español](PLAYBOOK.es.md)**

The goal is to compare an automated routine’s decisions against known cases and make sure that fewer alerts don’t hide a failure. Use a browser and Python 3. Tested on Linux, with no external services or cloud computing costs.

```text
Yesterday’s and today’s sales → minimum → calendar → alerts
                                                       ↓
Known cases ────────────────────────────────────→ comparison
```

## 1. Record the baseline

In an empty folder, create the `laboratorio` subfolder. Save [vendas.csv](laboratorio/vendas.csv) there using UTF-8 encoding. Each row represents a different retail location. Before adjusting the rule, identify the actual sales drops through human review. In this example, coffee and rice need alerts. The bread record is from the closed store.

## 2. Reproduce the decision

Save [alertas.py](laboratorio/alertas.py) alongside the data. From the root folder, run `python3 laboratorio/alertas.py`. If the sales file can’t be found, check that both files are in the same folder.

| Rule | Alerts | False alarms | Missed alerts |
|---|---|---:|---:|
| Initial | Coffee, bread, and rice | 1 | 0 |
| Minimum of ten | Coffee and bread | 1 | 1 |
| “Calendário” (Calendar) | Coffee and rice | 0 | 0 |

## 3. Find where the rule fails

Save [index.html](laboratorio/index.html) in the same folder and open it in your browser. The page includes all four cases so it can run offline. Changing the CSV affects only the Python test. Use “Calendário” (Calendar) and compare “Volume mínimo” (Minimum volume) settings of 4 and 5. To return to the starting point, click Initial rule.

## 4. Run an independent experiment

Prompt for a coding agent

> Read the four cases and propose a fifth in which an open store is out of stock. Distinguish a stockout from a data read error. Show which decision requires human review and write a test that fails if missing sales data is treated as zero. Do not send real alerts.

Repeat with a separate sample and record review time, false alarms, and missed alerts. Before automating delivery, agree with the team on who can stop it. Keep the data and the previous rule so you can roll back. This kit runs on demand and does not schedule alerts.