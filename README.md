# 🛒 claude-marketplace

The list that [Claude Code](https://code.claude.com/docs) and a [claude.ai](https://claude.ai) account install these plugins from.
It holds no plugin: each entry of [`marketplace.json`](.claude-plugin/marketplace.json) names a plugin's own repository and the one commit to install.

## 📦 Plugins

- **[`develop-plugin`](https://github.com/henrymckay/claude-develop-plugin)** makes, changes, checks and mends plugins and skills, and records the faults they show in use.
- **[`manage-project`](https://github.com/henrymckay/claude-manage-project)** takes a job, code or not, from a loose conversation to finished, checked work.

Each installs alone and works without the other.

## 🛠️ Install

### In Claude Code

```bash
claude plugin marketplace add henrymckay/claude-marketplace
claude plugin install develop-plugin@henrymckay
claude plugin install manage-project@henrymckay
```

Restart Claude Code, since a session keeps the plugins it started with.

### On a claude.ai account

1. On claude.ai, open Customize, then Plugins.
2. Choose Add, then Add marketplace, and enter `henrymckay/claude-marketplace`.
3. Install each plugin from the marketplace's page.

The plugins then load in chats, in cloud sessions and in Claude Code wherever that account is signed in.

> [!NOTE]
> Claude Code loads its own install of a plugin and skips the account's copy of the same name, so having both loads nothing twice.

## 🔄 Update

A new version arrives only once this list names its commit.

- **By itself** — in Claude Code, run `/plugin`, open Marketplaces and turn on auto-update for `henrymckay`; on claude.ai, turn on Sync automatically on the marketplace's page.
  Both are off until turned on.
- **By hand** — in Claude Code, run the two commands below and restart; on claude.ai, choose Check for updates.

```bash
claude plugin marketplace update henrymckay
claude plugin update manage-project@henrymckay
```

## ➕ Add or update a plugin

1. Raise `version` in the plugin's own `plugin.json` and merge it there, since an install with the same version never updates.
2. On a branch here, put the merged commit's full SHA in the plugin's entry, or add an entry like its neighbours.
3. Run the check, then open a pull request, which runs it again.

```bash
python3 check.py
```

[`check.py`](check.py) validates the list, refuses an entry that names no full commit, and installs every plugin into an empty set-up.
It needs `claude`, `git` and Python 3.10 or later.

> [!WARNING]
> Remove a plugin's entry only once no install needs it.
> Removing the marketplace from a machine uninstalls its plugins and deletes their saved options.

## 🗂️ Records

[`PLAN.md`](PLAN.md) holds what the list is for, what was checked and what it depends on.

## 📄 Licence

[MIT](LICENSE).
