# Agent-safe data

Give an AI agent your code and the **structure** of your data, never the data itself. Run these on your own machine. Each one writes a `data_inventory.csv`: one row per data file with its path, size, hash, Excel sheet names and variable names. Never values, value labels or variable labels. Open it and check it before the agent sees it.

| Your setup | Use |
|---|---|
| **Data outside the project** (code on GitHub, data on OneDrive) | `data_inventory.do`, `data_inventory.R` or `data_inventory.py`. Set the data folder to OneDrive and the output folder to your repo, then run it. |
| **Data inside the project** | `code_only_copy.py <project_folder> <new_folder>`. Makes a copy with no data, logs or notebook outputs, with `data_inventory.csv` inside. Give the agent the copy. |

All four write the same columns, so the inventory also feeds the README's Data Availability Statement.

The `data_inventory` scripts are copied from the [World Bank reproducibility skill](https://github.com/worldbank/wb-reproducible-research-repository/tree/main/ai-skills/reproducibility-skill/assets) (as of commit `283a6fb`, Nov 2, 2026). If they change there, update them here too.
