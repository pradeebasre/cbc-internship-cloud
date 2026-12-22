# Day 4: Cloud basics and cost

What I built: A Python program to calculate cloud infrastructure costs.

What it printed: The estimated monthly cloud bill for servers, storage, network data transfer, and a database.

What I learned: I learned about cloud computing components, pricing, and how stopping unused servers can reduce costs.
![output](output_day4.png)

> How: open Day 4 in your ByteClass classroom and do its 5 steps, all in the browser. Fill the 3 lines above. Upload your screenshot as output_day4.png (that exact name) so the picture line shows it.

---
<details><summary>Only if you use a laptop with Git (not needed in the browser)</summary>

## Learn
- Compute, storage, network and managed databases
- You pay per hour and per GB: idle servers still cost money
- Regions: pick one near your users (Mumbai for India)

## Steps
1. Open your repo folder. Laptop: open Git Bash (Windows) or Terminal (Mac / Linux) and run `cd cbc-internship-cloud` then `git pull`. Colab: in a cell run `!git clone https://github.com/<your-username>/cbc-internship-cloud.git` (first time only), then `%cd cbc-internship-cloud` and `!git pull`; in Colab put `!` before every command below.
2. Make the folder: `mkdir -p day-04` (it is fine if it is already there).
3. Make the file `day-04/cost.py`: in VS Code press File > New File, paste the whole Script above, press Ctrl + S (Mac: Cmd + S) and save it as `day-04/cost.py`. Colab: start a new cell with the line `%%writefile day-04/cost.py`, paste the script under it and run the cell.
4. Run it from the repo folder: `python day-04/cost.py`. Colab: `!python day-04/cost.py`.
5. Read what it prints. No red error? Good. Take a screenshot of the output (Windows: Win + Shift + S, Mac: Cmd + Shift + 4) and save it as `output_day4.png`.
6. Make day-04/cost.py and run it. The prices in data/cloud_prices.json are practice prices.
7. Change the plan to 3 small servers and no database: what is the new total?
8. Finish `day-04/README.md`: 3 short lines (what you built, what it printed, one thing you learned) plus your answers to the steps above. Save the screenshot in the same folder as `output_day4.png` and add the line `![output](output_day4.png)`.
9. Save it on GitHub: `git add .` then `git commit -m "Day 4: Cloud basics and cost"` then `git push`. (No Git on this computer? On your repo page press Add file > Upload files, drop the files into the right folder and press Commit changes.)
10. Open https://github.com/<your-username>/cbc-internship-cloud/tree/main/day-04 and check your files are there. Copy that address, paste it in the Day 4 box below and press Send. Day 5 opens at once.
11. Stuck? `ModuleNotFoundError` = run `pip install -r requirements.txt`. `python: command not found` = use `python3`. `No such file or directory` / `FileNotFoundError` = you are not in the repo folder: run `cd cbc-internship-cloud` first. Still stuck: ask in the class Q&A with a screenshot.

## Task
Work out the monthly bill for 2 small servers, 1 medium server, 100 GB storage, 50 GB data out and a small database, and the saving from stopping the small servers at night.

## Run
```
python day-04/cost.py
```

Put your work in this folder, push, and send the folder link in ByteClass.

</details>
