# Day 2: Git like a team

**What I built:** A Git workflow using a main branch and a feature branch.

**What it printed:** Branches: feature/health and main. It also showed the commit count and last commit message.

**What I learned:** How to create branches, make commits, merge branches and delete a feature branch.

![output](output_day2.png)

> How: open Day 2 in your ByteClass classroom and do its 5 steps, all in the browser. Fill the 3 lines above. Upload your screenshot as output_day2.png (that exact name) so the picture line shows it.

---
<details><summary>Only if you use a laptop with Git (not needed in the browser)</summary>

## Learn
- main stays working; every change gets its own branch
- commit small, with a message that says why
- merge, then delete the branch

## Steps
1. Open your repo folder. Laptop: open Git Bash (Windows) or Terminal (Mac / Linux) and run `cd cbc-internship-cloud` then `git pull`. Colab: in a cell run `!git clone https://github.com/<your-username>/cbc-internship-cloud.git` (first time only), then `%cd cbc-internship-cloud` and `!git pull`; in Colab put `!` before every command below.
2. Make the folder: `mkdir -p day-02` (it is fine if it is already there).
3. Make the file `day-02/git_flow.sh`: in VS Code press File > New File, paste the whole Script above, press Ctrl + S (Mac: Cmd + S) and save it as `day-02/git_flow.sh`. Colab: start a new cell with the line `%%writefile day-02/git_flow.sh`, paste the script under it and run the cell.
4. Run it from the repo folder: `bash day-02/git_flow.sh`. Colab: `!bash day-02/git_flow.sh`.
5. Read what it prints. No red error? Good. Take a screenshot of the output (Windows: Win + Shift + S, Mac: Cmd + Shift + 4) and save it as `output_day2.png`.
6. When you run it, it practises in a throwaway repo.
7. Now do the same in your own repo: make a branch day-02, add a line to README, push it and open a pull request.
8. Merge your pull request and send its link.
9. Finish `day-02/README.md`: 3 short lines (what you built, what it printed, one thing you learned) plus your answers to the steps above. Save the screenshot in the same folder as `output_day2.png` and add the line `![output](output_day2.png)`.
10. Save it on GitHub: `git add .` then `git commit -m "Day 2: Git like a team"` then `git push`. (No Git on this computer? On your repo page press Add file > Upload files, drop the files into the right folder and press Commit changes.)
11. Open https://github.com/<your-username>/cbc-internship-cloud/tree/main/day-02 and check your files are there. Copy that address, paste it in the Day 2 box below and press Send. Day 3 opens at once.
12. Stuck? `ModuleNotFoundError` = run `pip install -r requirements.txt`. `python: command not found` = use `python3`. `No such file or directory` / `FileNotFoundError` = you are not in the repo folder: run `cd cbc-internship-cloud` first. Still stuck: ask in the class Q&A with a screenshot.

## Task
Practise the branch, commit, merge flow and open your first pull request in your own repo.

## Run
```
bash day-02/git_flow.sh
```

Put your work in this folder, push, and send the folder link in ByteClass.

</details>
