# Git workflow

Last checked: December 2026, against Git 2.55 documentation (git-scm.com). The Git model in
enough depth to predict what commands do, the everyday commands, branching strategies,
worktrees, rebase versus merge, recovering from mistakes, bisect, large files, commit messages,
pull requests, monorepos, and the Windows traps (line endings, case, long paths). Hosting
features (GitHub, GitLab) are mentioned only where they change the workflow.

## The model in five facts

Most Git confusion disappears once these are clear.

1. **A commit is a snapshot** of the whole tree plus metadata and a pointer to its parent(s).
   It is not a diff; diffs are computed on demand.
2. **A branch is a movable pointer to a commit.** Creating one is free. Deleting one deletes the
   pointer, not the commits (they stay reachable through the reflog for a while).
3. **HEAD is "where you are":** usually a pointer to a branch. "Detached HEAD" means it points at
   a commit directly; new commits there belong to no branch and are easy to lose.
4. **Three places hold your work:** the working tree (files on disk), the index or staging area
   (what the next commit will contain), and the repository (commits). `git status` compares all
   three.
5. **Remote-tracking branches** (`origin/main`) are your local copy of where the remote was at
   your last `fetch`. They don't update by themselves; `git fetch` updates them, `git pull` is
   fetch plus merge (or rebase).

**Rewriting history** (amend, rebase, reset) creates new commits and moves pointers. Safe on
commits only you have; disruptive on commits others have pulled.

## Everyday commands

| Need | Command | Note |
|---|---|---|
| Switch branch | `git switch name` | `git switch -c name` creates one. `switch` and `restore` replace the overloaded `checkout` and are no longer marked experimental |
| Discard changes to a file | `git restore path` | **Destroys uncommitted edits to that file**; not recoverable from Git |
| Unstage | `git restore --staged path` | Keeps the edit in the working tree |
| See what you're about to commit | `git diff --staged` | Read it every time; catches debug code and stray files |
| Stage parts of a file | `git add -p` | Interactive: needs a terminal |
| Amend last commit | `git commit --amend` | Only if not pushed, or you'll need a force push |
| Update from remote | `git pull --rebase` or `git fetch` then decide | `git config --global pull.rebase true` makes rebase the default |
| Show history | `git log --oneline --graph --decorate --all` | |
| Who changed this line and why | `git blame -w -C path` | `-w` ignores whitespace, `-C` follows moved code |
| When did this string appear or vanish | `git log -S "text"` | The "pickaxe"; `-G regex` for changed lines matching |
| History of one function | `git log -L :func_name:path/file.py` | |
| Compare two versions of a rewritten branch | `git range-diff main old-branch new-branch` | Reviews a force-pushed PR |
| Temporarily shelve work | `git stash push -m "msg"`, `git stash pop` | Stashes are easy to forget; prefer a WIP commit on a branch |
| Push safely after a rebase | `git push --force-with-lease --force-if-includes` | Refuses if the remote moved since you last fetched and integrated it |

**Never use plain `--force` on a shared branch.** `--force-with-lease` refuses if someone else
pushed since your last fetch; `--force-if-includes` adds a check that you actually integrated
what you fetched (a background fetch in an IDE can otherwise satisfy the lease falsely).

## Branching strategies

| Strategy | How | Fits | Watch out |
|---|---|---|---|
| **Trunk-based** | Short-lived branches (hours to a day or two) merged to `main` often; unfinished work behind feature flags | Teams deploying continuously; small teams | Needs good tests and flags (see `architecture-design.md`) |
| **GitHub flow** | Branch per change, pull request, merge to `main`, deploy `main` | Most web apps | Long-lived branches drift; keep them short |
| **Release branches** | Cut `release/4.2` for stabilisation; fixes go to `main` and are cherry-picked | Mobile apps, versioned software, store review cycles | Fixes forgotten on one side; automate the cherry-pick check |
| **GitFlow** | `develop`, `main`, feature, release and hotfix branches | Rarely needed now; scheduled releases with several versions supported | Heavy; merge conflicts between long-lived branches |

Rule of thumb: the longer a branch lives, the more painful its merge. Merge to `main` daily if
you can, with incomplete features switched off.

## Worktrees: several branches checked out at once

A worktree is a second working directory attached to the same repository, on a different branch.
It's the right tool for working on two things at once (a hotfix while a feature is half done,
parallel AI agents, reviewing a PR without stashing).

```bash
git worktree add ../app-hotfix -b hotfix/login main   # new branch from main
git worktree list
git worktree remove ../app-hotfix                     # when done
git worktree prune                                    # clean up after manual deletion
```

Traps:
- **A branch can be checked out in only one worktree at a time.**
- **Untracked files don't come along:** `.env`, `node_modules`, virtual environments, build
  output. Each worktree needs its own install and its own copy of local config.
- **Scripts with hard-coded paths act on the main checkout,** not the worktree you're standing
  in. A deploy or build script that `cd`s to a fixed directory will test and ship the main tree.
  Check before running one from a worktree.
- **Ports and databases collide** if two worktrees run the dev server or tests against the same
  local database at once.
- `git rebase --update-refs` won't move branches that are checked out in another worktree.

## Rebase or merge

| Situation | Use | Why |
|---|---|---|
| Your private feature branch is behind `main` | `git rebase main` (or `git pull --rebase`) | Linear history, conflicts resolved commit by commit |
| Landing a finished branch into `main` | Squash merge or rebase merge for small changes; merge commit for large ones where the individual commits matter | Team convention; be consistent |
| A shared branch others have pulled | `git merge` | Rebasing rewrites commits they have, forcing them to recover |
| Cleaning up your commits before review | `git rebase --autosquash main` with `fixup!` commits | Below |
| A stack of dependent branches | `git rebase --update-refs main` on the top branch | Moves every branch in the stack along with it (Git 2.38+) |

**The golden rule:** don't rebase commits that exist outside your machine unless everyone using
them expects it (your own PR branch is usually fine; `main` never is).

**Fixup workflow,** which also works without an interactive editor (useful for scripts and AI
agents, which can't drive `git rebase -i`):

```bash
git commit --fixup=abc1234          # records "fixup! <title of abc1234>"
git rebase --autosquash main        # folds it into abc1234; add -i to review the list
```

`git config --global rerere.enabled true` makes Git remember how you resolved a conflict and
reapply it the next time the same conflict appears, which helps with long rebases.

Newer, still experimental (marked so in the 2.55 docs; behaviour may change): `git history`
(`fixup`, `reword`, `split` a past commit without an interactive rebase; no merges, no
conflicts) and `git replay` (rebase-like replay that works in bare repositories). Use rebase in
anything that must keep working.

## Recovering from mistakes

**First rule: stop, and don't run more commands that rewrite things until you understand what
happened.** Almost anything committed is recoverable for weeks; uncommitted work often isn't.

The reflog records every position HEAD and each branch has had, locally, for about 90 days by
default (30 for unreachable entries).

```bash
git reflog                      # find the state before the mistake, e.g. HEAD@{5}
git switch -c rescue HEAD@{5}   # look at it safely on a new branch
git reset --hard HEAD@{5}       # or move the current branch back to it
```

| Mistake | Fix |
|---|---|
| Committed to the wrong branch (not pushed) | `git switch -c right-branch` (keeps the commit), then on the wrong branch `git reset --hard HEAD~1` |
| Bad last commit message (not pushed) | `git commit --amend` |
| Want to undo a pushed commit | `git revert <sha>`: a new commit that undoes it, safe on shared branches |
| Undo a pushed merge | `git revert -m 1 <merge-sha>`. Trap: merging that branch again later brings nothing back, because Git thinks it's already merged; revert the revert first |
| `reset --hard` or rebase went wrong | `git reflog`, then reset to the entry before it |
| Deleted a branch | find its last commit in `git reflog`, `git branch name <sha>` |
| Dropped a stash | `git fsck --unreachable \| grep commit`, inspect candidates with `git show` |
| Conflicted mid-rebase and lost | `git rebase --abort` returns to the start |
| Mid-merge and want out | `git merge --abort` |
| Committed a secret | **Rotate the secret now.** Then remove it from history (below). Rewriting doesn't unpublish it: clones, forks, caches and CI logs keep copies |

`reset` modes, the one people get wrong:

| Command | Moves branch | Index | Working tree |
|---|---|---|---|
| `git reset --soft X` | yes | kept (changes staged) | kept |
| `git reset X` (mixed, default) | yes | reset | kept (changes unstaged) |
| `git reset --hard X` | yes | reset | **reset: uncommitted work is destroyed** |

**Data-loss commands:** `git reset --hard`, `git restore`, `git checkout -- path`, `git clean -fdx`
(deletes untracked **and ignored** files, including `.env` and local databases), `git stash
drop`, `git push --force`. Before any of them, `git status` and consider a WIP commit, which
the reflog can always bring back.

**Removing a file from all history:** use git-filter-repo (the Git docs recommend it over
`git filter-branch`): `git filter-repo --invert-paths --path secrets.env`. This rewrites every
commit hash; every collaborator must re-clone or hard-reset, and open PRs break. Hosted
platforms may also need a support request to purge cached views.

## Bisect

`git bisect` finds the commit that introduced a bug by binary search; 1,000 commits take about
10 tests. Automate with `git bisect run ./test.sh`: exit 0 means good, 1 to 127 except 125
means bad, **125 means skip** (for commits that don't build), and 128 or more aborts. Use
`--first-parent` on merge-heavy histories to find the guilty merge. Always finish with `git
bisect reset`. Full method in `method-debugging.md`.

## Large files and big repositories

- **Don't commit build output, dependencies, databases, media dumps or secrets.** Put them in
  `.gitignore` before the first commit; once committed, they live in history forever unless
  rewritten.
- **Git LFS** (Large File Storage) stores large binaries outside the normal object store:
  `git lfs track "*.psd"` writes a rule to `.gitattributes`. Convert existing history with
  `git lfs migrate import --include="*.psd"` (rewrites history). Hosting providers meter LFS
  storage and bandwidth.
- **Faster clones of big repos:** partial clone (`git clone --filter=blob:none url` fetches file
  contents on demand), shallow clone (`--depth 1`, good for CI, bad for bisect and blame), and
  sparse checkout (`git sparse-checkout set apps/web libs/ui` to materialise only some folders).
- `git maintenance start` schedules background housekeeping (commit-graph, prefetch, repack)
  for large repos.

## Commit messages

```
Fix double charge when a webhook is retried

Square retries the payment webhook if we don't answer within 10 s.
The handler charged again on each retry. Store the event ID and skip
events already processed.

Refs: #412
```

- **Subject:** imperative mood ("Fix", "Add", not "Fixed", "Adds"), about 50 characters, at most
  around 72, no trailing period. Completes "If applied, this commit will...".
- **Blank line, then body:** why the change was needed and what it does differently. The diff
  shows how.
- **Trailers** at the end: `Refs:`, `Co-authored-by: Name <email>`, `Signed-off-by:`.
- **One logical change per commit.** Refactors separate from behaviour changes; formatting
  separate from both. Mass-formatting commits can be listed in a `.git-blame-ignore-revs` file
  and skipped by `git blame` via `git config blame.ignoreRevsFile .git-blame-ignore-revs`.
- Conventional Commits (`fix:`, `feat:`, `chore:`) is a convention, useful when tooling generates
  changelogs or version numbers from it; optional otherwise.

## Pull requests

- **Small.** A few hundred changed lines gets a real review; 2,000 gets a rubber stamp. Split
  refactor from behaviour change, or stack PRs.
- **Description:** what and why, how it was tested, screenshots for UI (both themes, phone and
  desktop if relevant), risks and rollback, migration notes.
- **Self-review first** in the PR view. You will find something.
- **Draft PRs** for early feedback on direction.
- **Keep the branch current** with `main` before merge; CI must run against the merged result
  (merge queues do this automatically).
- **Responding to review:** push fixup commits so reviewers see what changed; squash at merge.
  After a force push, reviewers can use `git range-diff`.
- Review method and checklist: `code-quality-review.md`.

## Hooks and shared configuration

- Hooks in `.git/hooks` are **not** cloned, so they aren't shared. Commit them to a folder and
  point Git at it with `git config core.hooksPath .githooks`, or use a hook manager (pre-commit,
  Husky, Lefthook).
- Client-side hooks can be skipped with `--no-verify`, so they're a convenience, not a gate. Real
  gates live in CI or the deploy script.
- `CODEOWNERS` (GitHub and GitLab) routes reviews by path.

## Monorepos

One repository holding several apps or packages (for example, API, web app, mobile app, shared
libraries).

- **For:** atomic changes across API and client, one version of shared code, one CI config.
- **Against:** slower clones and CI without care, noisier history, permissions are coarse.
- **Make it work:** run CI only for affected packages (path filters or a build tool's affected
  graph), sparse checkout for people who need one part, `CODEOWNERS` per directory, a workspace
  package manager (npm, pnpm or yarn workspaces; uv workspaces for Python).

## Windows, macOS and cross-platform traps

**Line endings.** Windows uses CRLF, Linux and macOS LF. A shell script committed with CRLF fails
in a Linux container with `/bin/bash^M: bad interpreter` or `$'\r': command not found`. Fix it
per repository with `.gitattributes`, which overrides each developer's settings:

```gitattributes
* text=auto eol=lf
*.sh  text eol=lf
*.bat text eol=crlf
*.ps1 text eol=crlf
*.png binary
```

After adding or changing it, renormalise once: `git add --renormalize .` and commit. Without a
`.gitattributes`, `core.autocrlf` (per user: `true` on Windows converts to CRLF on checkout) is
the fallback; the attributes file is more reliable because it travels with the repository.

**Case-insensitive file systems** (Windows and macOS defaults): renaming `Header.jsx` to
`header.jsx` may not register, and imports that work locally fail on case-sensitive Linux CI.
Rename with `git mv Header.jsx header.jsx` (or via a temporary name), and lint import paths.

**Long paths on Windows:** deep `node_modules` trees exceed the old 260-character limit;
`git config --system core.longpaths true` (and enabling long paths in Windows) fixes it.

**Cloud-synced folders** (OneDrive, Dropbox, iCloud) and Git don't mix: on-demand placeholder
files, sync conflicts and locked files corrupt the index or make Git see phantom changes. Keep
repositories outside synced folders, or mark the folder "always keep on this device".

**Executable bit:** Windows doesn't track it. Set it in Git explicitly:
`git update-index --chmod=+x deploy.sh`.

## Coming in Git 3.0

The Git project's BreakingChanges document lists changes planned for Git 3.0, with **no release
date set** as of the 2.55 documentation: new repositories will default to a branch named `main`,
to the SHA-256 object format, and to the "reftable" reference storage format, and Rust will
become a required build dependency. Set `init.defaultBranch` explicitly in scripts and CI
templates that create repositories so they don't change behaviour on upgrade, and check that
your hosting and tools support SHA-256 before opting a new repository into it.
