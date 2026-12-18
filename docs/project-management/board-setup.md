# Setting up the team Kanban board

**Who:** Dhanya (repo owner), once. **Time:** about 2 minutes.

**Why Dhanya:** GitHub only shows a board in a repo's **Projects** tab when the board and the repo have the same owner. This repo belongs to `Dhanyacode12`, so the board has to be created under Dhanya's account.

## Steps

On your computer, in the repo folder:

```bash
git pull
gh auth login                 # only if you have never used the GitHub CLI
gh auth refresh -s project    # gives the CLI permission to create boards
bash scripts/setup_board.sh
```

No GitHub CLI yet? Install it from https://cli.github.com (on a Mac: `brew install gh`).

## What the script does

- Creates the board **"PCOS Coach – Capstone Board"** under your account and links it to this repo.
- Sets the columns to **To do / Doing / Done**.
- Adds the fields **Sprint** (S1–S5), **Deliverable** (1–8) and **Estimate (pd)**.
- Adds the Sprint 1 issues **#1–#11** with their current status, sprint, deliverable and estimate.

It stops with a clear message if you are logged in as someone else, if the project permission is missing, or if the board already exists. Running it twice does no harm.

## After the script: two clicks in the browser

1. Open the board using the link the script prints. Then click the **▾** next to "View 1", choose **Layout → Board** and click **Save**.
2. **⋯ → Settings → Manage access → Invite collaborators:** add Tim (`timvpfeiffer`) and Irem with **Write** access.

The board then shows here: https://github.com/Dhanyacode12/adaptive-health-coach/projects

## Afterwards (Tim)

Delete the temporary board on Tim's account (`timvpfeiffer`, project 2) so the team only uses one. Cards moved on that board in the meantime are not carried over.
