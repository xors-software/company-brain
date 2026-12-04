# <Application> threat model

- **Reviewed commit:** <sha>
- **Date:** <YYYY-MM-DD>
- **Owner:** <person who keeps this file current>
- **Method:** code reading only. Nothing was tested on a running system.

## 1. Summary

<Does anything block production? Which threats matter most, and what is the first fix?>

<summary_line printed by check_threat_model.py>

## 2. System

**What it does:** <one or two sentences>

**What we protect:** <data, money, access, uptime>

**Who can reach it:** <users, staff, vendors, the public internet>

**Rules that apply:** <HIPAA, PCI, contract terms, or none>

```mermaid
flowchart LR
  user[User] -->|B1| web[Web app]
  web -->|B2| api[API]
  api -->|B3| db[(Database)]
```

| Boundary | From | To | How the caller is checked |
|---|---|---|---|
| B1 | | | |

## 3. Threats

Type is the STRIDE letter. Status is `Open`, `Mitigated` or `Accepted`. Evidence is a `path:line` in this repository, or only the word UNVERIFIED.

| ID | Type | Attack path | Evidence | First control | Second control | L | I | Status | Fix |
|---|---|---|---|---|---|---|---|---|---|

## 4. Fixes, in order

| # | Fix | Closes | Owner | Due |
|---|---|---|---|---|

## 5. Not verified

<Settings, contracts and deployments that the code cannot prove, and who can confirm each one.>
