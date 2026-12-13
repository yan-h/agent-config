# Agent Config

This repository is the source of truth for personal agent configuration and
skills shared across projects and agent hosts. Project-specific instructions
and skills stay in the project that owns them.

## Layout

- `global/AGENTS.md` — shared personal defaults for coding agents across projects.
- `global/claude/CLAUDE.md` — imports the shared defaults, then adds Claude-only sections.
- `global/claude/auto-mode.json` — standing rules for Claude Code's auto mode: what a session
  may do in the owner's own repositories without his word in the chat each time.
- `global/claude/statusline.sh` — Claude Code status line: location, model, effort, running
  agents, context, and the 5h/7d quota meters.
  It displays the meters but does not record them: the private repo `yan-h/claude-usage` does,
  and its README lists what a new machine must install.
- `global/claude/agents/resumable.md` — a general-purpose subagent type whose prompt cache lasts an
  hour, linked into `~/.claude/agents`; `global/claude/CLAUDE.md` says when to start it.
- `global/claude/remote-control-at-login.sh` and `com.yan.claude-remote-control.plist` — macOS
  LaunchAgent that starts `claude remote-control` in listed projects at login, inside tmux.
- `skills/` — reusable skills shared by agent hosts.
- `scripts/` — repository maintenance helpers.
- Root `AGENTS.md` — instructions for maintaining this repository.

Each immediate child of `skills/` is one skill:

```text
skills/
  skill-name/
    SKILL.md
    agents/       optional host metadata
    scripts/      optional deterministic helpers
    references/   optional instructions loaded on demand
    assets/       optional output resources
```

The shared contract belongs in `SKILL.md`. Host-specific metadata may be
added alongside it, but do not maintain separate Claude and Codex copies of
the same instructions.

## Install shared global instructions

Clone this repository to a stable local directory:

```sh
git clone https://github.com/yan-h/agent-config.git ~/projects/agent-config
```

Back up any existing instruction files and merge their contents into the shared
source before replacing them. Run the install script; it links
Claude's file, which imports the shared one, into `~/.claude`, links the shared
file itself to `~/.codex/AGENTS.md` for Codex and `~/.gemini/GEMINI.md` for
Gemini CLI and Antigravity, links every skill into `~/.claude/skills`, `~/.agents/skills` and `~/.gemini/config/skills`,
installs session-lifecycle's hourly sweep for each `--repo` (see
[Session lifecycle installation](#session-lifecycle-installation)), sets up the
status line, Remote Control at login (both below), `ask-api` (see
`skills/api-second-opinion`) and, where ChatGPT.app is installed and no other
`codex` is on PATH, a `codex` link in `~/.local/bin` for `design-review`'s Codex passes. Rerun it after adding or removing
a skill; it replaces only links, skips any real file in the way, and keeps the
projects already registered.

```sh
~/projects/agent-config/scripts/install.sh --repo ~/projects/harmonigraph --repo ~/projects/otonal --repo ~/projects/agent-config
```

For Zed, link the shared file by hand:

```sh
mkdir -p ~/.config/zed
ln -s ~/projects/agent-config/global/AGENTS.md ~/.config/zed/AGENTS.md
```

Antigravity also loads always-on rules from `~/.gemini/config/rules/`; do not
link the shared file there as well, or it loads twice.

`scripts/install.sh` links Claude's status line to `~/.claude/statusline.sh` and adds
`statusLine` to `~/.claude/settings.json`, leaving a different existing `statusLine` alone.
Outside the cloud it also sets `cleanupPeriodDays` to 365 unless one is already set, so
transcripts outlive Claude Code's 30-day default (about 20 GB a year at current use).
The status line needs `jq`, which the installer checks for but does not install; the optional
`ant` CLI refreshes its context-window table.

It also copies the entries of `global/claude/auto-mode.json` into `autoMode` in
`~/.claude/settings.json`: auto mode's classifier reads rules from user and managed
settings, never from a project's. It writes each entry under the tag `[agent-config]`, and a
rerun replaces the entries with that tag and keeps any others, so change these rules in the
file and rerun, and add a machine's own rules through `/permissions`, which has an Auto mode
tab. `claude auto-mode config` prints what is in effect, and `claude auto-mode critique`
reviews the entries.

To restart `claude remote-control` servers at login on macOS, list one project per line
(optionally followed by `claude remote-control` flags), then rerun `scripts/install.sh`, which
links the script and loads the LaunchAgent whenever the list exists. It needs `tmux`.
Deleting the list later does not unload the agent: also run
`launchctl bootout gui/$(id -u)/com.yan.claude-remote-control`.

```sh
printf '%s\n' '~/projects/app --spawn worktree' > ~/.claude/remote-control-projects
```

Each server runs in its own window of the tmux session `claude-rc`; see them with
`tmux attach -t claude-rc`. The project list stays on the machine, out of this repository.
launchd reruns the script every 5 minutes, which starts servers for newly listed projects
and brings back the whole set if the tmux server is gone; it skips every window that exists.
A server that exits (it gives up after 10 minutes of connection errors) is restarted by its
own window a minute later, with the earlier output left in the scrollback.
A window started by an older version of the script keeps its old command until it is recreated:
`tmux kill-session -t claude-rc`, then kickstart.
The agent's `ProcessType` is likewise fixed when the tmux server starts, so a change to it
needs `tmux kill-server` before the kickstart, which ends every running Remote Control session.
Each server runs under a login shell, so its sessions get the `PATH` that `~/.zprofile` sets:
put a tool every session needs, such as `cargo`, there. A server reads the profile when it
starts, so after a change run `tmux kill-window -t claude-rc:<project>` and the next rerun
brings that server back, ending only that project's sessions.
To run it now, use `launchctl kickstart gui/$(id -u)/com.yan.claude-remote-control` rather than
running the script from a Claude session, where tmux would belong to the app.
Its log is `~/.claude/remote-control-at-login.log`; a run that changes nothing writes nothing, and each server exit is logged there too.
The app counts every session that is not archived against a server's capacity of 32, and ending a session's process does not archive it,
so archive finished sessions by hand in the app; archiving keeps a worktree that holds work.
An agent cannot do it unattended: the host asks for approval on every `archive_session` call, whatever the settings or permission mode.

Use the actual checkout path if it differs from the example.
The import resolves relative to the linked file's real location, so it follows the checkout.
An older `~/.claude/CLAUDE.md` link straight to `global/AGENTS.md` still loads the shared
defaults but misses the Claude-only sections; re-link it with `ln -sfn`.
Start a new agent session to load the instructions.
These paths configure local coding agents, not ordinary web chats or cloud jobs.
Claude Cowork skips user instruction symlinks outside its working directory.

There is no universal global instruction path across agent hosts.
When adding another agent, connect its supported global rules mechanism to
`global/AGENTS.md`; do not assume it reads another host's configuration.
If a host requires settings-backed text instead of a file, keep the shared
source authoritative and refresh that setting when the source changes.

Edits through any link change the versioned file; commit and push them to
save them on GitHub. The `SessionStart` hook `install.sh` adds pulls this checkout
(fast-forward only) when a session starts, so every machine picks up merged edits
then; a new or removed skill, or a change to the auto mode rules, needs `install.sh` rerun.
Keep credentials, session history, caches, and private information out of
this public repository.

## Included skills

- `audit-merges` — trace interactions across a merge range, including changes
  in disjoint files. Reproduce and repair integration defects and follow up
  on eligible filings. Owner-invoked.
- `sweep-issues` — fix and merge every open issue that needs no owner input,
  asking simple decisions up front and reporting the rest. Owner-invoked, and
  invoking it grants merge permission for the run.
- `review-and-merge` — review a PR, or each of a set the owner names, for
  correctness and design if its diff warrants it, fix what the review
  finds worth fixing, wait for its checks, then merge. Makes design adjustments itself;
  the owner's questions, and a verdict to rethink the approach, hold the merge.
  Owner-requested: the owner's own message naming it, alone or chained after
  other work, grants merge permission for the PRs it covers.
- `design-review` — review a change for correctness and for whether another
  design would leave less long-term debt. Read-only; the owner picks which
  alternatives to take.
- `audit-drift` — compare what users need today with a blind account of
  what the product does, then check the original reasons for keeping it.
  Propose cuts and record the owner's answers. Owner-invoked.
- `audit-performance` — measure whole workloads, transitions and recurring
  capacity costs. Remeasure local fixes and report behavioural trades and
  architectural alternatives. Owner-invoked.
- `audit-maintainability` — examine the cost of changing, understanding and
  running the design, including stable mechanisms. Compare removal and
  redesign against real capabilities and representative changes. Owner-invoked.
- `audit-premises` — explore designs made possible by revisiting decisions
  and guarantees. Inventory guarantees and reuse ratings. Area readers,
  independent investigators and six cross-cutting stances inform proposals.
  Experiments and red teams challenge them, including combinations.
  Bring consequential trades together for the owner. Two waves and a last
  round, several million tokens. Owner-invoked.
- `audit-shared` — sections the five audits follow by name. Investigators
  trace complete user activities and challenge the checks used as evidence.
  One register tracks findings through verification. Drift and maintainability
  make fixes on request. Performance fixes local costs with measured gains.
  Merge audits repair interactions. Premises produces proposals. Merging
  requires the owner's own request. This skill is internal.
- `propose-rework` — compare reworking a design, a smaller change and
  keeping it. Test decisive assumptions in scratch, have fresh red teams
  challenge the design and plan the fewest steps to one cutover. Changes
  no code beyond the experiments.
- `api-second-opinion` — `ask-api`, a command that sends a design question,
  second opinion or review with chosen context to Claude Fable (or another
  model) over the API, billed to API credits rather than the subscription,
  behind input and worst-case cost guards. On the owner's request, or unasked
  before a design or plan goes to the owner for decision and wherever it would
  do a Fable subagent's judgement about as well, a plan's design choice
  included. In Claude, `design-review` runs its design passes on Opus subagents.

## Add a skill

Add `skills/<skill-name>/SKILL.md`, then run:

```sh
python3 scripts/check.py
```

The checker validates every skill's required frontmatter, directory name,
and non-empty instructions.

## Make skills discoverable

For a personal installation, `scripts/install.sh` links each skill directory
from this checkout into each user catalog:

```text
~/.claude/skills/<skill-name>        -> <checkout>/skills/<skill-name>
~/.agents/skills/<skill-name>        -> <checkout>/skills/<skill-name>
~/.gemini/config/skills/<skill-name> -> <checkout>/skills/<skill-name>
```

Link individual skills rather than the whole catalog so each host can also
keep tool-specific skills in its native directory.

## Cloud sessions

Claude Code cloud sessions do not see `~/.claude` from your machine. To carry
these instructions and skills into them, give the cloud environment (at
claude.ai/code, Edit environment) this setup script:

```bash
#!/bin/bash
git clone --depth 1 https://github.com/yan-h/agent-config.git ~/projects/agent-config
~/projects/agent-config/scripts/install.sh --cloud
```

`--cloud` puts `ask-api` in `/usr/local/bin` and always exits 0 (a failing setup
script stops the environment from starting). The environment reuses a snapshot
of the setup for up to about 7 days, so the session-start pull is what keeps
skill instructions current; a new or
removed skill, and a change to the auto mode rules, appear only once the snapshot
is rebuilt, which editing the setup script forces. For `ask-api`, add `ASK_API_KEY=<key>` to the environment
variables, from a key of its own in a spend-limited workspace: anyone who uses
the environment, including its agent, can read it.

## Scope rule

A skill belongs here when its behavior is shared. Exact package names,
build commands, artifact locations, and repository history normally belong
in the consuming project's `AGENTS.md`, `CLAUDE.md`, or local skill.

## Session lifecycle installation

`skills/session-lifecycle` is the shared completion procedure and executable implementation.
Projects declare builds and deliverables in `.agent-lifecycle.json` and provide their own loader integration.
After installing the global instruction revision, new sessions of every linked host follow the same procedure.
Already-running sessions need an explicit update; cloud jobs need the project-local contract.

`scripts/install.sh` links the skill into the user catalogs and installs the hourly deterministic macOS fallback by running:

```sh
python3 skills/session-lifecycle/scripts/install.py --repo /path/to/project --repo /path/to/another-project
```

The scripts run on macOS's own `python3` (3.9), and `scripts/check.py` also tests them under `/usr/bin/python3` to hold that floor.
The job runs `python3` from the `PATH` the installer saw, as the projects' hooks and wrappers do.
A rerun without `--repo` keeps the registered projects, and every rerun restarts the job, which sweeps once at load.
A project's own SessionStart wrapper reports a missing skill, since the shared reclaimer is then not there to run.
This installs `com.yan.agent-lifecycle` and a local project list; it does not modify unrelated agent hooks.
A project without `.agent-lifecycle.json` on its main checkout gets only the reclaimer's removal of resolved, clean worktrees, with no build, handoff or cache pruning (resolved against `main` or `origin/main`, so a repository whose primary branch has another name has nothing reclaimed), so any repository can be registered, and registering one before its lifecycle PR merges is safe.
Its runtime and the catalogs' links remain linked to this source checkout: after installing from a PR worktree, reinstall from main before removing that worktree.
The log is `~/Library/Logs/agent-lifecycle.log`.
To stop it, use `launchctl bootout gui/$(id -u)/com.yan.agent-lifecycle`.

`python3 scripts/check.py` runs the lifecycle and reclaimer tests along with the skill checks.
The completion command is for the owning agent; the fallback is a backstop, not permission to discard active work.
Codex source release remains an app action, and protected work can exceed the artifact budget.
