# Day 1: Linux and the shell

What I built: A Linux shell script named inventory.sh to analyze server logs and inventory data.

What it printed: Total log lines, 5xx errors, top 3 visitor IPs, server count, production server count, and the server with the fullest disk.

What I learned: Basic Linux commands like wc, grep, cut, sort, uniq, head, and tail, and how to combine commands using pipes.

![output](output_day1.png)
![output](output_day1.png)

> How: open Day 1 in your ByteClass classroom and do its 5 steps, all in the browser. Fill the 3 lines above. Upload your screenshot as output_day1.png (that exact name) so the picture line shows it.

---
<details><summary>Only if you use a laptop with Git (not needed in the browser)</summary>

## Learn
- Files, folders and paths: ls, cd, pwd, cat
- Pipes join small tools: grep, cut, sort, uniq, wc
- Windows? Use WSL or Codespaces; Colab runs bash with !

## Steps
1. Open your repo folder. Laptop: open Git Bash (Windows) or Terminal (Mac / Linux) and run `cd cbc-internship-cloud` then `git pull`. Colab: in a cell run `!git clone https://github.com/<your-username>/cbc-internship-cloud.git` (first time only), then `%cd cbc-internship-cloud` and `!git pull`; in Colab put `!` before every command below.
2. Not done Day 0 yet? Do it first (open Day 0 above): your repo `cbc-internship-cloud` must be on GitHub before you start.
3. Make the folder: `mkdir -p day-01` (it is fine if it is already there).
4. Make the file `day-01/inventory.sh`: in VS Code press File > New File, paste the whole Script above, press Ctrl + S (Mac: Cmd + S) and save it as `day-01/inventory.sh`. Colab: start a new cell with the line `%%writefile day-01/inventory.sh`, paste the script under it and run the cell.
5. Run it from the repo folder: `bash day-01/inventory.sh`. Colab: `!bash day-01/inventory.sh`.
6. Read what it prints. No red error? Good. Take a screenshot of the output (Windows: Win + Shift + S, Mac: Cmd + Shift + 4) and save it as `output_day1.png`.
7. Make YOUR practice data: in the top folder of your repo run `python make_my_data.py` your set number (it is in your classroom) (in Colab: !`python make_my_data.py` your set number (it is in your classroom)). It fills data/ with the numbers of your set, so your answers are your own.
8. Add one more line of your own (for example the server with the highest CPU) and run again.
9. Finish `day-01/README.md`: 3 short lines (what you built, what it printed, one thing you learned) plus your answers to the steps above. Save the screenshot in the same folder as `output_day1.png` and add the line `![output](output_day1.png)`.
10. Save it on GitHub: `git add .` then `git commit -m "Day 1: Linux and the shell"` then `git push`. (No Git on this computer? On your repo page press Add file > Upload files, drop the files into the right folder and press Commit changes.)
11. Open https://github.com/<your-username>/cbc-internship-cloud/tree/main/day-01 and check your files are there. Copy that address, paste it in the Day 1 box below and press Send. Day 2 opens at once.
12. Stuck? `ModuleNotFoundError` = run `pip install -r requirements.txt`. `python: command not found` = use `python3`. `No such file or directory` / `FileNotFoundError` = you are not in the repo folder: run `cd cbc-internship-cloud` first. Still stuck: ask in the class Q&A with a screenshot.

## Task
With shell commands only, count the log lines and the 5xx errors, list the top 3 visitor IPs and find the server with the fullest disk.

## Run
```
bash day-01/inventory.sh
```

Put your work in this folder, push, and send the folder link in ByteClass.

</details>
