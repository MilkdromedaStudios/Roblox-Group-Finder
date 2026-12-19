# Roblox-Group-Finder
A tool to help you find ownerless roblox groups :)


- It's really easy, all you need is a discord webhook :)


- It will not send locked groups so don't worry LOLLL.


- On Line 13 Of Main.py Change That To The Range Of Groups You Want To Scan. *(Ex: 20243-345354)*


- If You Want To Run It On Replit, Just Fork This :)

https://replit.com/@AleksGroupFinder/AleksGroupFinder



- Discord Server For Support : https://discord.gg/C6pxTdVetN


![image](https://user-images.githubusercontent.com/71937946/126581208-a7f5a013-7869-4b28-8ba6-c81f1d9e5405.png)

## Deploy on Vercel

1. Import this repo in Vercel (Framework preset: **Other**, no build command).
2. (Optional) Add env var `DISCORD_WEBHOOK_URL` to post hits to Discord.
3. Deploy, open the site and press **Start**.

- `public/index.html`: web UI that repeatedly calls the API.
- `api/scan.py`: serverless function. `GET /api/scan?count=10&min=1000000&max=1150000` checks a batch of random group IDs and returns JSON.
- `main.py`: the original console script (Windows only, not used by Vercel).
