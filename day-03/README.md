# Day 3: How the web talks: HTTP

**What I built:** A Python program to analyse HTTP access logs.

**What it printed:** [We will fill this using your actual program output.]

**What I learned:** How HTTP status codes work, how to identify 404 and 503 errors, and how to analyse server logs.

![output](output_day3.png)

> How: open Day 3 in your ByteClass classroom and do its 5 steps, all in the browser. Fill the 3 lines above. Upload your screenshot as output_day3.png (that exact name) so the picture line shows it.

---
<details><summary>Only if you use a laptop with Git (not needed in the browser)</summary>

## Learn
- A request has a method and a path; the answer has a status code
- 2xx ok, 3xx moved, 4xx your mistake, 5xx the server's mistake
- Logs record every request: read them first when something breaks

## Steps
1. Open your repo folder. Laptop: open Git Bash (Windows) or Terminal (Mac / Linux) and run `cd cbc-internship-cloud` then `git pull`. Colab: in a cell run `!git clone https://github.com/<your-username>/cbc-internship-cloud.git` (first time only), then `%cd cbc-internship-cloud` and `!git pull`; in Colab put `!` before every command below.
2. Make the folder: `mkdir -p day-03` (it is fine if it is already there).
3. Make the file `day-03/http_codes.py`: in VS Code press File > New File, paste the whole Script above, press Ctrl + S (Mac: Cmd + S) and save it as `day-03/http_codes.py`. Colab: start a new cell with the line `%%writefile day-03/http_codes.py`, paste the script under it and run the cell.
4. Run it from the repo folder: `python day-03/http_codes.py`. Colab: `!python day-03/http_codes.py`.
5. Read what it prints. No red error? Good. Take a screenshot of the output (Windows: Win + Shift + S, Mac: Cmd + Shift + 4) and save it as `output_day3.png`.
6. In README, write what a 404 and a 503 mean in your own words.
7. Finish `day-03/README.md`: 3 short lines (what you built, what it printed, one thing you learned) plus your answers to the steps above. Save the screenshot in the same folder as `output_day3.png` and add the line `![output](output_day3.png)`.
8. Save it on GitHub: `git add .` then `git commit -m "Day 3: How the web talks: HTTP"` then `git push`. (No Git on this computer? On your repo page press Add file > Upload files, drop the files into the right folder and press Commit changes.)
9. Open https://github.com/<your-username>/cbc-internship-cloud/tree/main/day-03 and check your files are there. Copy that address, paste it in the Day 3 box below and press Send. Day 4 opens at once.
10. Stuck? `ModuleNotFoundError` = run `pip install -r requirements.txt`. `python: command not found` = use `python3`. `No such file or directory` / `FileNotFoundError` = you are not in the repo folder: run `cd cbc-internship-cloud` first. Still stuck: ask in the class Q&A with a screenshot.

## Task
Read data/access.log in Python: count requests per status code, the success rate, the path with the most 404s and the methods used.

## Run
```
python day-03/http_codes.py
```

Put your work in this folder, push, and send the folder link in ByteClass.

</details>
