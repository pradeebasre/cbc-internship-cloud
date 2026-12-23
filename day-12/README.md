# Day 12: Project: build and test the API


What I built: Built a Notes API using Flask and SQLite with health, list, and add endpoints.

What it printed: All 4 API tests passed successfully, including the empty-note validation test.

What I learned: Learned how to build and test API endpoints, use SQLite, and handle invalid inputs without

![output](output_day12.png)

> How: open Day 12 in your ByteClass classroom and do its 5 steps, all in the browser. Fill the 3 lines above. Upload your screenshot as output_day12.png (that exact name) so the picture line shows it.

---
<details><summary>Only if you use a laptop with Git (not needed in the browser)</summary>

## Learn
- Flask + SQLite, one file
- Every endpoint gets a test
- Bad input gets a 400, never a crash

## Steps
1. Open your repo folder. Laptop: open Git Bash (Windows) or Terminal (Mac / Linux) and run `cd cbc-internship-cloud` then `git pull`. Colab: in a cell run `!git clone https://github.com/<your-username>/cbc-internship-cloud.git` (first time only), then `%cd cbc-internship-cloud` and `!git pull`; in Colab put `!` before every command below.
2. Make the folder: `mkdir -p project day-12` (it is fine if it is already there).
3. Make the file `project/app.py`: in VS Code press File > New File, paste the part of the Script above from the line `# ===== project/app.py =====` down to the next `# =====` line, press Ctrl + S (Mac: Cmd + S) and save it as `project/app.py`. Colab: start a new cell with the line `%%writefile project/app.py`, paste the script under it and run the cell.
4. Make the file `day-12/test_api.py`: in VS Code press File > New File, paste the part of the Script above from the line `# ===== day-12/test_api.py =====` down to the next `# =====` line, press Ctrl + S (Mac: Cmd + S) and save it as `day-12/test_api.py`. Colab: start a new cell with the line `%%writefile day-12/test_api.py`, paste the script under it and run the cell.
5. Run it from the repo folder: `python day-12/test_api.py`. Colab: `!python day-12/test_api.py`.
6. Read what it prints. No red error? Good. Take a screenshot of the output (Windows: Win + Shift + S, Mac: Cmd + Shift + 4) and save it as `output_day12.png`.
7. Run the app: `python project/app.py` and open http://localhost:8000/health
8. Finish `day-12/README.md`: 3 short lines (what you built, what it printed, one thing you learned) plus your answers to the steps above. Save the screenshot in the same folder as `output_day12.png` and add the line `![output](output_day12.png)`.
9. Save it on GitHub: `git add .` then `git commit -m "Day 12: Project: build and test the API"` then `git push`. (No Git on this computer? On your repo page press Add file > Upload files, drop the files into the right folder and press Commit changes.)
10. Open https://github.com/<your-username>/cbc-internship-cloud/tree/main/day-12 and check your files are there. Copy that address, paste it in the Day 12 box below and press Send. Day 13 opens at once.
11. Stuck? `ModuleNotFoundError` = run `pip install -r requirements.txt`. `python: command not found` = use `python3`. `No such file or directory` / `FileNotFoundError` = you are not in the repo folder: run `cd cbc-internship-cloud` first. Still stuck: ask in the class Q&A with a screenshot.

## Task
Build the Notes API (health, list, add) with SQLite and 4 tests, including an empty note that must be refused.

## Run
```
python day-12/test_api.py
```

Put your work in this folder, push, and send the folder link in ByteClass.

</details>
