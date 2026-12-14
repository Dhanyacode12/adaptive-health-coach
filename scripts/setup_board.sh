#!/usr/bin/env bash
# Creates the team's Kanban board under the repo owner's account and links it to the repo.
#
# Who runs it: the repo owner (Dhanyacode12), once.
# Needs: GitHub CLI (https://cli.github.com), logged in as the repo owner with the "project" scope:
#     gh auth login                 # if not logged in yet
#     gh auth refresh -s project    # adds the project permission
# Run from the repo folder:
#     bash scripts/setup_board.sh
#
# What it does:
#   1. creates the project "PCOS Coach – Capstone Board"
#   2. links it to the repo (it then shows in the repo's Projects tab)
#   3. Status column options: To do / Doing / Done
#   4. adds fields: Sprint, Deliverable, Estimate (pd)
#   5. adds the Sprint 1 issues #1–#11 with their current values
set -euo pipefail

REPO="Dhanyacode12/adaptive-health-coach"
OWNER="${REPO%%/*}"
TITLE="PCOS Coach – Capstone Board"

# --- checks -----------------------------------------------------------------
command -v gh >/dev/null || { echo "Please install the GitHub CLI first: https://cli.github.com"; exit 1; }
ME=$(gh api user --jq .login)
if [[ "$ME" != "$OWNER" ]]; then
  echo "You are logged in as '$ME'. This script must be run by the repo owner '$OWNER'."
  echo "Switch with: gh auth login"
  exit 1
fi
if ! gh project list --owner "$OWNER" --limit 1 >/dev/null 2>&1; then
  echo "Your GitHub CLI login is missing the 'project' permission. Run:"
  echo "    gh auth refresh -s project"
  exit 1
fi
if gh project list --owner "$OWNER" --format json --jq '.projects[].title' | grep -Fxq "$TITLE"; then
  echo "A project called '$TITLE' already exists on $OWNER. Nothing to do."
  exit 0
fi

# --- 1. create + 2. link ----------------------------------------------------
echo "Creating project..."
read -r PNUM PID URL < <(gh project create --owner "$OWNER" --title "$TITLE" --format json --jq '"\(.number) \(.id) \(.url)"')
gh project link "$PNUM" --owner "$OWNER" --repo "$REPO"
gh project edit "$PNUM" --owner "$OWNER" \
  --description "Weekly sprints, To do / Doing / Done. Capstone: AI coach for PCOS/PMOS." >/dev/null

# --- 3. Status options --------------------------------------------------------
fid() { gh project field-list "$PNUM" --owner "$OWNER" --format json --jq ".fields[] | select(.name==\"$1\") | .id"; }
STATUS_ID=$(fid "Status")
gh api graphql -f query="mutation { updateProjectV2Field(input: { fieldId: \"$STATUS_ID\", singleSelectOptions: [
  {name: \"To do\", color: GRAY,   description: \"Planned for this sprint\"},
  {name: \"Doing\", color: YELLOW, description: \"Someone is working on it\"},
  {name: \"Done\",  color: GREEN,  description: \"Meets the Definition of Done\"} ] }) { projectV2Field { ... on ProjectV2SingleSelectField { id } } } }" >/dev/null

# --- 4. custom fields ---------------------------------------------------------
echo "Adding fields..."
gh project field-create "$PNUM" --owner "$OWNER" --name "Sprint" --data-type SINGLE_SELECT \
  --single-select-options "S1 (14–18 Dec),S2 (28–31 Dec),S3 (4–8 Jan),S4 (11–15 Jan),S5 (18–20 Jan)" >/dev/null
gh project field-create "$PNUM" --owner "$OWNER" --name "Deliverable" --data-type SINGLE_SELECT \
  --single-select-options "1 Problem & value,2 Feasibility,3 Scope & roadmap,4 Data feature,5 Backend,6 Demo interface,7 GitHub repo,8 Presentation" >/dev/null
gh project field-create "$PNUM" --owner "$OWNER" --name "Estimate (pd)" --data-type NUMBER >/dev/null

# Uses gh's built-in --jq, so jq does not need to be installed.
OPTIONS=$(gh project field-list "$PNUM" --owner "$OWNER" --format json \
  --jq '.fields[] | select(.options) | .name as $f | .options[] | "\($f)|\(.name)|\(.id)"')
option_id() { grep "^$1|$2" <<<"$OPTIONS" | head -1 | cut -d'|' -f3; }
STATUS_FID=$(fid "Status"); SPRINT_FID=$(fid "Sprint")
DELIV_FID=$(fid "Deliverable"); EST_FID=$(fid "Estimate (pd)")

# --- 5. issues ------------------------------------------------------------------
# issue | status | sprint | deliverable | estimate
ITEMS="1|Doing|S1|7 |0.5
2|To do|S1|2 |1
3|To do|S1|2 |0.5
4|To do|S1|4 |1.5
5|To do|S1|2 |1
6|To do|S1|1 |1
7|To do|S1|1 |1
8|To do|S1|1 |2
9|To do|S1|5 |1
10|To do|S1|1 |0.5
11|To do|S1|2 |1"

echo "Adding Sprint 1 issues..."
while IFS='|' read -r NUM STATUS SPRINT DELIV EST; do
  ITEM=$(gh project item-add "$PNUM" --owner "$OWNER" --url "https://github.com/$REPO/issues/$NUM" --format json --jq .id)
  gh project item-edit --id "$ITEM" --project-id "$PID" --field-id "$STATUS_FID" --single-select-option-id "$(option_id Status "$STATUS")" >/dev/null
  gh project item-edit --id "$ITEM" --project-id "$PID" --field-id "$SPRINT_FID" --single-select-option-id "$(option_id Sprint "$SPRINT")" >/dev/null
  gh project item-edit --id "$ITEM" --project-id "$PID" --field-id "$DELIV_FID"  --single-select-option-id "$(option_id Deliverable "$DELIV")" >/dev/null
  gh project item-edit --id "$ITEM" --project-id "$PID" --field-id "$EST_FID"    --number "$EST" >/dev/null
  echo "  #$NUM added"
done <<<"$ITEMS"

cat <<EOF

Done! Board: $URL
It also shows in the repo: https://github.com/$REPO/projects

Two clicks left in the browser:
  1. View menu (the ▾ next to "View 1") → Layout: Board → Save
  2. ⋯ → Settings → Manage access → invite Tim and Irem with Write access
EOF
