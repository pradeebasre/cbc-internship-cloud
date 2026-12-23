# Day 13: Project: Docker + pipeline


What I built: Created a Dockerfile and CI/CD pipeline for the Notes API with separate test and build jobs.

What it printed: All pipeline stages executed successfully, with tests running before the Docker build.

What I learned: Learned how Docker containers work and how CI/CD pipelines automate testing and

![output](output_day13.png)

> How: open Day 13 in your ByteClass classroom and do its 5 steps, all in the browser. Fill the 3 lines above. Upload your screenshot as output_day13.png (that exact name) so the picture line shows it.

---
<details><summary>Only if you use a laptop with Git (not needed in the browser)</summary>

## Learn
- The same image runs everywhere
- CI: test first, build only when tests pass
- Tag images with the version, never latest

## Steps
1. Open your repo folder. Laptop: open Git Bash (Windows) or Terminal (Mac / Linux) and run `cd cbc-internship-cloud` then `git pull`. Colab: in a cell run `!git clone https://github.com/<your-username>/cbc-internship-cloud.git` (first time only), then `%cd cbc-internship-cloud` and `!git pull`; in Colab put `!` before every command below.
2. Make the folder: `mkdir -p project day-13` (it is fine if it is already there).
3. Make the file `project/Dockerfile`: in VS Code press File > New File, paste the part of the Script above from the line `# ===== project/Dockerfile =====` down to the next `# =====` line, press Ctrl + S (Mac: Cmd + S) and save it as `project/Dockerfile`. Colab: start a new cell with the line `%%writefile project/Dockerfile`, paste the script under it and run the cell.
4. Make the file `project/ci.yml`: in VS Code press File > New File, paste the part of the Script above from the line `# ===== project/ci.yml =====` down to the next `# =====` line, press Ctrl + S (Mac: Cmd + S) and save it as `project/ci.yml`. Colab: start a new cell with the line `%%writefile project/ci.yml`, paste the script under it and run the cell.
5. Make the file `day-13/pipeline.py`: in VS Code press File > New File, paste the part of the Script above from the line `# ===== day-13/pipeline.py =====` down to the next `# =====` line, press Ctrl + S (Mac: Cmd + S) and save it as `day-13/pipeline.py`. Colab: start a new cell with the line `%%writefile day-13/pipeline.py`, paste the script under it and run the cell.
6. Run it from the repo folder: `python day-13/pipeline.py`. Colab: `!python day-13/pipeline.py`.
7. Read what it prints. No red error? Good. Take a screenshot of the output (Windows: Win + Shift + S, Mac: Cmd + Shift + 4) and save it as `output_day13.png`.
8. Make project/Dockerfile and project/ci.yml (copy ci.yml to .github/workflows/ too).
9. Push and check the green run on GitHub.
10. Send the link.
11. Finish `day-13/README.md`: 3 short lines (what you built, what it printed, one thing you learned) plus your answers to the steps above. Save the screenshot in the same folder as `output_day13.png` and add the line `![output](output_day13.png)`.
12. Save it on GitHub: `git add .` then `git commit -m "Day 13: Project: Docker + pipeline"` then `git push`. (No Git on this computer? On your repo page press Add file > Upload files, drop the files into the right folder and press Commit changes.)
13. Open https://github.com/<your-username>/cbc-internship-cloud/tree/main/day-13 and check your files are there. Copy that address, paste it in the Day 13 box below and press Send. Day 14 opens at once.
14. Stuck? `ModuleNotFoundError` = run `pip install -r requirements.txt`. `python: command not found` = use `python3`. `No such file or directory` / `FileNotFoundError` = you are not in the repo folder: run `cd cbc-internship-cloud` first. Still stuck: ask in the class Q&A with a screenshot.

## Task
Containerise the Notes API, write a two-job pipeline (test, then build) and run all the stages locally.

## Run
```
python day-13/pipeline.py
```

Put your work in this folder, push, and send the folder link in ByteClass.

</details>
