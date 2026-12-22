# Day 8: CI with GitHub Actions

What I built: A CI workflow using GitHub Actions to automatically run Python tests.

What it printed: Test execution results showing whether all three tests passed successfully.

What I learned: I learned how Continuous Integration (CI) works, how GitHub Actions automates testing, and why testing every code change is important.

![output](output_day8.png)

> How: open Day 8 in your ByteClass classroom and do its 5 steps, all in the browser. Fill the 3 lines above. Upload your screenshot as output_day8.png (that exact name) so the picture line shows it.

---
<details><summary>Only if you use a laptop with Git (not needed in the browser)</summary>

## Learn
- Every push runs the tests on a clean machine
- A workflow = triggers + jobs + steps
- Red CI means do not merge

## Steps
1. Open your repo folder. Laptop: open Git Bash (Windows) or Terminal (Mac / Linux) and run `cd cbc-internship-cloud` then `git pull`. Colab: in a cell run `!git clone https://github.com/<your-username>/cbc-internship-cloud.git` (first time only), then `%cd cbc-internship-cloud` and `!git pull`; in Colab put `!` before every command below.
2. Make the folder: `mkdir -p day-08` (it is fine if it is already there).
3. Make the file `day-08/test_hello.py`: in VS Code press File > New File, paste the part of the Script above from the line `# ===== day-08/test_hello.py =====` down to the next `# =====` line, press Ctrl + S (Mac: Cmd + S) and save it as `day-08/test_hello.py`. Colab: start a new cell with the line `%%writefile day-08/test_hello.py`, paste the script under it and run the cell.
4. Make the file `day-08/ci.yml`: in VS Code press File > New File, paste the part of the Script above from the line `# ===== day-08/ci.yml =====` down to the next `# =====` line, press Ctrl + S (Mac: Cmd + S) and save it as `day-08/ci.yml`. Colab: start a new cell with the line `%%writefile day-08/ci.yml`, paste the script under it and run the cell.
5. Make the file `day-08/run_ci.py`: in VS Code press File > New File, paste the part of the Script above from the line `# ===== day-08/run_ci.py =====` down to the next `# =====` line, press Ctrl + S (Mac: Cmd + S) and save it as `day-08/run_ci.py`. Colab: start a new cell with the line `%%writefile day-08/run_ci.py`, paste the script under it and run the cell.
6. Run it from the repo folder: `python day-08/run_ci.py`. Colab: `!python day-08/run_ci.py`.
7. Read what it prints. No red error? Good. Take a screenshot of the output (Windows: Win + Shift + S, Mac: Cmd + Shift + 4) and save it as `output_day8.png`.
8. Make day-08/test_hello.py, day-08/ci.yml and day-08/run_ci.py, then run: `python day-08/run_ci.py`
9. Copy ci.yml to .github/workflows/ci.yml, push, and open the Actions tab on GitHub.
10. Send the link to the green run.
11. Finish `day-08/README.md`: 3 short lines (what you built, what it printed, one thing you learned) plus your answers to the steps above. Save the screenshot in the same folder as `output_day8.png` and add the line `![output](output_day8.png)`.
12. Save it on GitHub: `git add .` then `git commit -m "Day 8: CI with GitHub Actions"` then `git push`. (No Git on this computer? On your repo page press Add file > Upload files, drop the files into the right folder and press Commit changes.)
13. Open https://github.com/<your-username>/cbc-internship-cloud/tree/main/day-08 and check your files are there. Copy that address, paste it in the Day 8 box below and press Send. Day 9 opens at once.
14. Stuck? `ModuleNotFoundError` = run `pip install -r requirements.txt`. `python: command not found` = use `python3`. `No such file or directory` / `FileNotFoundError` = you are not in the repo folder: run `cd cbc-internship-cloud` first. Still stuck: ask in the class Q&A with a screenshot.

## Task
Write 3 tests for the hello app and a GitHub Actions workflow that runs them on every push and pull request.

## Run
```
python day-08/run_ci.py
```

Put your work in this folder, push, and send the folder link in ByteClass.

</details>
