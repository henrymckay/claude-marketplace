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

If these plugins came from `henrymckay/claude` before, Claude Code refuses the first command, since both lists are named `henrymckay`.
In `~/.claude/settings.json`, under `extraKnownMarketplaces`, change the `henrymckay` entry's `repo` to `henrymckay/claude-marketplace` and delete its `ref` if it has one.
Then run the three commands, and the ones under [Update](#-update) by hand, since a plugin already installed stays at its old version.

> [!WARNING]
> Do not remove the old marketplace to make room: that uninstalls its plugins and deletes their saved options.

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
- **By hand** — in Claude Code, run the commands below and restart; on claude.ai, choose Check for updates.

```bash
claude plugin marketplace update henrymckay
claude plugin update develop-plugin@henrymckay
claude plugin update manage-project@henrymckay
```

## ➕ Add or update a plugin

1. Raise `version` in the plugin's own `plugin.json` and merge it there, since an install with the same version never updates.
2. On a branch here, put the merged commit's full SHA in the plugin's entry, or add an entry like its neighbours.
3. Run the check, then open a pull request, which runs it again.

```bash
python3 check.py
```

[`check.py`](check.py) validates the list, then installs every plugin into an empty set-up.
It refuses:

- a list not named `henrymckay`;
- an entry that names no full commit, or one not merged in the plugin's repository;
- a new commit whose plugin has the same `version` as the one listed before.

It needs `claude`, `git` and Python 3.10 or later.

To take a plugin out, delete its entry once no install needs it, and add its name to `renames` with the value `null`, so that a machine which still has it is told.

## 🗂️ Records

[`PLAN.md`](PLAN.md) holds what the list is for, what was checked and what it depends on.

## 📄 Licence

[MIT](LICENSE).
