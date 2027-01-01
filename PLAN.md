# claude-marketplace

The one list that Claude Code and the owner's claude.ai account install the owner's plugins from.

How it is used is in [`README.md`](README.md).
**Signed off by the owner** on 2027-01-01: R1 to R4 and D1 to D5, from a short form in the chat.

## Requirements

Each has its check, and what the check showed.

- **R1 Only the list** — this repository's one job is to be where the plugins are installed from; it holds no plugin, and each rebuilt plugin joins when ready.
  - Check: every entry names another repository and one full commit, by `python3 check.py`, on each push and pull request.
- **R2 Claude Code** — `develop-plugin` and `manage-project` install and update from here on the owner's Mac, under the names they had (`<plugin>@henrymckay`), with nothing uninstalled on the way.
  - Check: `check.py` installs every listed plugin into an empty set-up; the move itself is rehearsed in a throwaway set-up, then done on the Mac.
- **R3 The account** — the owner's claude.ai account has both plugins from here, and a new version reaches it.
  - Check: the owner adds the marketplace there; the versions the account sends to the Mac are then read from the Mac.
- **R4 No stale pointer** — nothing in `claude-develop-plugin` or `claude-manage-project` still names the `claude` repository as where to install from.
  - Check: a search of both for `henrymckay/claude` followed by anything but `-`.

## Decisions

- **D1 The marketplace keeps the name `henrymckay`**, over the repository's name, so that no installed plugin changes its name or loses its saved options.
  The account shows the repository's name instead, which is harmless.
- **D2 Every entry is pinned to one commit**, over a branch or a tag, so that nothing reaches an install unreviewed; a tag can be moved.
- **D3 The check installs for real**, over validation alone: `claude plugin validate --strict` passed a list naming a commit that does not exist (tried 2027-01-01, Claude Code 2.1.358).
- **D4 The Mac updates these plugins by itself**, over the two manual commands (the owner, 2027-01-01): only a commit put in this list can arrive.
- **D5 The old list in `claude` drops both plugins** once the Mac and the account have moved (the owner, 2027-01-01), so that each release is recorded in one place.
  A machine still on the old list stops getting updates until it is moved.

## Depends on

- **GitHub** — this public repository and its free Actions minutes; removed by archiving the repository.
- **The two plugin repositories** — `claude-develop-plugin` and `claude-manage-project`, each pinned by commit.
- **Claude Code** — `check.py` runs `claude`; the workflow pins 2.1.358 from `npm`, with no login and no secret.
- **The owner's settings, changed by hand or on their word** — the Mac's `extraKnownMarketplaces` entry, with `autoUpdate`; the account's marketplace, with Sync automatically.
  Undone by adding another source under the same name; removing the marketplace instead uninstalls its plugins.

No credential is held or used.

## Assumptions

- **A1 What may change next is the plugins listed and the Claude Code version the check pins**: each is one line, the first in `marketplace.json` and the second in the workflow.

## Milestones

- [ ] **M1 The list and its check** — R1, R2; done when the check passes on GitHub and was seen to fail on a bad list.
- [ ] **M2 The Mac** — R2; done when both plugins are installed from here and load.
- [ ] **M3 The account** — R3; done when the owner has added it and the versions are read back.
- [ ] **M4 The pointers** — R4, D5; done when the search is clean and the old list holds neither plugin.
- [ ] **M5 The finish** — done when a fresh reader has read it and its findings are answered.
