# Day 5: Python for ops

What I built: A Python-based server health monitoring tool to check CPU, memory, and disk usage.

What it printed: Server health details, alerts for servers exceeding usage limits, and production servers that need attention first.

What I learned: I learned how to automate server monitoring using Python, read CSV files, check resource limits, and generate reports.


![output](output_day5.png)

> How: open Day 5 in your ByteClass classroom and do its 5 steps, all in the browser. Fill the 3 lines above. Upload your screenshot as output_day5.png (that exact name) so the picture line shows it.

---
<details><summary>Only if you use a laptop with Git (not needed in the browser)</summary>

## Learn
- Automate the boring checks
- Read CSV, compare with limits, write a report
- Prod first: sort alerts by what matters

## Steps
1. Open your repo folder. Laptop: open Git Bash (Windows) or Terminal (Mac / Linux) and run `cd cbc-internship-cloud` then `git pull`. Colab: in a cell run `!git clone https://github.com/<your-username>/cbc-internship-cloud.git` (first time only), then `%cd cbc-internship-cloud` and `!git pull`; in Colab put `!` before every command below.
2. Make the folder: `mkdir -p day-05` (it is fine if it is already there).
3. Make the file `day-05/health_check.py`: in VS Code press File > New File, paste the whole Script above, press Ctrl + S (Mac: Cmd + S) and save it as `day-05/health_check.py`. Colab: start a new cell with the line `%%writefile day-05/health_check.py`, paste the script under it and run the cell.
4. Run it from the repo folder: `python day-05/health_check.py`. Colab: `!python day-05/health_check.py`.
5. Read what it prints. No red error? Good. Take a screenshot of the output (Windows: Win + Shift + S, Mac: Cmd + Shift + 4) and save it as `output_day5.png`.
6. When you run it, it writes report_health.md.
7. Lower the disk limit to 70 and run again: how many alerts now?
8. Finish `day-05/README.md`: 3 short lines (what you built, what it printed, one thing you learned) plus your answers to the steps above. Save the screenshot in the same folder as `output_day5.png` and add the line `![output](output_day5.png)`.
9. Save it on GitHub: `git add .` then `git commit -m "Day 5: Python for ops"` then `git push`. (No Git on this computer? On your repo page press Add file > Upload files, drop the files into the right folder and press Commit changes.)
10. Open https://github.com/<your-username>/cbc-internship-cloud/tree/main/day-05 and check your files are there. Copy that address, paste it in the Day 5 box below and press Send. Day 6 opens at once.
11. Stuck? `ModuleNotFoundError` = run `pip install -r requirements.txt`. `python: command not found` = use `python3`. `No such file or directory` / `FileNotFoundError` = you are not in the repo folder: run `cd cbc-internship-cloud` first. Still stuck: ask in the class Q&A with a screenshot.

## Task
Check every server in data/servers.csv against CPU 85, memory 90 and disk 80 percent, list the alerts and the prod servers to fix first.

## Run
```
python day-05/health_check.py
```

Put your work in this folder, push, and send the folder link in ByteClass.

</details>
