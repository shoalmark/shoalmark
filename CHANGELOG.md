# Changelog

What a repository takes on when it vendors again. Newest first; `--vendor` prints the sections that are new to it.

## Unreleased

### Added
- A top-level `owner_files` list reserves files and changes to the list for commits authored and committed by the Owner; a change of a file's mode is a change. Where signing is required, the SSH key must verify under an Owner principal in the default branch's in-force repository signers file. `--queue` reads a refused branch as `wait: TRIAGE.md changed unsigned`. Two limits: where the default branch's configuration cannot be read, the complete list is unknown, and the check refuses changes to files named by readable configurations on the walk or its parents; a commit already on the default branch falls outside the walk, so holding a direct push there takes branch protection on the forge.

## 0.20.3 — 2026-11-26

### Changed
- A commit the default branch already holds is judged by what that branch said when the commit landed there: the identities and keys in force immediately before it arrived on that branch. An answer given under an address that has since left `owner`, or signed with a key that has since left the signers file, still counts and still reads as the Owner's. An address or a key that arrives later counts for nothing that landed before it. A commit that is not on the default branch yet is judged by the state in force there, and so are the guard over the Owner's two sections and the Owner's signed commits. **An answer that counted only because its address or its key reached the default branch after it did is refused from this release: give it again with `--supersede`.**
- **On a shallow clone the gate is stricter than the released one: where an ask put under the Owner's identity is open, `--check` refuses there even on a checkout with nothing added.** Where a clone does not hold the default branch's history whole, who the Owner is and which keys verify cannot be read there, so nothing verifies: every open ask put under the Owner's identity is refused as this clone's own finding, and the summary says the ledger is sound; a commit of the branch's own under an address that `owner` marks `signed` is refused, a signed commit of the Owner's too; and so is every change to the Owner's two sections or their signers file. Each line names the way through: fetch the history whole. A branch whose fork point the clone does not hold is refused as before. With the whole history fetched, none of this applies.
- A change to `owner`, to the signers file or to who may answer takes effect when an identity of the state in force made it: by a verified signature where that identity is signed, and by its author where it is not. **A change that landed otherwise, such as a seat's merged commit or an unsigned commit where `owner` is signed, no longer changes who may answer, whom the guard over the Owner's two sections takes for the Owner, or which keys verify: the Owner makes it again in a signed commit of their own.** Where the default branch holds no key yet, the Owner's own signed commit that lists their first key, and leaves `owner` as it is, takes effect by the key it lists; it never replaces a key that is there. Deleting the signers file in the Owner's signed commit retires every key, and what was signed before still verifies. An answer filed under an identity that `owner` or `answerers` has since dropped still counts.
- A key that the signers file lists for two addresses verifies for each. Git names one address for a key, the first line that holds it, and the gate now reads the lines of the address a commit is under. So the Owner's address changes in two signed commits: the new address added to `owner` beside the old one and the keys listed under both, then the old address taken out of `owner` and the signers file. The signing page has the order, and says why the address to name is the forge's noreply address.
- The session registry reads a commit of the Owner's under an address that has since left `owner` as the Owner's, where it printed the address.
- A refusal or a page names an Owner identity as it always has where `owner` names that identity alone. Where `owner` names more than one, each is named by its place there: `the Owner's identity 1 of 2`, `the Owner's identity 2 of 2`. An identity that a state on the default branch named as the Owner, and that the state in force no longer names, is `a former Owner identity`; and where that branch's history, or a state on it, cannot be read here, any other identity is `an unrecognized identity`. Each label stands where the address stood: in the refusals of `--check` and of the commit hook, in the asks `--owner` sends back, in the ledger's lines in INDEX.md, and in the session registry of `--sessions` and the Board. An address the Owner takes out of `owner` is printed at no step of that change, and what is printed is chosen by what the configuration says, never by the address's form.
- The drift skills, find-drift and prune-drift, moved to their own repository, [shoalmark/skills](https://github.com/shoalmark/skills), and shoalmark/shoalmark no longer carries their plugin. Install them from there, pinned to its release tag: in Claude Code, `/plugin marketplace add shoalmark/skills@v1.0.0`, then `/plugin install shoalmark@shoalmark`; in Codex, `codex plugin marketplace add shoalmark/skills@v1.0.0`, then install shoalmark from the Plugins Directory. Installed as a plugin, Claude Code runs them as `/shoalmark:find-drift` and `/shoalmark:prune-drift`. If you installed the plugin from shoalmark 0.20.2, its marketplace is also named shoalmark: in Claude Code, the add command replaces it in place; in Codex, first remove it with `codex plugin marketplace remove shoalmark`, then add the marketplace.
- A project whose `shoalmark.toml` lies in a folder below the top of its git repository is judged as one at the top: every read of a tracker at a revision, and every list of changed paths, is taken from the project root, so the rights, the ask and answer rules, the Shipped rule and the records read the project's own files. A relative `gpg.ssh.allowedSignersFile` is read from the top of the working tree, where git reads it.
- A project's check skips a commit whose every path lies in another project below it, a folder whose `shoalmark.toml` is at that commit's parent, or at HEAD for the commit being made: that project's own check judges it. A commit with paths in both is judged by each. The commit that adds a folder's `shoalmark.toml` is therefore the enclosing project's: that project's check and hooks judge it, by its Owner and signers, and the new project's own check judges it too.
- A folder is another project only where its `shoalmark.toml` at the commit's parent, or at HEAD for the commit being made, is a regular file the tool accepts as a configuration, with its tracker folder there too, in the check and in the hooks alike. A one-line file, a folder or a symlink of that name, or a configuration the tool refuses, no longer takes the commits in that folder out of the enclosing project's check.
- A folder is another project only once the default branch holds its `shoalmark.toml` too, a regular file the tool accepts; where the default branch cannot be read, no folder is. A branch that creates a project is therefore the enclosing project's on every commit, in the check and in the hooks, until the new configuration lands: land it first, or build under the enclosing project's tracker until then. The new project's own check is unchanged.
- Every list of a commit's paths that the check and the hooks judge it by is taken without git's rename detection, as the guard's already was: a file moved from one project into another names the path it leaves and the path it takes, so each project judges the commit, and a move into a project below no longer takes the commit out of the enclosing project's check and hooks. At the top, a commit that moves a file from outside the tracker folder into it is therefore a build commit.
- The prefixes of `[ratio] records` and `[ratio] exclude` are written from the project root, as `--schema` and the refusal of a list that is no list now say. Below the top, a `records` entry that starts with the root's own folder is refused at configuration, in one line that names the entry as it should read.
- A commit that a ship log names is held against the records by its paths under the project root: below the top, a commit that changes nothing under the root but records is no commit behind the move.
- One `--install-hook` serves every project of a clone. The commit hooks judge the commit being made once for each project a staged path falls in, by each path's nearest folder up to the top whose `shoalmark.toml` HEAD holds, and by the top's project for a path in none; the pre-commit hook rebuilds a project's INDEX.md where the commit stages one of its trackers, its configuration or the tool. A hook runner's judging lines gain `--each-project`. Run `--install-hook` again to take it.
- In the commit hooks, each line a project below the top says starts with its folder from the top, as `teams/tool: refused: …`, a refused configuration's line among them, so a committer at the top reads which project said it and that its paths and commands are written from that folder. The paths `--print-written` names stay written from the top, where the hook stages them.
- A project below the top names the tool by its path from the project root where the tool lies elsewhere in the same working tree, as `python3 ../../tools/shoalmark/shoalmark.py` from `teams/tool/`, in every message and in its INDEX.md's header, and the hooks name it so for that project too: a run from the project, a run with `--root` and the commit's hook write the same INDEX.md. A tool outside the working tree is named by its absolute path, and a command `SHOALMARK_CMD` names is kept as written.
- A project below the top that keeps its own tool at the path `--install-hook` was run with, as `tools/shoalmark/shoalmark.py` under `teams/tool/` where the hooks were installed at the top with `python3 tools/shoalmark/shoalmark.py`, is named by its own tool in every INDEX.md the hooks write, as its own run names it, so its `--check` passes after each commit. Where the project's root holds no tool there, the hooks name the tool by its path from the project's root, as before.
- A team project's ship log may name a commit of its code repository as `<repository>@<commit>`, for a repository the project names in `[repositories]`. The gate takes that commit as the one behind the move without reading the other repository, and `--check` says in one line how many moves rest on such rows. A `<repository>@<commit>` whose repository `[repositories]` does not name counts as no commit.
- A code repository whose trackers live in another says so, and where, with `[trackers] elsewhere`. There `--check` says so in one line and passes, `--init`, `--new` and the board refuse in one line each, and `judged_before_build` is off.
- `[trackers] elsewhere` is in force only as the default branch's `shoalmark.toml` holds it, read as the Owner is, so a branch that adds it is judged by every rule; where the default branch cannot be read, it is not in force. A project that holds a tracker folder, or whose default branch does, is refused the table at configuration, in one line.
- A code repository counts only once the default branch's `shoalmark.toml` names it in `[repositories]`, read as the Owner is: a ship-log row naming `<repository>@<commit>` for a repository a branch adds counts as no commit until the branch lands, and where the default branch cannot be read none counts. Both tables are read from the default branch only where the branch's own configuration holds them too, so a branch that takes `[trackers] elsewhere` out is judged by every rule.
- Under Git, a tracker that an import commit adds already `Shipped` is frozen: the Shipped rule finds no move for it, at that commit or later, and reads neither its done items nor its ship log. The import commit carries the trailer `Tracker-import: <repository> <commit>`, naming the code repository and the commit its trackers come from. It counts only where it verifies as the Owner's own signed commit, by the check an answer's commit gets: an identity that `owner` marks `signed`, and a signature the default branch's signers file verifies. A later edit of a frozen tracker is judged as any change to a `Shipped` tracker is. A later commit where the tracker is `Shipped`, and at none of whose parents it is `Shipped`, is judged as any move is; a merge that takes it from a parent where it is `Shipped` moves nothing, whichever parent deleted or reopened it. A tracker the import changes, rather than adds, is judged as before. The same commit unsigned, or made by a seat, freezes nothing: each tracker it adds is refused as before, and the refusal says why. Nor does an import commit whose parent the clone cannot read, as in a shallow clone. `--check` says in one line how many trackers are frozen, with the short hash and trailer of each import commit that changes the project's own tracker folder, or that none is. The commit hook runs before a commit's trailer and signature exist, so it leaves a tracker the commit adds already `Shipped` to `--check`, and says so in one line: the import commit is made with the hooks on, and `--check` freezes its trackers or refuses each of them.
- Under Git, the Owner's own signed import commit, the one the frozen rule reads, a merge included, now attests every guarded line of each open tracker it adds, as it holds them: their history stays in the repository they come from. An ask such a tracker holds stays in the Owner's queue; an answer beside its ask id counts, with the import as its commit, where `answered-by:` names the import's author; its records under `## Asks` stand as written; the next ask id follows the numbers the imported file shows; and each rule that asks whether a line's setter held a right takes it as held. A line changed after the import is judged as any change is, on its own commit, and a later answer needs its own `Answers:` commit. The same commit unsigned, made by a seat, or without the trailer attests nothing, and a tracker it adds already `Shipped` or `Closed` is not attested. The commit hook runs before the commit's trailer and signature exist, so where `[rights]` takes from the Owner a right the import's lines need, the hook refuses the import, and `--check` accepts the commit once made. A squash or a rebase by anyone else, the forge's included, makes another commit, which attests nothing: land the import by a merge or a fast-forward. One the Owner signs again attests as the import where its message still ends with the trailer, as a rebase or a cherry-pick keeps it; a squash made with git's own message indents the import's message, so it attests nothing. An import whose parent this clone cannot read, as in a shallow clone, attests nothing, and neither does a first commit. Below the top, make the import on top of the project's first landing: one with a parent that predates it attests nothing, a merge included.

### The site
- A Skills page, in English and German, says what the drift skills do and need, how to install them pinned to a release tag, and how to use them. The setup pages, the README and the landing’s footer link to it.

## 0.20.2 — 2026-11-03

**Vendor the complete release, remove the retired theme files the board names, update any retired review labels, run `--install-hook` again on your default branch in every committing clone, then run `--check` once.**

### Security
- The undo line `--answer` prints when it refuses over uncommitted changes, and the `git log` command the gate suggests when a tracker moves to Shipped with no commit behind it, now quote every path the way the tool's other copied commands do, on POSIX shells and in PowerShell, so a pasted line runs exactly as printed.

### Changed
- Each new ask gets its own `ask-id`, numbered from `Q1` within its tracker and kept with its archived exchange. The board, `--owner`, `--standup` and `--answered` name it, and an answer commit names it in an `Answers:` trailer. Earlier asks and answers still read.
- An answer is committed on the branch the Owner stands on, signed where the repository requires it; the command creates no answer branch and pushes nothing. The answer counts once its commit reaches the default branch. The board, `--owner` and `--standup` no longer read answer branches, and `--queue` reads the Owner’s signed pull request as theirs to merge (R4).
- The stand-up prompt asks the session to check first that the Owner’s folder is not behind, take the agenda one item at a time, print each answer command for the Owner, gather blockers, and lay out the day’s path before acting on their go. It names the planner’s own worktree and adapts to Git with or without a forge or origin, Subversion, and a plain folder; the prompt stays English on every board.
- The board’s day gives a parent session a command to copy and resume in its first turn’s folder, where one local harness log identifies it. An ambiguous, unreadable or unusable log gives a reason instead; a session with no local log and a sub-session get no command. The board reads log names and the first turn’s folder, never the conversation, and keeps the command in its local page.
- Outside version control, the board’s read-at line names the folder, and its fold gives the full path and read time. Code words in the labels render as code, and long paths wrap.
- A review reads as one row on two lines: the verdict with its branch and reviewed commit, then the sessions. A branch or session not known says why, session ids stay together, and one help line explains how a verdict’s branch is found.
- A closed group folds its paragraph with its rows, including the newest pass under *triaged*.
- Today’s session rows show the seat’s icon in grey, without its background square; an unknown seat keeps an empty slot. Printing hides the icon and keeps the slot.
- The board’s counts wrap between groups, keeping each number with its words and its separator.
- The German board and pages say *du*, *die Rolle*, *die Runde*, *der Eigner*, *das Board*, *das Stand-up*, *die Frage*, *die Antwort*, *das Arbeitspaket*, *die Sichtung*, *die Session*, *das Review*, *der Reviewer*, *das Urteil*, *der Beleg*, *der Verlauf* and *der Abschluss*. Technical terms are *Branch*, *Trunk* and *Backlog*, with *Git-Plattform* and *Versionsverwaltung*; the legal pages keep their formal address.
- Tier 3’s signing instructions say *confirmation on the device*: a security key’s PIN and touch, or Touch ID. The signing step printed by `--answer` uses that wording too.
- The commit-message hook adds the seat’s trailers while preserving the rest of the message’s bytes, including bare links at the end and an ending without a newline.
- The hooks’ copy records the tool’s full commit; a copy installed from a working tree also records whether its files equal that commit. A vendored copy takes its source commit from its PIN.
- TortoiseSVN hook properties include their type and quote the script path. Installing again upgrades shoalmark’s earlier three-line and unquoted values; another hook’s property is left alone and named.
- The Subversion verification-limit notice appears once at the end of `--init` and `--check`, after any violations; it no longer appears in TortoiseSVN’s results or other modes. The board’s proof explanation states the same local limit.
- On Windows, TortoiseSVN hook output uses the system’s ANSI code page, including timeout output, replacing characters it cannot encode. Other modes keep UTF-8.
- The Claude plugin supplies `/find-drift`, which reports rules held only as prose, sources that disagree and obsolete text, ranked by what can become a check; it changes only its report and hash.
- The plugin’s `/prune-drift` uses a fresh drift report, records missing history before removing it, and proves Python changes are prose only. It keeps rules and external quirks, lists candidate checks, and leaves unresolved disagreements and protected edits for the person.

### Upgrade notes
- **Replace the vendored files whole.** Use `--vendor` from the complete tagged release or its unpacked release archive, taking the release’s files as they ship, including its own brand files beside the tool. Themes are gone: no theme is read or copied. Remove the old `themes/`, `theme.css`, `fonts/` and `wordmark.svg` files that the board names; set colours with `[palette]` in `shoalmark.toml`.
- **Never edit VERSION by hand.** The release supplies it with the rest of the vendored copy, and its bytes are pinned. Change the tool upstream and vendor again; do not relabel a copy to make it look upgraded.
- **Your project’s files stay yours.** Keep your own brand files, tests and `AGENTS.md`; this upgrade calls for no rewrite of your tests or agent contract. The repository’s brand belongs in its tracker folder’s `brand/`, apart from the release’s vendored brand. You may add this line to `AGENTS.md`: “Never edit a vendored shoalmark file in place; change it upstream and vendor again.”
- **Move retired review labels.** If your repository’s `labels.yaml` sets either old key, the next board build warns, one line for each:
  >   brand: repository's labels.yaml: reviews.branch.merged is no longer read — a verdict's branch is named alone, its word `reviews.branch`; the section's help line, `reviews.help`, says a merge may name it
  >
  >   brand: repository's labels.yaml: reviews.branch.unknown is no longer read — a branch not known is said alone, its word `reviews.branch.notknown`, and its reason follows the commit on the row

  Replace `reviews.branch.merged` with `reviews.branch` and, where you customise the explanation, `reviews.help`; replace `reviews.branch.unknown` with `reviews.branch.notknown`. The old keys are named and ignored; they alone do not fail `--check`. A warning names the organisation or person instead where that is the label file’s place.
- **Refresh every committing copy.** Run `--install-hook` again on your default branch in every committing Git clone so its hooks run the upgraded tool. On Subversion, run it again in the working copy and commit its property changes; the command-line `svn commit` runs no client hook, so run the tool before committing and `--check` afterwards.

### The site
- The landing’s tape-off ceremony is removed; the prompt door is lit immediately, and the golden coin stays.
- A second prompt door follows the coins in *insert coin* (`#start`), linked only when the build draws the prompt door. It copies the same prompt and opens the same dialog as the first.
- The second prompt door keeps its label clear of the slot on phones.
- The German *Why shoalmark?* page prints on one US Letter page, with smaller type and room for its longer labels.
- The landing and *Why shoalmark?* speak in the maker’s own voice; the why page carries the story as running text, its timeline, and a short account of what shoalmark is and is not.
- Fenced examples build as code blocks in English and German, with the copy button visible at rest.
- Setup’s first copied command has no placeholder to replace, in either language.
- Every page links to its language’s imprint and privacy notice, with English and German versions of each.
- The adoption notes pin v0.20.1, and the landing’s prompt is open. Their pin advances only after a release is published.

## 0.20.1 — 2026-10-23

**Upgrade, run `--install-hook` again in every committing clone (the refresh hooks come back), delete the brand files the board names as no longer read, then run `--check` once.** The board rebuilds itself again after a checkout, a merge or a rebase, and its reads of git run under fixed settings. The board has one look of its own. `--vendor` takes only a tagged, verified, complete release.

### Security
- The board's reads run git under fixed settings, whatever the repository's configuration names: no fsmonitor, no hooks and no signature program. Where a read compares the working tree, every filter driver the configuration names is left out. The digests' conflict preview runs only where no merge driver and no filter driver could change the merge; otherwise it is reported as not read. An act — `--answer`, `--done`, `--due`, `--revoke`, `--clear-ask`, `--vendor`, `--install-hook`, `--init` and `--session-trailer` — runs git under your own settings.
- `--check` and the plain run read the default branch from the clone's cached refs and ask origin nothing. The queue (`--queue`, and the end of `--owner` and `--standup`) still contacts origin for its pull requests and branches.
- `--vendor` takes only a tagged, verified, complete release (R17): `--partial` and `--allow-untagged` are removed. The verified source, the completeness checks and the pin stay.

### Changed
- `--install-hook` writes the three board refresh hooks again, beside the three commit hooks: `post-checkout`, `post-merge` and `post-rewrite`. After a checkout or switch, a merge (a fast-forward pull among them), or a rebase, they run `--html-only` from the hooks' copy. Each exits 0, with one line if the refresh failed or was stopped. A `git fetch` alone starts none of them. On Subversion, run `--html-only` after `svn update`, as before.
- The board has one look of its own: `monochrome`, in the system's monospace. No theme is read, no font ships, and the header shows the name. Its colours are `[palette]` in `shoalmark.toml`: `name = "shoalmark"` for the public pages' palette, or a few of its keys as `["#light", "#dark"]`. A palette below 4.5:1 for any text is refused in one line. `--vendor` copies no theme.
- The board follows its design guide. It has three colour meanings: teal for done, amber for a warning, coral for a failure. Its box has a band for each section, and rows line up. The header's search sits on one line, with its count in the toolbar. Light or dark is one switch. Each work row stacks on a phone, and the footer is the tool's running line alone.
- The board's read-at line says where and when it read in one line, with its limits in a fold. The day's stand-up and close-out each have their own heading and copy button.
- An answer is recorded by the Owner's own commit, made in their terminal and signed only where the default branch requires it. The board's second screen gives the command to copy, its steps, the result to expect, its check, and what to do if it fails.
- The board's run and a hook's run of the copy stop after 60 seconds, up from 35; `SHOALMARK_BOARD_SECONDS` gives them longer. A command you run yourself through the hooks' copy is not stopped.
- The German board says Board, not Tafel.
- `ADOPT.md` and `ADOPT.de.md` are the notes for an agent trying shoalmark in a project. The agent works in one throwaway folder from the release archive and ends with a report, and the Owner decides. `ADOPT.svn.md` and `ADOPT.svn.de.md` are new: their part for a Subversion working copy, with no pin. Step 13 ends with the feedback: the agent fills a short text from its report and takes out what a filing never includes. It shows the text, and opens the project's form only on the person's yes.
- The notes' pin line names the release, its archive's address and SHA-256, and the SHA-256 of its `shoalmark.py`. The pin follows the release's tag: this release's notes and its tag still pin v0.20.0. The first commit on main after v0.20.1 is published moves the pin to v0.20.1, with the published archive's SHA-256.
- The release archive holds only what `--vendor` accepts from it: the tool's files, the brand files beside it, the probe's five files and `RELEASE`. It holds no theme.

### Upgrade notes
- **The refresh hooks come back.** Run `--install-hook` again in every committing clone, to restore the hooks that v0.20.0 removed. A person's own hook is kept byte for byte, with the line that would add the refresh.
- **R17: partial and untagged vendoring.** An existing `--vendor … --partial` or `--allow-untagged` call now exits 2, writes nothing and says (for one flag):
  > --partial: R17 removed it — --vendor takes only a tagged, verified, complete release: run --vendor without it, from a clean clone at v0.20.1 or from that release's unpacked archive; nothing was written

  A copy vendored earlier through either flag still runs as pinned. The next `--vendor` and `--check` that meet it name it in one line; `--check` says, for example:
  > warning: this copy was vendored through --allow-untagged, from a working copy, untagged <commit> — R17 removed that flag: the copy runs as pinned; vendor again from a tagged, verified, complete release to replace it

  `--check` never fails on that line alone. Vendor again from a release tag, or from the release's unpacked archive, to replace the copy.
- **R10: the board's look.** A brand place's `theme.css`, `fonts/` and `wordmark.svg`, and the `themes/` an older copy shipped, are no longer read. Every board build and `--brand` name each one, file by file, with what replaces it:
  > brand: tools/shoalmark/brand/themes/ is no longer read — no theme is copied: the board's colours are `[palette]` in shoalmark.toml, by name — monochrome or shoalmark

  The board shows the same in one line. `--check` never fails on them; delete them, and set `[palette]` where you want other colours. `--from THEME` is refused in one line, with what replaces it.
- **The default branch, read from the clone.** Where a clone has no `origin/HEAD` and its cached `origin/main` and `origin/master` name different commits, `--check` and the plain run refuse in one line:
  > the default branch cannot be told — this clone has no `origin/HEAD`, and its cached `origin/main` and `origin/master` name different commits: run `git remote set-head origin --auto` yourself, which asks origin, then run again

### The site
- The landing and *How it works*, in English and German, take their figures from the repository when the site is built. The probe's button stays taped over until the release that opens it. `https://shoalmark.tools/feedback` leads to the one feedback form.
- The site is also deployed to Cloudflare, on the Owner's word.
- The pitch page in more color.

## 0.20.0 — 2026-10-21

**Upgrade, run `--install-hook` again on your default branch in every committing clone, remove retired configuration and schedules as below, then run `--check` once.** Subversion runs without git, and the release archive supplies the tool without a Git source checkout.

### Added
- The release supplies `shoalmark-0.20.0.zip` and its `.sha256`. The archive contains the tool, its probe files and a `RELEASE` manifest. An unpacked archive can be the source of `--vendor`: its complete inventory and exact bytes are checked before copying. The manifest proves completeness, not origin; verify the archive's SHA-256 against a pin obtained from a source you trust.
- `--standup DIR [DIR …]` reads one agenda across the repositories you name, grouping their asks and owed acts. It writes nothing and runs no repository's tool, deriver, hooks, forge queue or configured program. A folder it cannot read is named and counted in nothing; the view names the checks it does not make.
- The board's box of what waits for the Owner offers a stand-up prompt and a close-out prompt to copy. Each is filled with the repository's checked values.

### Changed
- Subversion working copies run without git installed, using svn's command-line tools for history. The tool says once what the local run cannot verify: commit signatures and server-authenticated authors. SVN supplies no cryptographic commit signature; without a server's login there is no verified author. Protected Subversion acceptance remains held.
- The board says what it read and when it was built, with the command to rebuild it. After a checkout, pull or update, run `--html-only`; committed answers and acts still rebuild it immediately.
- `INDEX.md` has no generated date or tracker counts in its header, reducing merge conflicts. Rows and deterministic content checks stay; an older dated, counted header alone does not fail `--check`. Adjacent tracker rows can still conflict.
- Under each STALE line, `--check` shows the difference between the file and what the tool would write: at most 40 lines, with invisible characters marked.

### Upgrade notes
- **R15 — the filing freeze.** If `shoalmark.toml` still sets `freeze_at`, the next `--new` or `--check` says:
  > shoalmark.toml: `freeze_at` is not read — R15, the Owner's ruling of 12 October, removed the filing freeze, so every filing is written; looking before filing (`--new` prints the closest trackers first, `--related`) and the ranking (`rank:`, `--triage`, `--next`) stay. Delete the line

  Delete that key and its comment; `freeze_tag` is retired too and is named if present. Neither key is read or refused, whatever its value, and a leftover alone does not fail `--check`. Looking before filing and the ranking replace the freeze.
- **R13 — the counting view.** An existing `--ratio` call now exits 2 and says:
  > --ratio: R13, the Owner's ruling of 12 October, removed it — no counting view replaces it until the receipts ship

  Remove that call and its `--since` and `--until` arguments; those flags are each named too. The `[ratio]` table's `records` stays read when a tracker moves to `Shipped`. Its `exclude` stays as written but has no counting reader, and `--check` names it when set.
- **R11 — global board-refresh hooks.** Earlier installations have `post-checkout`, `post-merge` and sometimes `post-rewrite` hooks. Run `--install-hook` again: it removes each unchanged hook shoalmark wrote, naming it. For `post-checkout` the tool's line is (with `{path}` the resolved hook path and `{CMD}` the tool invocation):
  > removed {path} — an earlier shoalmark wrote it to rebuild the board after every checkout; no hook does now: `{CMD} --html-only` rebuilds it, and each act rebuilds it right after itself

  The merge and rewrite hooks get the same line with their event. A changed hook or a person's own is kept and named; remove the old refresh from a changed hook yourself where wanted. The explicit refresh `--html-only`, the commit's tracker refresh and each act's immediate rebuild stay.
- **R9 — invitation and notification channels.** `--invite`, `--notify` and `--standup FILE.ics` are removed, each named with exit 2. For an existing `--notify` call the next run says:
  > --notify: removed by R9 — no notice is posted and nothing is remembered; `--standup` and `--owner` list each act owed with its time, and so does the board

  The next `--standup` or `--owner` that sees their old files prints this heading, then names each leftover and what to do:
  > LEFT BY INVITES AND NOTIFICATIONS, which R9 removed — `--standup` and `--owner` list each act owed with its time, and so does the board. The tool reads, runs and removes none of these; each is yours to remove:

  Remove the old calendar files and imported events, `notified.json`, the cron entry and its log, or the launchd agent and its log as applicable. The tool never removes them; calendar files outside the repository and schedules with other names are not found automatically. Owed acts, `due:`, `done:` and their history stay. Use `--standup`, `--owner` or the board in place of those channels.

## 0.19.4 — 2026-10-13

**0.19.4 is a security release: upgrade, run `--install-hook` again on your default branch, then `--check` once.** Committed tracker text has one line-ending normalisation, and the configured Owner's commits are judged under the Owner's signing rules.

### Security (GHSA-xh54-c5jg-j4fp)
- Committed tracker text is read with one line-ending normalisation for Git and Subversion, so every rule reads a tracker the same way whatever its line endings.
- Comparisons, the signers file and physical-line attribution keep the raw bytes.

### Changed
- The configured Owner's own commits pass the session, judged-before-build and filing-freeze rules before signing.
- `--check` asks every Owner-authored commit in a branch's own range for the Owner's verified signature.
- A commit GitHub made in the Owner's name inside a pull request is refused, with one line saying why and how to redo it: make the commit in the Owner's checkout, sign it with the Owner's SSH key, and merge main locally.

## 0.19.3 — 2026-10-10

**0.19.3 is a security release: upgrade, run `--install-hook` again on your default branch, then `--check` once.** The board's refresh fetches nothing and starts no program a configuration names but its SSH signature check. `--notify` hands a notice's text over as data on macOS and Linux; on Windows, in this release, it prints the notice instead of posting it.

### Security (GHSA-phwg-xghr-hfvg, GHSA-xfv6-2vf2-fm94)
- **GHSA-phwg-xghr-hfvg, the board's refresh:**
  - The board's git reads run with fixed settings: no fetch, no program a configuration names but the SSH signature check, no fsmonitor, no textconv, and text read as text on its six history reads.
  - The four pathspec variables are dropped for every git the tool starts.
  - Every read that lists what a commit or a pending change touches lists submodule pointers too, so a record, a review addendum and the gate see every change.
- **GHSA-xfv6-2vf2-fm94, `--notify`:**
  - On macOS the notice's code is fixed, and its title and body travel as data, a NUL replaced; Linux passes them after `--` as before.
  - One notice that cannot be posted never stops the others, and the run exits 1.
  - On Windows it prints each notice and starts no program.

### Hardening
- The board records what it was built from — the tracker folder, the configuration and the answer branches it reads — in `view/built.json`, and `--owner` and `--standup` say in one line when any of them has changed since.
- The deriver's texts say when a deriver runs: on each run of the tool itself that reads the trackers, TortoiseSVN's commit hooks included; never in the copy git's hooks run, or in the board's run.
- The classification of every program the tool starts reads the notice's code as the fixed code it is.

## 0.19.2 — 2026-10-09

**0.19.2 fixes the board's refresh, which 0.19.1 stopped in some repositories: upgrade, run `--install-hook` again on your default branch, then `--check` once.** The hooks run the copy of the tool kept in the git directory, so the fix reaches the board's refresh only once `--install-hook` has copied it there.

### Fixes
- **The board's refresh.** `--html-only` — the run the checkout, merge and rewrite hooks start, and the rebuild right after an answer — no longer stops on `git ls-tree` where an unmerged answer branch on origin sets an answer and the signers file lies in the working tree. `git ls-tree` is on the read-only git the board's refresh may start.

### Hardening
- Every git command the tool can start is classified from its own source: read-only git the board's refresh may start, or a command it never starts, with the reason. The board's refresh runs end to end in CI on Ubuntu, macOS and Windows: real merges, checkouts and rebases fire the real hooks on git, and on Subversion the board's run follows `svn update` and `svn switch`.

## 0.19.1 — 2026-10-08

**0.19.1 is a security release: upgrade, then run `--check` once.** The gate judges every commit of a branch as the tracker reads it, guards the Owner's two sections where a configuration cannot be read, and judges the tracker folder before any write.

### Security (GHSA-mrq5-vp9f-92r8)
- **Merges (A1).** A merge is judged by every commit it brings, and every merge it brings, nested at any depth, is judged by what that merge changes itself. Each is read against each of its parents, under that merge's own author and signature, for the rights, the Shipped rule and the sessions. A merge's own change is judged under the merger, and an answer or a `next: owner` it sets in its own change is refused: set it in a commit of its own. *On upgrade:* a seat's merge nested in another carries its `Session:` trailer, like any other commit of the seat's.
- **The rights gate reads the line the tracker keeps (A2).**
  - Each line a right is judged on is the one the tracker reads, on git and on Subversion.
  - A front matter that repeats a key a right is judged on, or spells one other than in lower case, is refused in one line, naming the way through: one lower-case `key:` line. The keys are `status`, `next`, `answer`, `answered`, `answered-by`, `considered`, `kind-of-problem`, `tier`, `rank` and `triaged`. Every other key may repeat or carry capitals.
  - A guarded line that version control names no commit for is refused.
  - On git, a line not yet committed is judged only in the run that makes its commit, as the author git is about to write.
  - On Subversion, a line not yet committed is refused before the commit in every run. Once it is committed, it is judged under the author Subversion's blame names.
  - *On upgrade:* the first `--check` flags any tracker carrying such a front matter. A person who holds the right corrects it.
  - On a clean tree, `--check` judges every commit on the branch since the default branch, not only the newest, for the rights, the Shipped rule and the sessions, at a fixed number of git calls however long the branch. On a tree with uncommitted edits it says in one line that it judged them against HEAD, not the branch's commits. The commit hooks never walk the branch. *On upgrade:* a branch carrying an older commit the rules refuse is refused until it is fixed. Fetch before the first `--check`: where no default branch is known, only the newest commit is judged, and `--check` says so in one line.
- **The default branch (A2).**
  - git is handed the default branch by its full ref (`refs/remotes/origin/<name>`), never a short name a tag or a branch could shadow, in every run that reads it: the branch's commits, the guard, the Owner, the signers file, `--answer`, `--queue`, FM-033 and the verdicts.
  - Where `origin/HEAD` is not set and `origin/main` or `origin/master` is, the default branch's name is read from origin. A walk of the branch's commits that git cannot make is refused in one line.
  - *On upgrade:* a clone without `origin/HEAD` that holds `origin/main` or `origin/master` and cannot reach origin when `--check` runs is refused in one line naming the command: `git remote set-head origin <the default branch>`. In CI this concerns private repositories whose checkout keeps no credentials (`persist-credentials: false`), on a push to the default branch or with `fetch-depth: 0`. A clone made with `git clone` has `origin/HEAD` and is not affected.
- **Subversion (A2).**
  - A tracker not yet committed, read from Subversion's own record (added, replaced, copied, or not yet in version control), carries no protected state: an answer, `next: owner`, a status that is not open, or a triage key. It is refused in one line before the commit, in `--check`, the default run and the TortoiseSVN pre-commit run.
  - Once committed, a copied answer, `next: owner`, status or triage key other than `considered:` passes only where both its copier and its own author, read through the copy, hold its right; a `considered:` set at the filing stays the filing's, and one changed after the filing is judged under its own author, read through the copy. Where the revision that put a tracker on this line merged anything, each guarded line older than that revision is refused, in one line, until a person who holds the right changes it in a commit of their own after the merge.
  - Each line's author is read through the merges that brought it (`svn blame -g`); where that cannot be read, the line is refused.
  - *On upgrade (Subversion):* a tracker that a merge brought onto a line with a guarded line already set is refused until a person who holds the right changes that line in a commit of their own.
  - *On upgrade (Subversion):* a person who holds a right commits a protected edit with `svn commit` on the command line, which runs no hook; `--check` after the commit is what judges it, under the author Subversion's blame names.
- **The Owner's two sections during an upgrade (A3).**
  - Where the default branch's configuration cannot be read, or holds something other than a file at that path, every change to a `TRIAGE.md`, the configuration or a signers file is refused in one line. `--queue` shows such a branch as waiting. A configuration that cannot be read is never read as the defaults.
  - *On upgrade:* a branch that mends its own unreadable `shoalmark.toml` is refused; the Owner's signed commit is the way through.
- **The Owner's two sections: the folder the tool reads, and the signers file (A3).**
  - The guard watches the tracker folder the tool reads, through one function, and compares its watched paths case- and Unicode-folded on every system.
  - A `tracker_dir` containing a backslash is refused on every system: write the folder with `/`.
  - The working tree that holds the configured signers file is found by the file system's own identity, in any case or spelling, and the default branch's copy is read. A signers file in another git working tree verifies nothing.
  - A configured signers path that passes, as it is written, through a symlink inside a git working tree verifies nothing.
  - *On upgrade:* a `tracker_dir` with a backslash is refused until it uses `/`. A branch whose tree holds a path that folds onto the tracker's `TRIAGE.md`, configuration or signers file is refused. A signers file must be a regular file, in this repository's checkout or outside every git working tree, named by a path that passes through no symlink inside a git working tree: one kept inside another git working tree, such as a home folder kept as a git repository, or named through a link in one, verifies nothing.
- **The tracker folder (A6).**
  - Every command judges the tracker folder before it writes. `--init` refuses, in one line and before any write, a tracker folder that lies outside the repository, resolves outside it, is reached through a symlink, or lies inside the git directory.
  - The write rule and the tracker folder find the git directory as the file system finds it, in any case or Unicode normalization.
  - `tracker_dir` is a folder written relative to the repository; one that any system reads as absolute or drive-qualified is refused.

### Hardening
- **`--install-hook` (A4).**
  - It judges git's configuration in every worktree, removed ones included, and refuses in one line where a worktree's configuration cannot be read.
  - It compares paths as the file system does: case and Unicode normalization, where the file system ignores them.
  - *On upgrade:* a worktree whose configuration cannot be read, or whose folder is gone with settings pointing into a working tree, is refused until it is fixed or pruned (`git worktree prune`).

### Fixes
- **`--init` (B1).**
  - It judges every file it may write before it writes the first: the configuration, TRIAGE.md, AGENTS.md, CLAUDE.md and .gitignore. A refusal leaves the tree as it was.
  - It writes the folder's name as a string the configuration reads back. A name the configuration cannot carry is refused in one line naming it, exit 4.
- **The board's days (the date fix).** The board's page counts days by local calendar date, as `--owner` and `--standup` do. An ask's age, the fresh badge and a verdict's stale mark agree with them at every hour, across daylight-saving changes.

## 0.19.0 — 2026-10-02

**shoalmark 0.19.0 is the first public beta: the gate refuses a *done* without a commit behind it, the first screen speaks to
the person who owns the repository, and a new English note, `ADOPT.md`, goes to their agents** (FM-005, FM-006, FM-024 — with
FM-040, FM-041 and FM-032).

- **What a stranger meets first (FM-006) — pages and wording, no product growth.** The Owner's ruling of 2026-09-30, its A amended on 2026-10-01,
  filed in FM-006: the landing leads with *The agents keep the work; the person keeps the word.* and one action, *Hand your agents the note* — the new
  English note, `ADOPT.md`; the German start page leads the same way, with a title and a description of its own; one description serves every other
  page, and every page carries a link preview; the tagline, *Get a better-performing human Owner.*, stands where agents read — the README, `llms.txt`
  and the English note, and the German note opens with *Euer Owner bremst. Tunen statt tauschen.*; the fleet has a section on the landing; the seats
  page says the Owner is not a seat; the last gendered pronouns on current pages are gone, quoted records aside.
- **The Owner is configured outside `[seats]` (FM-024).** A top-level `owner = "you@example.org signed"`, before any table, names the Owner,
  who is not a seat and holds all four rights; `[seats] owner` still reads, as its old spelling. *On upgrade:* both present and different, or an
  `owner` key inside any other table (a list of rights under `[rights]` aside), is refused at configuration in one line (exit 1); a top-level
  `owner` that older tools ignored now names the Owner — and where there is no `[seats]`, it turns the seats gate on and `answerers` is no longer
  read. A tool older than this one ignores the top-level line: there the Owner is nobody — their answers are refused, and the TRIAGE.md guard of a
  branch that runs it reads no Owner on a default branch that names them only at the top. While any copy older than this one reads the
  repository, keep `[seats] owner` beside the new line, the same: this version reads the two once — this repository does, until the branches open at the
  merge have merged main. The refusal that lists the seats names the Owner apart; `--schema`, the README and the setup pages say so.
  *The switch:* this repository's `[seats]` keys are `planner` and `builder`, and each seat's GitHub App bot address stands beside its old one; `gtm`, a
  seat of its own until now, is an address of `go-to-market`. A session begun under a seat's former name — `<id>/implementer-<n>`, `<id>/gtm-<n>`, or any
  `<name>@seat` address the seat lists — still reads as the seat's, so history and the branches in flight keep resolving;
  a label that is another seat's own name, or that two seats claim, passes for none.

- **A move to `Shipped` names its commit, and the board stops counting `Closed` as done (FM-005).** The Owner's ruling of 2026-09-30: the gate
  refuses a change that moves a tracker to `Shipped` unless its ship log names a commit — a git hash, or `r<N>` on Subversion — that is in
  that change's history and changes a path outside the records (`[ratio] records`, else the tracker directory); every author, the Owner
  included, with or without `[seats]`; `Closed` is not judged; on Subversion the change is the uncommitted one, else the newest revision, read from the server — where it cannot be read, the gate refuses and says why.
  *On upgrade:* a story reads *3 chapters: 1 shipped · 1 closed · 1 open*, and the board's last section and INDEX.md's Board value are `ended`,
  not `done` — a `labels.yaml` renames `story.done` to `story.shipped` and `story.closed`, `section.done` to `section.ended`, `desc.done` to `desc.ended`.
- **The pre-commit run judges the commit being made, every file name as it is (FM-005's review).** `git commit -a` and `git commit <path>`
  hand the hook an index of their own, and the gate read `.git/index` and the working tree, so the rights and the `Shipped` rule judged such a
  commit only in `--check`; a tracker whose file name git quotes (a non-ASCII byte, a `"`) was read by neither. Both are judged at commit time
  now. *On upgrade:* a `close`, `answer` or `triage` made that way is refused by the hook, where only `--check` refused it; run `--install-hook`
  again so the hook also runs the gate for a name git quotes.
- **The board's link (FM-006).** The default run and `--html-only` print one line, `board: file:///…/index.html`, where the board was written; `--print-written` prints none.
- Every hook `--install-hook` writes runs a copy of the tool kept in the git directory, which runs nothing a branch brings, no deriver included, and `--install-hook` refuses a hooks folder inside the working tree; run `--install-hook` on your default branch again after upgrading.
- Security, from a private report: a signed identity configured by name, or a signer whose identity merely contained the address, could let another trusted signer's commit count as that identity's. A signed identity is now an email address only, matched exactly against the SSH signer; the signature must be SSH, read from the commit itself, and good under the default branch's signers file. *On upgrade:* a `signed` identity that is not an email — under `owner`, `[seats]` or `answerers` — is refused when the configuration is read, exit 1, in one line: write the email the signers file names for the key (for `answerers`, as `owner = "<email> signed"`). A GPG or X.509 signature on a signed line is refused with `sign with SSH; GPG returns with a fingerprint binding`. This fix has no advisory of its own; this line is its record.
- Security, from a private report: the board did not escape everything a tracker brings for the place it lands, and it rendered a tracker's links and images of any kind. Everything it renders from a tracker or the configuration is now escaped for its place, and a link or an image is http(s), mailto or relative; a page the board's run writes loads no board file git tracks. *On upgrade:* a `blob` that is not an http(s) URL makes no forge link, and the run says so.
- Security, from a private report: every run reads and writes a file of the tree — a tracker, the configuration, a theme, the board — only as a regular file inside the repository, never through a symlink (the running tool's own files aside); a destination a person names (`--vendor`, `--brand`, `--standup FILE.ics`) is judged where it resolves; a vendored copy's PIN is read only for the copy's own files, and `--triage` runs no git in a submodule path outside the repository. *On upgrade:* such a file that is a symlink, or not a regular file, is refused in one line, exit 4, and the board's refresh leaves it and names it; put the file itself there. `--install-hook` refuses, writing nothing, where git reads a setting, or an include's target, from a file inside a working tree.

- **They/them/their for the Owner and any person; seat names English only (FM-006) — rewording, not product growth.**
  The Owner's rulings of 2026-09-30: a person — the Owner, a reader, an adopter — is *they*, a seat and the tool stay *it*,
  and AGENTS.md says so in one sentence so nobody "fixes" a seat's text. README, AGENTS.md, `docs/` (English and German,
  where the German keeps the English seat names and "Sie") and the tool's printed text are reworded; quotes of the Owner
  and every shipped record stay as they were. The seats are Planner and Builder in prose and in `[seats]`:
  `planner` and `builder`, with their bot identities (the switch, in the FM-024 bullet on the Owner).

- **Fork pull requests wait for the Owner's reading (FM-006).** `--queue` reads GitHub's fork flag and says
  *wait: from a fork, read it yourself*. A fork's self-declared READY cannot recommend its merge, promote another
  pull request or tell the Owner to close work carried into that fork. Nor can a fork's base hide another pull
  request's verdict: a same-repository pull request reads as it would with no fork open.
- **A ranked open tracker sits in `progress`, whatever its status (FM-041).** `board()` placed by status alone, so a
  ranked `Proposed` tracker fell into the backlog while the section's caption reads *kept by triage — by rank, then
  tier*. Now open work with a rank — `In Progress` or `Proposed`, the two a rank may stand on — is `progress`, ordered by
  rank then tier; the open unranked stays `backlog`; a raise or a judgement owed keeps `triage`; `done` is unchanged.
  INDEX.md and the dashboard share the one definition, so both move together on the next `--html-only` / commit.
- **A seat has several identities (FM-024).** A `[seats]` value is a string as ever, or a list of them —
  `planner = ["planner@seat", "12345+shoalmark-planner[bot]@users.noreply.github.com"]` — and every identity in it is
  that seat: `seat_of`, the answer, ask and rights gates and the session rule match any of them, `signed` is read per identity,
  and an identity listed under two seats, or twice under one, is refused at configuration in one line (exit 1, as every configuration refusal). A seat can change the
  address it commits under while history and the branches in flight keep resolving; the README's *Seat icons on the forge*
  says how a seat's GitHub App shows its icon. A `]` inside a quoted list item now reads (the bot's `[bot]`). With a string
  value nothing else changes: `--check` and `--owner` on this repository print the same bytes, exit codes included, as the tool
  before it. *On upgrade:* a `[seats]` that names one identity under two seats — `owner = "you@example.org"` beside
  `implementer = "you@example.org"` — read as the first seat's before; now every command, and a commit through the installed
  hook, stops at it until it is listed once. Here `[seats]` gains `research` (`research@seat` and `datascientist@seat`), `go-to-market` (`go-to-market@seat`), `designer`
  and `auditor`, and the switch (the Owner bullet) renames its keys and adds the bot addresses; a session id for `go-to-market` reads
  `<id>/go-to-market-<n>`, and `--schema` lists the form.
- **The seats are `planner` and `builder` (FM-024).** The built-in rights belong to `owner`, `planner` (ask, close, triage),
  `reviewer` (triage) and `builder` (none). `principal` and `implementer` stay as their old spellings and hold exactly what they
  held, so a repository's `[seats]` keeps working unchanged; nothing about a commit, a trailer or an address changes. One exception:
  a repository whose `[seats]` already has a `planner` of its own, without a `[rights]` line, gains ask, close and triage for it;
  `[rights] planner = []` keeps it as it was.
- **The sessions strip groups by parent** (FM-024; the Owner's word of 2026-09-30 10:40:31, normalised: *FM-024's build and
  FM-041 ride v0.19.0*; the Auditor's briefs of 2026-09-28 and 2026-09-30, through them). One line per parent session with a
  commit in the last day — `a9f3c2d1 principal (principal-a9) · implementer 1–6 · reviewer 1–5, 7` — under the
  header *sessions · 3 in the last day (28 with their sub-sessions)*; a run of three or more numbers is `a–b`. A line
  opens on each member's worktree, model and effort, `—` where its commits carried none. A parent that made no commit of
  its own still has its line, derived from its sub-sessions' ids `<parent>/<seat>-<n>`. `--owner`, the digest, groups the
  same way: a header with the two counts, then one line per parent. Read from the commits' trailers, never from a
  transcript. *On upgrade:* the label `sessions.recent` gains `{1}` (the count with sub-sessions) — a `labels.yaml` that
  sets it without `{1}` shows the parents only; `examples/de/labels.yaml` carries the German.
- **`Model:` and `Effort:` from the harness's own log, by its id** (FM-024). A third per-worktree setting beside
  `user.email` and `seat.session`: `git config --worktree seat.harness <id>` — the id the harness gave the seat, written
  by whoever spawns it: Claude Code's session id or a sub-agent's agent id, Codex's thread id (`CODEX_THREAD_ID` where
  the setting is unset). **`--whoami`** opens the one log file whose *name* carries the id (`~/.claude/projects/*/<id>.jsonl`,
  `…/<session>/subagents/agent-<id>.jsonl`, `~/.codex/sessions/…/rollout-*-<id>.jsonl`) and prints
  `From: <session> <seat> (<worktree>) · <model> · <effort>`; the prepare-commit-msg hook appends `Model:` and `Effort:` beside
  `Session:` and `Worktree:`, each left alone where the message has it. Never matched by the transcript's `cwd` — that
  is the directory the session was launched in on every turn, sub-agents included (measured 2026-09-30). Only top-level
  fields of the newest turn that has them are read (`message.model` and `perTurnEffort`; `turn_context`'s `model` and
  `effort`), never a message or a tool's result, and only a one-word value is taken, so a transcript cannot add a trailer.
  Two files for one id: `--whoami` refuses (exit 2, both paths named); the hook writes neither trailer and the commit
  goes on. `--schema` lists the three worktree settings. The status line (`--statusline`) is not in this release.
- **The addressing rule ships with the contract** (FM-024, their answer of 2026-09-28: the rule with `--whoami`; the Owner's
  ruling filed in FM-024, *A report opens with From:*). A seat's report opens with its identity as the tool prints it,
  `From: <session> <seat> (<worktree>)` — `--whoami` prints it, with the model and effort the harness's log names; a message
  a person carries between sessions names its target with `To:` and the same identity. Item 9 of the contract `--init`
  writes between its markers — run `--init` again to take it.
- **The board's verdict reader reads the history once (FM-040).** `verdict_reports` asked git about four times per
  verdict — 728 subprocesses and 37 s for one `--html-only` on this repository, which every commit, merge and checkout
  paid through the hooks. It now resolves the reviewed shas in one `git cat-file --batch-check`, reads their history in
  one `git log`, and answers *is X an ancestor*, the ancestry path, the range and the trailers in memory (`History`);
  `--html-only` takes about 1 s. The board's reviews line and `--check`'s sessions report are byte for byte what they were
  — compared old tool against new on this repository and on the parent project's.
- **`--ratio`: the records-to-product ratio, per Berlin day of the merge (FM-032, the Owner's word of 2026-09-30).** For
  the merge commits on the default branch's first-parent line it counts the lines added and deleted in records
  (`[ratio] records` in `shoalmark.toml`) and in product (every other path, `[ratio] exclude` aside) — apart, never
  netted — reports the ratio per day, the window's total and the rolling seven-day sums, and says `no finite ratio` where
  no product was added. A submodule pointer is no line, a binary file 0 lines. A repository without `[ratio]` is told so
  (exit 2); `records` defaults to the tracker directory (`tracker_dir`), a `records` or `exclude` that is no list is refused in
  one line (exit 2), and the merges are read from the default branch as `origin/HEAD` names it. The rule is filed on its own page,
  `work-tracker/evidence/FM-032/records-to-product-ratio.md`, and the command is
  its reference.
- **A check output that regenerates is kept as its summary (FM-032, the Owner's ruling of 2026-09-30):** the start page's
  `checks.json`, `checks-r3-before.json` and `facts.json` and slice A's `checks.json` are replaced, in their READMEs, by the command,
  the tested commit, the environment, the counts and failing ids, the deleted file's sha256 and the commit that holds it, and a
  machine-readable block; an output that does not regenerate from git by a committed command stays, and so does one that is not larger than its summary and its
  check together. `test_shoalmark.py` proves
  the regeneration: `facts.mjs` on every run where Node and the history are here, the browser checks (rebuilt sites, `checks.mjs`,
  the READMEs' thresholds) behind `SHOALMARK_REGENERATE=1` where Chrome and `uvx` are; every skip prints its reason.
- **Publication disclosure and fonts (FM-006):** the site serves its fonts locally, checks their
  destinations before upload, and states the project’s last recorded signing tier in English and German.
- **Agent contract links (FM-006):** house rules and licence links resolve to the public repository;
  the site check validates local and repository-file destinations in the rendered contract.
- **Commits give quick, visible feedback (FM-006):** commits run shoalmark's own hooks from the copy of the tool in
  the git directory: the session, tracker and judgement gates. Before committing Python, run `python3 -m py_compile`
  on the changed files and `python3 -u test_core.py`. Both full suites run in the required GitHub matrix for non-draft
  PRs, on release tags, and when dispatched by hand.
- **Public contribution checks (FM-006):** every non-draft PR revision runs CI. Documentation builds
  pin Zensical and verify published entry points, contract inclusion and migration URLs before upload.
  Security reporting, contribution guidance, issue templates and dependency update configuration are provided.
- **The public home is `shoalmark/shoalmark` (FM-006).** Documentation, installation links and the
  board footer use the organization repository. Signing help opens the new Pages site at
  `signing.html` (German: `de/signing.html`), matching the site’s generated filenames.

## 0.18.6 — 2026-09-28

- **An act that is a promise reads as what he promised, the question below it** (FM-030; the Owner's word in chat of
  2026-09-27 13:38:30, with a screenshot taken 13:35:40 on pressing *done* for FM-024, spelling normalised: *for a
  user here the confusion might come from* [the question] *because this repeats the question*). The *done* dialog
  showed the ask's question — *who verifies 0.18.3 — a cold Reviewer session you start, this session's own sub-agent,
  or nobody …?* — so *where is the result?* pointed at three options, not at the one he took. The board's acts list,
  the *done* and *reschedule* dialogs, `--owner`, `--standup`, `--notify`'s notice and `--invite`'s SUMMARY,
  DESCRIPTION and alarm now lead with the promise — the text his accepted answer carries, the option he took or his
  change, else the proposal a bare `accepted` took — with the question it answered below it, smaller, as context; the
  *done* hint asks for *the path to the result of this promise, or where it is*. A `due:` beside a question he has not
  answered keeps its own line, and the question stays on his queue (the pass's R1 on `52cfcc7`). INDEX.md's Act column
  reads the promise, its Promised column the answer as signed. Labels: `acts.promised` is `promised {0}`; new
  `acts.asked` and `act.done.hint.promise`; `act.done.hint` reworded — German in `examples/de/labels.yaml`. *On
  upgrade:* a `labels.yaml` that sets `acts.promised` with `{1}` prints the signed answer after the promise; drop the
  `{1}`.
- **An accepted action answer that names its hour seeds `due:`** (FM-030; the E0 counter's row 20: a consumer's
  promise *accepted - Sat 09-26 09:00 CEST*, answered the day before, showed *no date yet* for 5 h 24 min past its
  hour — the hour lived only in `answer:`). `--answer … accept` on an `ask-kind: action` reads the promise's time and
  writes `due:` in the same signed commit, and says so. The rule, the smallest that is honest about a date: a full
  date is read — a date with its hour, `2026-09-26 09:00` or `2026-09-26T09:00+02:00`, or the weekday with its month
  and day, `Sat 09-26 09:00`, the next such day on or after the answer, its weekday checked; a weekday alone (`Sat
  09:00`) is not, nor a month and day with neither year nor weekday. The zone it names — an offset, `Z`, `UTC`, `GMT`,
  or the machine's own name for its zone at that hour (`CEST`) — else the machine's zone; another name, a word after
  the time that is no zone as written (`cest`), a 12-hour time (`9:00 PM`), a fraction of a second (`09:00:00.000Z`),
  or two different times, are not read — nothing rather than a wrong hour. Where nothing is read, `--answer` says why
  and names `--due`, and the act shows *no date yet*, as before; a `due:` already set is left, and named beside the
  answer's time. `--schema` says it under `due:`.
- **A refused act command leaves a record** (FM-030; the E0 counter's row 20: one `--due` of his was refused after its
  cut, and the undo left nothing — only his clone's reflog knew). Refused on `answer/<id>` — the commit refused, the
  file not written — `--done`, `--due` and `--answer` still undo their change, then write one line under `## Acts`
  there, `**<date> <time>** · <the command> refused — <why>`, commit it unsigned and push it, and say so; his next run
  on that tracker names the branch and its commit. Unsigned is honest: the line changes no front-matter key and
  records no act, so the gate reads no right in it, and the refusal may be the signing key's own. Where the line's
  commit is refused too, it is taken back and the refusal printed only; before the cut — a tree with changes, no
  signing key — it is printed only, as before. The merged-branch path is unchanged.
- **`--done` and `--due` gather the facts of a repository path — the person gives the path** (FM-030; the Owner's word
  in chat of 2026-09-27 13:42:40, on a `--done FM-024` line that carried the path with the review's facts written out:
  *we expect the person in charge to be too lazy to gather all the data points … that would require more than three
  clicks* *(normalised)*). The person gives the path; the record gathers the facts. Where `--done <id> "<where>"` names
  a file in the repository — from its root, or from the tracker directory, as evidence paths are written; a line
  anchor after it, `file.md:12` or `file.md#L1-L9`, is kept as given and not read as its name — the line under
  `## Acts` carries, beside the path, the commit that added it (`git log --diff-filter=A`) and that commit's date, or
  *not committed*; and where the file states a verdict — not prose that mentions one, nor the shape quoted in code —
  it is a review, and its last pass speaks: the last line that states a verdict gives the word (READY, READY WITH
  FINDINGS, NOT READY), that pass's own lines the `Reviewed:` sha and the `Session:`, else the trailers of the newest
  commit that touched the file, named as *last pass in* where it is not the one that added it. A word that names no file
  there is recorded as given with *not in the repository* beside it, never refused; words, a link or a folder are
  recorded as given; nothing outside the repository is read, and nothing is guessed. `--due` on an act that was done
  keeps that act in its record, with its facts. The board's *done* dialog stays one field; `--schema` says it under
  `done:`.
- **A browser check's budget follows a control: the page's own cost, counted beyond Chrome's start** (FM-039, in
  FM-035's block; the Owner's machine on 2026-09-27 from about 19:30: headless Chrome needed 5.4–5.5 s to dump
  `about:blank` alone, so the healthy board in FM-035's case — its budget cut to 5 s of wall-clock time — failed on
  `main`'s own tool, and the pre-commit hook refused every commit that staged a `.py`; the seats' finding of 2026-09-26,
  469 of 470 at a 1-minute load of 9–27, the same case each time). The suite already runs Chrome on a blank page before
  a browser block — the control that tells a platform gap from a hang; it now keeps that run's time, and every headless
  Chrome run's budget is counted beyond it: FM-035's healthy board gets 5 s beyond Chrome's own time, the suite's other
  pages 60 s beyond it. A page that does not come back is still tried twice and FAILS by name, and the line names both
  numbers: *headless Chrome did not return index.html within 5 s beyond Chrome's own 5.7 s, tried twice*. A control
  past 60 s, or a Chrome that cannot start, is the platform gap it was: the block skips by name with the reason. A new
  check says why: a Chrome made 5 s slower to start — each run of it, its control included — renders the healthy board
  and passes, where 5 s of wall-clock time is spent before the page begins. A test-only change. *Not shown here:* a
  1-minute load of 20 or more — none tonight. *Nothing to do on upgrade.*
- **The board reads git: an act or an answer he just gave shows as *done, on its way* before his merge** (FM-030; the
  Owner's signed answer of 2026-09-27 14:56:15, `920970b7` — *accepted - the board reads git: an unmerged
  `origin/answer/*` tip with a `done:` or `answer:` main lacks shows as done, on its way*, option 1 of the ask of
  14:14:18; his words in chat of 13:57:50, spelling normalised: *when the user presses done in the dashboard's dialog,
  they return to the board page, but the act is not marked as answered — this is confusing and might look like a bug
  […] they pushed the button, did the answer and expect the page to display that state right away*; and of 14:09:46:
  *Option 1 is the only valid one and holds to the single source of truth*). His act or answer is a signed commit on
  `answer/<id>`, pushed; the board was built from the checkout alone. Now the board, `--owner` and `--standup` read every
  `origin/answer/<id>` the clone holds that is not merged into `origin`'s default branch — one `git for-each-ref
  --no-merged`, no fetch, no forge, nothing written to remember it — and where its tip carries a `done:`, an `answer:`
  or a `due:` the default branch lacks, the ask leaves *waiting for you* and the act leaves *your acts*; both join *on
  their way: n* — his promise or his answer first, *answered, on its way*, *done, on its way — <where>* or
  *rescheduled, on its way — due <time>*, the branch, the commit that wrote
  it (read from the branch's commits: a Reviewer's verdict on top of his answer is no act — RV-679's misreading is not
  inherited), its time, whether it verifies — `--queue`'s own reading, `answer_reading`, called and unchanged — and
  *your merge is next*. `--owner`'s first line no longer says *nothing needs the Owner* while his merge is next. A
  board with nothing on its way has the rows and the rendered board it had: a merged branch, or a tip that carries no
  such change, adds nothing to them (the page's file carries the new script and labels). Another machine shows the same after a fetch. New labels `way.*` — German in
  `examples/de/labels.yaml`.
- **`--due` is his act on its way too — *rescheduled, on its way*** (FM-030; the Reviewer's RV-730 on `ada15c6`, a P2,
  and the Principal's ruling of 2026-09-28: `--due` is the Owner's act as `--done` and `--answer` are — all three cut
  `answer/<id>` through one flow — an extension of his answer's words, *`done:` or `answer:`*, in their spirit, for his
  check). The reschedule button's result was not on his board after the press, and a `--due` on an act that was done —
  a new act, which drops `done:` — read *done revoked, on its way*, which he never did (a `--due` of his on a consumer
  repository on 2026-09-28 was that case). Now a `due:` the default branch lacks reads
  *rescheduled, on its way — due <time>*, his promise or the act's line first, and the act leaves *your acts* until the
  merge, on the board, in `--owner` and in `--standup`; a `--due` after a done act reads the same, never *done
  revoked*; *done revoked* reads only where the branch's own commit that dropped `done:` is `--revoke`'s, by its
  subject. A time a promise seeded shows on its *answered, on its way* row. A reschedule on its way carries no button
  (`--due` again, on its branch). Label `way.due` — German *verschoben, unterwegs*; the reschedule dialog's second screen
  says the board reads it so until the merge.
- **Right after the act, the page shows it** (FM-030, the same answer). `--answer`, `--done`, `--due` and `--revoke` end
  on the branch they started on, as before; where a checkout hook rebuilds the board there (`--install-hook`'s
  post-checkout), the page already reads the branch just pushed. How the command knows: the board's file changed —
  its modification time or its size — between the push and the switch back. Where it did not — no such hook, or the
  command ran on `answer/<id>` itself — the command rebuilds the board itself, `--html-only` in its own process, and
  says which of the two happened.
- **`--revoke <id> "<why>"` — revoke, for an act as for an answer** (FM-030, the same answer: *revoke* in the place of
  the buttons). On what is on its way, the board's row has one button, **revoke**, and its dialog one field, *why*; OK
  gives the one command. It takes back what he last did on the tracker as a new signed commit, never an overwrite: on
  an act done, `done:` leaves the front matter, the revocation is recorded under `## Acts` beside what it revokes —
  `**<date>** · done revoked — <why> · it was done <time> · <where> · <the act> · <who>` — and where `--done` had
  handed the move to the seat, `next: owner` is his again: the act is owed. Else his answer is taken back as `--answer
  <id> revoke` takes it. Where `answer/<id>` is not merged — here or on `origin` — it commits on top of it, on that
  branch (one branch per exchange); merged, it is cut fresh and the revocation is on its way in its turn (*revoked*,
  *done revoked*) — a promise revoked on its way leaves his acts until the merge; a revoked answer's row reads the
  question, then *revoked, on its way — <why>*, and `--revoke`'s steps and refusals say *revoking* and `--revoke`, on an
  answer too (RV-734). Signed where his seat is `signed`; the seats that hold `answer` may run it. `--schema` says it under
  `answer:` and `done:`, and that `done:` stamps the time the act was recorded, not the act's own.
- **`--queue` reads an answer branch by his newest `answer:`, `done:` or `due:` commit** (FM-031, RV-679; the parent
  project's `answer/bug-327`: a Reviewer's verdict at 20:45:02 on 2026-09-27, on his `--done` of 20:21:18, turned its
  line from *merge: your answer* into *wait: not an answerer (reviewer@seat)*). `--done` and `--due` are cut on
  `answer/<id>` as `--answer` is, and change a `done:` or `due:` line, not `answer:` — so 0.18.4's reading found no
  `answer:` change under the verdict and read the head. An `answer/*` pull request is now read by the newest commit of
  its own that changed an `answer:`, `done:` or `due:` line, where every commit past it touches review files only; it
  names that commit, `signed <sha>`; anything else past it, and the head is read, as before. *Nothing to do on upgrade.*
- **`--queue` says *merge: your answer* only where every commit below his act is his too** (FM-031, RV-710 — the
  Owner's cold review of `3bb53ec`, P1, `d79ffa7` at 14:59:48 on 2026-09-28 — and RV-735, the local pass's; RV-711 to
  RV-714, the local pass on `d3f0463`, `31eed9f`). `--answer`, `--done` and `--due` cut `answer/<id>` from the branch
  he stands on, so an act given on a seat's unmerged branch carries its commits, and the queue read the pull request by
  his act alone: with the widening above, a seat's commit, his signed `done:` or `due:`, and a Reviewer's verdict on top
  read *merge: your answer*, where 0.18.5 read the head and waited — and below his `answer:` it has read so since
  0.18.4. The pull request is now read as his only where each commit of its own below the one it is read by is his as
  well — the gate's one test: its author may answer and it verifies as him —, a review file's only, or the tool's own
  refusal record (one line under `## Acts`, unsigned by design, read by its exact shape AND by the tracker's text at the parent and the commit — the front matter and every other section byte-identical, the one line under `## Acts`: RV-715, the Owner's cold re-check of `af5a9e2`, P1 — a refusal-shaped line typed into *What is true now* passed the diff alone; RV-716, his cold re-check of `729ddae`: the section is bounded at the next heading, as `append_record` bounds it, and the suffix after it compared too — a line appended inside a later `## Asks` is not under `## Acts`, and the tool's own record placed before that `## Asks` is); else `wait: a seat's commit on
  your answer branch (<sha>, <author>)`, or for a commit in his name that does not verify `wait: an unverified commit in
  your name on your answer branch (<sha>)`, the first such below his, never the head's reading. A clone that has not
  fetched the pull request's base — a single-branch clone — cannot see below his act and says so, `wait: the base
  <base> is not fetched here — …`, never *merge*. His own acts stacked (a `--due`, then a `--done`) and a review file's
  commit below his act still read *merge*; a seat's commit above his act is read by the head, as before. The board,
  `--owner` and `--standup` read an act branch by the same reader: where the queue waits on it, the line says *your
  merge waits: <the wait>* in place of *your merge is next* (new label `way.held`, German in
  `examples/de/labels.yaml`); `--answer`, `--done` and `--due` refused on such a branch say how it clears. *Nothing to
  do on upgrade:* an `answer/*` pull request that now waits on a seat's commit clears when that commit lands on the
  default branch by its own pull request — then it reads *merge: your answer*, his act as he signed it; nothing of his
  is deleted.

## 0.18.5 — 2026-09-27

**shoalmark is restyled and rebranded — the tool ships `monochrome` and `shoalmark` as starter themes, and shoalmark's
own board and site wear `shoalmark` — and the site's start page is the landing page, built at the tag and live when the
repository is public** (FM-002, FM-006 — with the open lines of FM-031, FM-038 and FM-039).

- **The tool ships two themes as starters, `monochrome` and `shoalmark`** (FM-002, slice B; the Owner's signed answer of
  2026-09-26 13:54:50, `4e00f85`, PR 90: *the tool ships monochrome and shoalmark as starters*). **What a vendoring
  repository receives:** `brand/themes/` in its copy — each theme a `theme.css` with the three IBM Plex Mono cuts it
  loads (Latin-1, `@ibm/plex-mono` 1.1.0, their SIL OFL) and a README listing them by sha256 — pinned like the rest.
  **Nothing changes until it chooses:** no board reads `brand/themes/`, and a board with no theme looks byte for byte
  as it did. `--brand DIR --from monochrome|shoalmark` copies a theme's files into a brand place, never over a file
  there; an unknown name is refused with the two; `--from` alone is refused. `--schema` says no key chooses the look;
  `--brand` marks a place that holds no brand file. Each theme is FM-006's mock as he took it (`9467b83`), every edit
  marked in the file — the board's header, the mark, the name and the switch, inline inside the chart's top border in
  both, on his word in chat of 2026-09-26 09:23:58 (*For the Dashboard i prefer this "inline header" (Soalmark logo +
  light/dark switch) variant … over this variant used in the dar mode, where the header sits outside the graticule. …
  Align for both.* — verbatim, the two screenshots' references cut at `…`; not a signed answer). **Three hooks in the
  board** a theme styles, none seen without one: the Owner's box's title, a label (`owner.title`, `#p>.pt`, wherever
  the box is drawn); the last line's one element, `<footer id="F">` — the claim `#f`, now outside the board `#B`, and
  the running line `#r`; the class `zebra` on every other row of a group. *On upgrade:* a theme that placed the
  running line by the board's sibling (`#B … ~ #r`) or reached the claim through `#B` reaches both through `#F` now.
  The German board names the Owner *Eigner* throughout.
- **shoalmark's own board and site wear the `shoalmark` theme** (FM-002, slice A; the Owner's signed answer of
  2026-09-26 13:54:50, `4e00f85`, PR 90: *the tool ships monochrome and shoalmark as starters; shoalmark's own board
  and site wear the shoalmark theme*). This repository's brand layer only — `work-tracker/brand/theme.css`, two IBM
  Plex Mono cuts beside the Regular, `docs/stylesheets/shoalmark.css`. No `shoalmark.py` change and nothing new that
  `--vendor` copies: a consumer's board looks as it did. The site is built at the release tag and goes live when the
  repository is public. The starters for every consumer are slice B.
- **The site's start page is the landing page** (FM-006, slice L; the Owner's word in chat of 2026-09-26 10:25:41,
  spelling normalised, not a signed answer: *for the `v0.18.5` release we also add a landing page requirement, that
  goes alongside the restyle and rebrand of `shoalmark`'s brand identity*). The GtM/Design mock as it is — an arcade's
  attract screen over a pixel chart of the German Wadden coast whose wrecks are this repository's defects — through
  `overrides/landing.html`, which `docs/index.md` selects; every other page keeps the site's chrome. Documentation
  only: no `shoalmark.py` change, nothing new that `--vendor` copies. The site is built at the release tag and goes
  live when the repository is public. The page names this release, from `VERSION` at the cut; its wrecks and the
  board's excerpt are main's at `bef2a1e`, read 18:00 CEST, as its foot says — FM-039, filed at this cut, is not on
  its chart. *Open, for the release after* (FM-006's lines, his to rule; the slice's review, R1 and R2): the fonts,
  Plex and now Silkscreen, self-hosted before the site is published; the page's links are the mock's absolute
  `holgo99.github.io` addresses, which serve nothing before the go-public act, and it has no favicon; three sentences
  of the old start page are on no English page; a German landing page; the page's facts generated at build time.
- **FM-035's healthy-board case fails under machine load — filed at this cut, not built** (FM-039, under the freeze as a
  bug; the slice B seat's finding of 2026-09-26, `9f2f525`). The case gives headless Chrome 5 s of wall-clock time on
  a healthy board: `test_shoalmark.py` on 3.9 read 469 of 470 in 3 of 3 runs at a 1-minute load of 9–27, while other
  seats' suites ran; run alone, the case failed the same way on the pushed tip `f11bc04` at load 27 and passed on both
  at load 5, so it is the load, not a diff. A test-only defect: the tool is not changed by it. *Open, for the release
  after:* a CPU-time or load-scaled budget, or one retry.
- **The pre-commit hook still hides the suites' skip lines, and a docs-only commit still runs no suite — filed, not
  built** (FM-038, under the freeze as a bug, PR 92: FM-035's R3, carried open in 0.18.4, and the cold session's line
  3 on the 0.18.4 cut). `lefthook.yml` is unchanged in 0.18.5: each suite's output goes to `/dev/null`, so a check
  that skips by name is not seen at commit time, and the suites run only when a `.py` file is staged, so no commit of
  this cut ran them; the seat ran both, on 3.14 and 3.9, by hand after each. *Open, for the release after.*
- **`--queue`'s `[paths] reviews` glob crosses folders, and its default admits `evidence/reviews/` and `sessions.md`
  after a verdict — filed, not built** (FM-031's open line, PR 88; the parent project's RV-630 and its closure test).
  0.18.4 makes the key a glob by appending `/*`, and `fnmatch`'s `*` crosses `/`: `reviews = "evidence/*/"` admits,
  after a verdict, a later commit touching only files under any `evidence/<id>/`, and `--queue` prints *merge* for a
  head the consumer's review gate refuses; `evidence/*/review*` matches no review file; with no key, a commit touching
  only `evidence/reviews/` or `sessions.md` reads *merge* too. *Open, for the release after* — the seat's proposal,
  not ruled: the pattern never crosses `/`, and only the verdict session's own `review*.md` files are admitted. *Until
  then:* a key names no folder that holds non-review files.

*Also since 0.18.4, with nothing a vendoring repository receives:* FM-006's records — the board's themes filed, they and
the landing page mocked (PR 82), the home at the flip a GitHub organisation (PR 87), his answer on going public
(`8defe63`, PR 91; its act not yet recorded); FM-002 raised on his words, and his three words of the day filed whole,
hashed (PR 89, PR 93); the passes of 2026-09-26 (PR 89, PR 93) — FM-034, FM-035 and FM-036 corrected to Shipped by `fix`
rows for what 0.18.3 and 0.18.4 shipped, and the build judged before its first commit, FM-033's rule.

*Trackers touched:* FM-002 and FM-006, built; FM-031, FM-038 and FM-039, open lines; FM-034, FM-035 and FM-036, by the
passes' `fix` rows only.

*On upgrade:* the copy carries `brand/themes/`, pinned; nothing changes until a repository runs `--brand DIR --from
<theme>`. A theme that placed the running line by the board's sibling (`#B … ~ #r`) or reached the claim through `#B`
reaches both through `#F` now.

## 0.18.4 — 2026-09-26

**What the Owner owes has a time and a button, only he changes his intent and his current path, and the three CI failures
of the v0.18.3 tag are fixed** (FM-030, FM-037, FM-035 — with FM-036, FM-029, FM-031 and FM-006).

- **Only the Owner changes his intent and his current path** (FM-037, the Auditor seat's AU-12; the Owner's word of
  2026-09-25 18:55:33 on its line *stop a seat from editing your TRIAGE.md*: *let's fix this first then* — the
  attribution as AU-13 corrected it in the tracker's ship log). (1) `--check` walks the
  branch's own commits, merges included, and refuses one that changes what a pass reads as his — the text under
  `## The intent` or `## The current path`, byte for byte, whitespace counted, each commit under its own
  `shoalmark.toml`: a heading renamed or removed, `TRIAGE.md` deleted or moved away, `tracker_dir` re-pointed — unless it
  is his signed commit: `%G?` G, the signer principal the author's email, the author the seat holding `answer` in the
  default branch's `[seats]`; a merge only for a text no parent had. A move of the whole tracker with its key, the text
  unchanged, is no change (`ae1f05e`; the reading is in the README, §5). (2) The refusal, exit 4, names the commit, its
  subject and the section, and the way through: he commits it signed; a seat proposes it as an `ask:`. The commit-msg
  hook refuses a seat's such commit before it is made — it sees the author, and says `--check` on the branch judges the
  signature. (3) `## Passes` stays open to seats; the scaffold `--init` writes is accepted. (4) `--queue` reads such a
  pull request `wait: TRIAGE.md changed unsigned`. (5) Where his seat is not `signed` it proves the author only and says
  so; Subversion is out of scope, in one line. (6) The refusal's last line, and `docs/signing.md`: a commit signed with
  his key passes; at tier 0 any process on his account holds that key (FM-007). (7) A synthetic test for each, and one
  that walks this repository's main to 0d60d55: the six signed commits `45198d5` … `ad9bf67` accepted, `ae1f05e` no
  change. The Auditor seat's AU-19: every signature — this guard's, the answer gate's, `--queue`'s — is verified against
  the default branch's copy of the signers file `gpg.ssh.allowedSignersFile` names, never a branch's own, and a change
  to that file (or `<tracker dir>/allowed_signers`) is refused unless it is his signed commit: a branch could vouch for
  itself. AU-20: a scaffold of any version the readers know is accepted where there was none. *On upgrade:* where the
  default branch's `[seats]` names the Owner, a seat's change to his two sections or his signers file fails `--check`;
  with no seat holding `answer` there, `--check` says it is not guarded; a first signers file lands on the default
  branch by his own hand.
- **`--answer` verifies as the gate does; no signers file on the default branch verifies nothing** (FM-037, the cold
  re-review's R1 and R2 on `b0d863e`). R1: `--answer`'s own check before it pushes read the clone's signers file, so mid
  key rotation — his new key only on his branch's copy — it said *pushed*, and `--check` then refused the answer and
  told him to sign a commit he had signed. It now asks `verified_as`, the gate's test against the default branch's file,
  and pushes nothing that fails it; and neither it nor the gate says *sign it* to an SSH-signed commit whose key that
  file does not hold for the identity: each names the file, and that a new key verifies once his signed commit to it is
  merged. R2: where `gpg.ssh.allowedSignersFile` names a file in a checkout and the default branch does not carry it,
  nothing verifies against it — the checkout's copy is whatever branch is checked out, and a checkout on a branch that
  writes one let `--queue` read another pull request's change, signed with that branch's key, as clean. Every SSH-signed
  commit then reads *`<file>` is not on <default branch>: commit its first version there, signed*. *On upgrade: where
  the signers file sits in the repository and its default branch does not carry it yet, no SSH signature verifies until
  it does.*
- **An act owed to the Owner has a time** (FM-030; his line 6: *what the Owner owes is on their board with one button*).
  New front-matter keys: `due:` — an ISO time with its zone, `2026-09-26T07:30:00+02:00`, written by the seat that
  schedules the act (with the action ask, or when its time is set); `window:` — minutes after it in which the act can
  still be done, 60 where absent; `done:` — its result, written by the Owner's `--done`. `--clear-ask` leaves `due:`:
  the answer to an action ask is a promise, and the act is still owed. The gate refuses a time that is not a real one
  or has no zone. *Nothing to do on upgrade.*
- **The acts owed to the Owner are on his board with their time** (FM-030). An act is owed where an action ask was
  accepted — his answer a promise of his hands — or a `due:` is set, until `done:` is written; closed work owes none.
  His board lists them after the questions, under *your acts, with their time*: *no date yet*, *due*, *overdue* after
  its time, *missed* once `window:` minutes have passed with no result — by the page's clock, its second rule beside
  the triage freshness. INDEX.md lists them in a table with their time as written: no due, overdue or missed, so no
  minute passing changes a committed file. The board has six new labels, `acts.*`; `examples/de/labels.yaml` carries
  the German.
- **Done and Reschedule on each act, as copied commands** (FM-030). Two buttons on the act's row open a small dialog —
  where the result is, or the new time — and OK gives one command on the answer's second screen, titled *Sign your act*:
  `--done <id> "<where the result is>"` writes `done:` (the time, and where the result is), hands an action's move
  back to the seat (`next: build`), and records the act under a new `## Acts` section; the act leaves his list.
  Only where his accepted action answer left `next: owner` does `--done` move it: a `due:` beside a question he has not
  answered keeps `next: owner`, and the question stays on his list (the pass's R1).
  `--due <id> <time>` writes the new `due:` and records the old one there, newest last; on a done act it is a new act.
  Both are the Owner's own change, made as `--answer` makes his answer — `answer/<id>`, signed where his seat is
  `signed`, pushed, undone on failure — and refused from a seat without the `answer` right. The dialog's time is the
  browser's, sent with its zone. An unmerged `answer/<id>` is never cleared over his commits: where the act is open on
  it, the refusal names the command on that branch; otherwise merge it first; `git branch -D` is named only where
  nothing of his is on it — for `--answer` too, so RV-479's check changed with it: it had expected `git branch -D`
  over his own unmerged answer. `[headings]` gains `acts` (German `Handlungen`); eight new labels. *Nothing to do on
  upgrade.*
- **An invite and a notification per act** (FM-030; the Owner's word of 2026-09-25 13:33:29: *Better than only invites
  would be invites + notifications*). `--invite <id>` writes `<tracker dir>/evidence/<id>/<id>-act.ics`, RFC 5545 as the
  standup's invite is: the act's `due:` in UTC, a DURATION of its `window:`, an alarm 30 minutes before, CRLF, folded at
  75 octets, the same bytes for the same act; its SEQUENCE counts the act's records, so the file written after a `--due`
  replaces the event. `--notify` posts one system notification per act due within 30 minutes, overdue or missed —
  `osascript`, `notify-send`, PowerShell's toast, else a printed line — once per act per state, remembered in
  `$XDG_STATE_HOME/shoalmark/notified.json` (`~/.local/state/shoalmark/`, `%LOCALAPPDATA%\shoalmark\` on Windows), never
  in the repository; a notice that could not be posted is tried again. The README has a cron and a launchd line; the
  tool installs nothing. *Nothing to do on upgrade; schedule `--notify` if you want it.*
- **`--standup` and `--owner` list the acts** (FM-030's first line: *`--standup` lists due and overdue acts, not
  just asks*). After the asks, *ACTS — yours, with their time*: missed and overdue first, then what falls due, soonest
  first, then what has no date yet — an accepted action with no `due:`, such as FM-007's hardware key, promised after
  the scoring — each with its `due:`, what it is and the promise it came from, in the board's words. With no question
  and acts owed, neither says nothing needs him: `--owner` leads with *NO QUESTION FOR THE OWNER · N ACT(S) OWED*, and
  the standup's head counts the acts. *Nothing to do on upgrade.*
- **A sheet's newest row wins** (FM-036). Two filled rows for one tracker on one sheet — a same-day re-judgement,
  the raise rule's normal case — were both applied in order, so on 2026-09-25 FM-030's rank read 1, then 3, then 1,
  each run printing *Applied 1*. `apply_worksheet` now applies the LAST filled row in the file; the earlier is left
  as it is, the record of the first judgement, claims no rank, and each run names it: *superseded on this sheet by
  the later row*. The second run applies nothing. `--triage` prints the rule, *ONE TRACKER, TWO ROWS*. *Nothing to do
  on upgrade; a seat that struck the earlier row may leave it in from now on.*
- **The record names the answer's signing commit** (FM-029; the Auditor seat's AU-29). `--clear-ask`'s record
  under `## Asks` gains `**signed** — <sha> · <G|N|U>`: the commit that wrote the `answer:` line and what git says of
  its signature where the record is written (`%G?` — G good, U good from a key not trusted here, N none). An answer
  not yet committed says `not committed · N`; under Subversion there is no line. The key's tier is not printed yet
  (FM-007). *Nothing to do on upgrade; records written before keep what they have.*
- **The pass's R3–R8 on FM-030's build** (FM-030; the Reviewer's passes on `52cfcc7` and `647da17`). R3: `--done` where
  the act is on an unmerged `answer/<id>` names that branch and his commits on it, as `--due` does, instead of *owes the
  Owner no act*. R4: the dialogs' copied command single-quotes what he typed — `--answer <id> accept '<text>'`, `--done
  <id> '<where>'`, a `'` written `'\''` — so a backtick or a `$` in it is inert; in `"…"` a shell ran and expanded them
  into what he signs. R5: an hour of 24 is refused in `due:` and `done:` on every Python; 3.14 read `T24:00` as the next
  midnight and 3.9 refused it, so the gate's word depended on the interpreter. R6: `--notify` exits 1 when a notice
  could not be posted and says *nothing remembered* when nothing is; the README's cron line names Linux's session bus
  for `notify-send` and keeps its output in a log, and the launchd plist keeps its output too. R7: that cron line starts
  with `mkdir -p "$HOME/.local/state/shoalmark" &&` — the shell opens the log before the tool runs, and on a fresh home
  its folder did not exist, so `--notify` never ran; a suite case runs the line as cron does, with an empty home, and
  without its `mkdir -p`, where it fails (the cold review's R2). R8: `due:` and `done:` bound a zone's minutes to
  00–59 — `fromisoformat` read `+05:99` as `+06:39` on both Pythons, and the gate passed it.
- **`--queue` reads a head that is the verdict commit itself** (FM-031; seen in the parent project on the pinned 0.18.3,
  2026-09-25 18:25:56). PR 851's head was the Reviewer's verdict (`Reviewed:` its parent, READY), its file
  `evidence/PD-400/review-….md`; the project's review gate read the head as covered — *1 commit past the reviewed tip,
  all the verdict's own review files* — and `--queue` said *wait: no verdict*: it counted review addenda only under
  `evidence/reviews/`. Both fixes: the verdict commit's own `review*.md` counts wherever it sits under
  `<tracker dir>/evidence/`, as the gate reads it; and the review folder is `[paths] reviews` in `shoalmark.toml`
  (`evidence/reviews/` by default, a glob such as `evidence/*/` allowed), for the addenda after a verdict. *Nothing to
  do on upgrade; a repository that files reviews beside each tracker's evidence may set `reviews = "evidence/*/"`.*
- **`--queue` reads an answer branch by its answer commit, not its head** (FM-031; seen in the parent project's pinned
  queue at 21:24:12 on 2026-09-25 and its PR 855 cold review, RV-573, 00:44 on 2026-09-26). An answer branch whose head
  is the Reviewer's docs-pass commit on the answer read *wait: not an answerer (reviewer@seat)* — its PRs 836, 849 and
  853. An `answer/*` pull request is now read by the newest commit of its own that changed an `answer:` line, where every
  commit past it touches review files only — the review folder, `sessions.md`, a `review*.md` anywhere under
  `<tracker dir>/evidence/` — and the line names that commit, `signed <sha>`; anything else past it, and the head is
  read, as before. Built in 0.18.4. *Nothing to do on upgrade.*
- **macOS: a browser check that hangs fails; one that cannot run here is skipped by name** (FM-035, the v0.18.3 tag's
  CI on macos-latest 3.12). What is known: the log shows the suite dying at `subprocess.TimeoutExpired`, 60 s into the
  answer dialog's check, on the page where OK opens the second screen — which copies the command at once. What is
  inferred: the pasteboard is the one unstubbed call on that path; the check now stubs it, as the second screen's own
  checks did. The hang itself was not reproduced here. Every headless Chrome run now goes through one helper: Chrome
  absent or unable to start — its control run on a blank page failing — skips the block by name, with the reason and
  its number of checks; Chrome present and a page not returning within 60 s, twice, FAILS the check and the suite
  exits 1. The run always ends with `skipped here: N checks`, zero or not, and says a run with skips is not a full
  pass. A test-only change. *Open, for the release after* (the CI fix's review, R3): the pre-commit hook runs each suite
  with its output to `/dev/null`, so on a run that exits 0 a skipped block's name and *this is NOT a full pass* are not
  shown locally; CI prints the suites whole.
- **Windows: a brand SVG's line ends are counted as committed** (FM-035, the v0.18.3 tag's CI on windows-latest 3.9 and
  3.12). The size cap counted `wordmark.svg` and `logo.svg` as the checkout wrote them: a Windows checkout
  (`core.autocrlf`) writes `\r\n`, one byte more per line, and a file near the cap was refused there and shown
  everywhere else. An SVG is now read, counted and inlined with `\r\n` as `\n`; a PNG as it is.
- **Windows: the suite reads git's output as UTF-8** (FM-035, the v0.18.3 tag's CI on windows-latest 3.9 and 3.12). The
  RV-479 check read `git show`'s blob in the locale's encoding — cp1252 on Windows — and the em dash in the ship-log
  row it compares came out as three other characters. The tool names UTF-8 on every read; the test now does too. No
  change to the tool.
- **`--queue` also prints the last day's merged and closed pull requests** (FM-030, widened; the Auditor seat, through
  the Owner, 2026-09-25 18:25:16). After the queue, *MERGED OR CLOSED IN THE LAST 24 HOURS*: each pull request `gh pr list
  --state merged` and `--state closed` return with a merge or close time in the last day, newest first, with its time in
  UTC and its branch — so a seat's *still open* line is checked against the forge in the same turn. *Nothing to do on
  upgrade.*
- **The setup pages clone the release they ship with** (FM-006; the cold review's R1 on the 0.18.4 cut). `docs/setup.md`
  and its German page cloned `--branch v0.17.8` and called it the newest tag; the site built from them said the same.
  Both now clone `v0.18.4`, and a suite case fails when a `--branch v…` in either page is not `v<VERSION>`, or a page
  has none — a cut changes them with `VERSION`. The site is built from them at the tag. *Nothing to do on upgrade.*

*Named for 0.18.4 and not in it* — each stays a line on its tracker: FM-033's `--queue` and board marks on a pushed branch
whose commits name an unjudged tracker, and the board's activity beside judgement (named in the 0.18.3 section); FM-028's
`--triage --day`, with the INDEX's `Generated` date, and its verdict-commit date line — after midnight the pre-commit
hook writes INDEX.md's new date into a verdict commit and the parent's review gate flags it (*0.18.4 or the release
after*, filed 00:47:31 on 2026-09-26, PR 84); FM-030's move after an answer following the picked option, and
`--answer`'s commit subject cut between words; FM-031's own answer branches pushed without a pull request, in `--queue`;
FM-029's real-history relation case for FM-032's record; FM-007's link to the signing page (`…/signing/`, which the built
site serves as `signing.html`) and the key's tier in what the tool says; FM-006's local site rebuilt after every pull, and
`docs.yml`'s first line.

*On upgrade:* new front-matter keys `due:`, `window:` and `done:`, and one optional configuration key, `[paths] reviews`;
`--notify` runs only where you schedule it. Where the default branch's `[seats]` names the Owner, a seat's change to his
two sections or his signers file now fails `--check`; where the signers file sits in the repository, it verifies
from the default branch's copy, and from nothing until that copy exists.

## 0.18.3 — 2026-09-24

**Every reading prints the relation, an answer writes the next move, and no build commit comes before a judgement**
(FM-029, FM-030, FM-031, FM-033, FM-034 — the Auditor seat's checks on v0.18.2).

- **A record `--clear-ask` wrote before 0.18.1 prints its relation too** (FM-029; the Auditor seat's check 9). Such a
  record has no `**relation** —` line, and `--answered` read it as *relation not computable* — FM-031's and FM-032's
  among them. The commit that wrote the answer still holds `ask-proposal:` and `ask-options:`. A record is matched to
  it by its answer AND its question: a commit whose diff adds that `answer:` line, read back, whose `ask:` is the
  question on the record's `**<date>** · <question>` line — its lines then go through the reader a live answer goes
  through. Where one text answered two questions, each record gets its own commit; where no commit, or more than one,
  holds both — one question answered twice word for word, as FM-007's was on 09-22 — *relation not computable*, never
  a guess. `--answered`'s acted-on lines and the board's tracker view print it and name that commit — *accepted with a
  change, read from the answer's commit `7c97c5b`* — the view under every such record, an older one's too when a newer
  record follows it, and the file is not touched. Where no commit in the checkout wrote
  that answer (a hand-written record, a shallow clone), *relation not computable*, as before. It costs one `git log` for
  all such records and one `git show` for each one found, spent where the relation is printed, never on a load.
- **An answer writes the next move** (FM-030; the Auditor seat's check 24). `--answer` wrote the three lines and left
  `next: owner` — the Owner's move after his move was made. It now writes `next:` in the same commit: `build` for a
  ruling, a determination or a ceremony, the seat's move (`run` stays for something built that waits for its run);
  `next: owner` kept for an action, whose yes is a promise of his own hands, not the act. `revoke` and `--supersede` key
  on the answer being there, so they work after the move is written. `--schema` says what an answer writes, and that an
  ask whose yes needs the Owner's hands is `action`, whatever else it decides; the board's second screen names the move.
- **A fresh clone's `--check` no longer says the INDEX is stale** (FM-034; the Auditor seat's check 20). A finding that
  is the checkout's, not the ledger's — a signed commit this clone cannot verify (no `gpg.ssh.allowedSignersFile`, a key
  not in the keyring), a pinned file this checkout has not got — was written into the generated INDEX's header, so the
  INDEX a clone generated differed from the committed one by that line and `--check` said *STALE* beside the finding.
  It is now said on stderr only, once per cause — `checkout: it is signed, but this clone cannot verify: … — N signed
  commit(s) it could not check: …`, each commit counted and named once — and the run still fails; the drift test is not widened. In every clone the
  committed INDEX and the one it generates are the same under `drift_normalize` — the `Generated` date aside, which a
  clone generating it on another day writes anew — and `--check` reads them so.
- **The 0.18.0 bullet on revoke and supersede names its authority** (FM-031; the Auditor seat's check 14): the Owner's
  word of 2026-09-24 that revoking or changing a given answer needs a path the person can choose, and his signed
  revocation of the cap (PR 46, `7c97c5b`) in FM-031's ship log.
- **A raise naming a signed rule re-judges the tracker the same day** (FM-033, the Owner's second answer; the Auditor
  seat's AU-16). A raise is one line under a tracker's `## Raised` (`raised` in `[headings]`):
  `- <date> · <who> · <fact> · <source> · undermines: <what>`, read by its date and its `undermines:` token. Dated after
  the tracker's `triaged:` and naming a line of the current path (`path 5`) or a tracker's signed answer (`FM-033's
  answer`), it makes an open tracker owed a pass: under *triage* on the board and in INDEX.md, and on the next worksheet
  however fresh its judgement, marked RAISED with the raise in its Now cell. Any other raise waits for the next pass. A
  day decides: a raise written after the same day's pass is re-judged by the seat's own re-run that day, as this
  evening's was. `--triage` prints the rule in the Owner's words.
- **No build commit before a judgement** (FM-033; the Auditor seat's check 26). With `judged_before_build = true` in
  `shoalmark.toml` — off by default, on in this repository — a commit that changes a path outside the tracker directory
  names a tracker, the ids in its subject or else its branch `<kind>/<NNN>-…`, that at the commit's parent carries
  `triaged:`, is not Parked and is `In Progress`; a commit that names none is refused too. At commit time the
  commit-msg hook (`--commit-msg`, which `--install-hook` writes; with lefthook, a `commit-msg` entry) judges the commit
  being made once its message exists — its subject's ids, else its branch, as the history is judged — and refuses it
  before it is made, with the line `--check` prints of it. It reads the message before git's cleanup, so it judges every
  subject git could keep: the first line left once comment lines are stripped (`core.commentChar`) — none left is
  *names no tracker* — and, where git keeps comment lines (`-m`, `--cleanup=verbatim`), the literal first line too, so
  `-m '# FM-007: …'` is judged as FM-007's. `--check` judges each commit of the branch since `origin`'s default branch —
  a merge by the commits it carries, never as the merger's own change — and says in one line whether the gate is on.
  **The commit hook is best-effort. The gate is `--check` on the branch, and it must be green on the pull request's
  head before merge. A bypass of the hook alone, which `--check` catches, is P3** (the Principal's ruling: git's
  `--no-verify` skips any hook by design). On the default branch nothing is judged; on a detached HEAD the subject must name the
  tracker. Judged at their own parents, the four builds of FM-033's table and the fifth are each refused. What FM-033
  also names — `--queue` and the board marking a pushed branch whose commits name an unjudged tracker, and the board
  showing activity beside judgement — is 0.18.4. *To turn it on: `judged_before_build = true`, then `--install-hook`
  again for the `commit-msg` hook (or add the `commit-msg` entry to your own hook runner, §6); build on a branch
  `<kind>/<NNN>-…` whose tracker a pass has kept In Progress, and name the tracker in the subject.*
- **The suite runs `--queue` itself on a branch pushed without a pull request** (FM-031; the Auditor seat's check 8):
  `gh` stubbed, `origin` a local bare repository, it reads `branch <name> @ <sha>  wait: no pull request — no verdict
  on <sha>` and the count. A check, not a change.
- **The tool's rule 4** (FM-033; the Auditor seat's AU-7 and AU-21): `--triage`'s printed rules and README §4 read *the
  pass is the seat's judgement, dated by its commit; the Owner lands it by merging; a row he disagrees with is re-made by
  the seat on his word, or ruled by his signed answer — a merge rules nothing: an answer is written and signed, and a
  merge is not one*. They said the Owner rules by merging and can strike any row.

*Nothing to do on upgrade: one new configuration key, `judged_before_build`, off by default.*

## 0.18.2 — 2026-09-24

**A fourth brand file, `wordmark.svg`: the mark and the name drawn as one** (FM-006), for a brand whose name is part
of its mark.

- **Where a place has `wordmark.svg`, the header shows it inline**, in place of the logo and the name. The name stays
  the page's `<title>` and is the wordmark's accessible name (`role="img"`, `aria-label`); the logo, where there is
  one, stays the browser tab's; the tagline and the footer stay labels. The later place wins, as for the other files,
  and `--brand` names the place.
- **Inline, it takes the page's ink:** drawn in `currentColor` it follows the theme's `--ink` in light and dark and
  through `◐`, the mark and the name in one colour. It keeps the size its `<svg height>` gives, else the logo's 22 px.
- **Shapes and text only, held to a grammar.** The elements are shapes, text, gradients, masks and a `<use>` of the
  file's own ids; each takes only the attributes its row in the tool names, and each value is read whole, in one pass,
  as that attribute's kind — ASCII; colours as `#hex`, `currentColor`, `none` or a plain name; a paint, mask or clip
  only as `url(#id)` of its own; and numbers written plainly, `-?digits(.digits)?`, one space or one comma between
  two — stricter than SVG itself: no `.5`, no `1e3`, no `+`, no `1-2`, so a minifier's compact output is refused.
  No `style` attribute, no `class`, no handler. The file is UTF-8 without a byte-order mark, with no control character,
  no DOCTYPE or entity; at most 32 deep; every id defined once; every reference — a `<use>`, a mask, a clip, a paint —
  to an id it has, at most 3 deep, never in a cycle, and at most 2,000 elements painted with every reference followed
  (a mask used ten times paints ten times). Anything else — a `<script>`, a `<style>`, an image, a link, a reference
  outside the file, a CSS escape — and the file is not shown, with one warning that says why; the header keeps the
  logo and the name. Over 200,000 bytes, the same, and checking never takes more than a bounded number of steps. What
  an editor adds in its own namespace (Inkscape's, Sketch's) is left out, and every id is prefixed `wm-`, so none
  shadows one of the page's. *Export with presentation attributes, not CSS, and without minifying the numbers.*
- *Nothing to do on upgrade: without `wordmark.svg` the header is as it was.* To draw your own: one `<svg>` with a
  `viewBox`, a `height` in pixels, `fill="currentColor"` (and `stroke="currentColor"` where it strokes); the name as
  paths (outline the text in your editor), or as `<text>` in a font your `theme.css` loads. A pixel mark shown at a
  whole multiple of its grid stays sharp. `--brand DIR`'s starter says the same in a comment.
- **Every page names the tool and the version it runs: `<mark> shoalmark · v0.18.2`** — one small line at the bottom
  left, below the footer, in the muted ink, on the board and in a tracker's view alike: the Pricke at 16 px, the
  smallest size its 16-unit grid stays sharp at, and the name in the mono at 11 px, linking to the tool's repository;
  then the version from the copy's own `VERSION`, linking to that release's page — a vendored copy names the version
  it was vendored at. Both open in a new tab. It is the tool's line, in every repository, brand or none: not a label,
  never translated. *Nothing to do.*

**shoalmark's own board wears the site's brand**, from `work-tracker/brand/`: the Pricke beside the name in IBM Plex
Mono as the wordmark, the site's tab icon as the logo, the site's light and dark palettes, IBM Plex from files beside
the theme, and the German claim as the tagline. It is this repository's place: `--vendor` never copies it.

## 0.18.1 — 2026-09-24

**Every reading names the answer's relation to the proposal; the signed line is unchanged** (FM-029, the Owner's
ruling: the relation only, no new verbs). Under `accepted` the board's dialog and `--answer` write the proposal, another
listed option and changed text alike, and a reader counting how often the Owner took the proposal counted all three.

- **The relation is computed where the answer is read**, from `answer:` against `ask-proposal:` and `ask-options:`,
  with the answer's own normalisation on both sides (trimmed, whitespace runs one space, `"` as `'`): *accepted the
  proposal* · *chose option N: <its first words>* (N its place in `ask-options:`) · *accepted with a change* ·
  *rejected: <reason>* · *revoked: <reason>* · *relation not computable* — an accepted answer with no proposal to
  compare it with, or a word that is none of the three. A hand-written `accepted — <text>` reads as `accepted - <text>`.
- **Where it is printed:** `--answered`, beside each answer and on each acted-on line; the board's tracker view, beside
  the answer; and the record `--clear-ask` writes under `## Asks`, as a `**relation** —` line after `**answered** —`,
  because the proposal and the options leave with the ask. A record written before reads as it is: *relation not
  computable*, never a guess. `--owner` and `--standup` list no answered ask yet, so they print none.
- **The signed line is not touched:** `answer:` and the answer's commit subject still say `accepted - <text>`, and
  `--answer` and the dialog write what they wrote.
- **`--queue`:** an `answer/*` pull request whose head's author may not answer reads `wait: not an answerer
  (<author>)`, signed or not. It read `wait: unsigned answer`, which a signed commit by someone else is not.
  `wait: unsigned answer` and `wait: answer not verified here — <why>` stay for an author who may answer.
- **A half-written answer** left by a failed `--answer` is given again for `revoked - <reason>` too, as
  `--answer <id> revoke "<reason>"`; an answer that replaced a committed one is given again with `--supersede`.

*Nothing to do on upgrade: no key, no hook line and no command changes. The board has six new labels —
`relation.proposal` · `relation.option` · `relation.changed` · `relation.rejected` · `relation.revoked` ·
`relation.unknown` — in English until a `labels.yaml` translates them; `examples/de/labels.yaml` carries the German.*

## 0.18.0 — 2026-09-24

**The session registry is a report, generated from the commit trailers** (FM-032 S2, which is FM-031's S1). It was a
file every seat wrote and the gate read: it conflicted whenever two branches landed, and a row once closed never
re-opened, so every return to a branch cost a new id. The trailer rule stays; the rows go.

- **Delete `<tracker dir>/sessions.md`** (`git rm`); history keeps its rows. Nothing reads or writes it any more:
  `--check` warns in one line while it is there, and passes.
- **`--sessions` is the registry**: one row per `Session:` id in the checkout's history — its seat (the author
  through `[seats]`), its first and last commit, how many commits carry it, its worktree — Markdown on stdout,
  written nowhere.
- **`--session open` and `--session close` are gone**: each prints one line and exits 2. *Drop them from a seat's
  instructions and from any script.* `--session new` stays and prints an id no commit carries.
- **The gate keeps one rule**: a seat's commit — never the Owner's, never an author outside `[seats]` — carries a
  `Session:` of the shape `<8 hex>` or `<8 hex>/<seat>-<n>`, and its seat part is the author's seat. Gone: the open
  row, one worktree per session, the refusal to remove the registry, drop a row or re-open one, and abandoned rows
  (`--check` no longer lists them, `--triage` no longer closes them). As before, a commit whose history carries no
  `Session:` at all is not judged.
- **A `Worktree:` trailer**, the checkout's directory name, is appended beside `Session:` by the same hook; commits
  from before carry none, and the report shows `—`. *The hook lines are unchanged: nothing to install again, nothing
  to change in your own hook runner.*
- **The board's strip and the digest's line** name the sessions with a commit in the last day, with their worktree,
  where they named the open rows. Labels: `sessions.recent` is new; `sessions.open` and `sessions.abandoned` are
  gone, and a `labels.yaml` that still sets them is told they are not labels.

**The queue in one view, the filing freeze, and an answer that can be taken back** (FM-031 S2, FM-032 S4, and two
defects of `--answer` found the same day).

- **`--queue`, the open pull requests in one view** (FM-031 S2): read from GitHub with `gh`, `origin` fetched once,
  ONE action each — `merge` · `closes with PR N` · `close: carried into PR N` · `wait: conflict in <paths>` ·
  `wait: no verdict on <sha>` · `wait: NOT READY (<verdict>)` — what can be acted on first, oldest first, then a
  count. A verdict is a commit carrying `Reviewed: <sha>`, its word read from its subject. Without `gh`, offline or
  with no GitHub `origin`: one line, exit 3. `--owner` and `--standup` end with it where the forge can be read.
  *Nothing to do, as long as each verdict's subject says READY, READY WITH FINDINGS, READY TO TAG or NOT READY.*
- **The filing freeze** (FM-032 S4): `freeze_at` in `shoalmark.toml` — at that many open trackers or more, `--new`
  refuses a filing without `tags: bug`, exit 4; `--new KIND "title" --tags bug,process` writes `tags:` as it files
  (comma-separated, deduplicated, each from `[tags]`, case aside); `--check` says the freeze holds in one line, its
  exit unchanged; `--schema` lists the key. `freeze_tag` (default `bug`) is the tag that passes it: where your `[tags]`
  does not carry it, the freeze refuses nothing and `--check` says so in one line. `--tags` without `--new`, and
  `--supersede` without `--answer`, are refused in one line, exit 2. *Off (0) until you set it; if your `[tags]` has no
  `bug`, set `freeze_tag` to the tag a product defect carries.*
- **`--answer` after an earlier answer**: a local `answer/<id>` merged into `origin`'s default branch is deleted and
  cut fresh; one not merged is refused, naming `git branch -D answer/<id>`, and nothing unmerged is deleted. After
  the push it goes back to the branch it started on.
- **An answer is revoked or superseded, never overwritten:** `--answer <id> revoke "<reason>"`, or
  `--answer <id> accept|reject "<option>" --supersede`. The answer it replaces moves into the ship log with the
  commit that wrote it, and the board's tracker view shows the answer and *supersedes <sha>*.
  Built on the Owner's word of 2026-09-24 that revoking or changing a given answer needs a path the person can
  choose; FM-031's ship log records his signed revocation of the cap (PR 46, `7c97c5b`), written by hand before
  0.18.0's `--supersede` existed.
- **`--queue` sees what waits beyond the open pull requests.** Each branch on `origin` that no pull request carries —
  not the default branch, not `answer/*`, not already merged, not inside an open pull request or another such
  branch — follows as `branch <name> @ <sha>  wait: no pull request — no verdict on <sha>` · `— verdict <sha> READY …:
  open it` · `— NOT READY (<sha>)` · `— conflict in <paths>`, and the count line adds *n pushed without a pull
  request*. A head your clone's fetch does not cover (a single-branch clone) is fetched by its ref; one that still is
  not there reads `not fetched here` on its own line. An `answer/*` pull request is the Owner's own answer and needs no
  verdict: `merge: your answer` when its head's author may answer — the seat matched as the gate matches it, email or
  name — and the commit verifies; `wait: answer not verified here — <why>` when it is signed and your clone cannot
  check it; `wait: unsigned answer` when not.
- **A signed commit this clone cannot verify is no longer told to sign.** With `gpg.ssh.allowedSignersFile` unset or
  missing, or a GPG key not in the keyring, `--check` says *it is signed, but this clone cannot verify: <why> — see
  the signing page*; an unsigned commit is still asked to sign, and the exit is unchanged. *Nothing to do in a clone
  that verifies today; in a fresh clone, set `gpg.ssh.allowedSignersFile` as the signing page shows.*

## 0.17.8 — 2026-09-23

**A vendoring vouches for what it copies** (FM-011). `--vendor` used to skip a missing source file, pin what it found
and report success — from a lone `shoalmark.py` it wrote a PIN of one line and left your old `VERSION` in place.

- **An incomplete source is refused**, exit 4, naming the missing files — nothing is written. `--partial` copies it
  anyway and names the missing files in the PIN.
- **A source that is no release is refused**: it must be a git checkout whose HEAD is exactly at `v<VERSION>`, with a
  clean tree; the refusal names the HEAD and the changed paths. `--allow-untagged` vendors a working copy anyway, and
  the PIN says `untagged <sha>`. *Vendor from a clean clone at the release tag — `git clone --branch vX.Y.Z` — as
  README §6 now shows.*
- **The PIN's first line is a manifest**: `# shoalmark <version> · tag <vX.Y.Z> · commit <sha> · vendored <date> ·
  complete|partial`. Your `--check` checks it — the exact form `--vendor` writes, its tag against its version, its
  version against the copy's `VERSION` — then prints one line, *pinned 0.17.8 from tag v0.17.8*, and warns when the
  copy is untagged or partial. A line in any other form is named in a warning and the copy called *unverified*. A PIN
  without the line (from 0.17.7 or older) says *no manifest — pinned before 0.17.8* and verifies as before.
- The message on success names the tag, and still prints the sections new to your copy.

## 0.17.7 — 2026-09-23

- **A consumer's secret-shape gate read the trailer query as a credential** and refused the vendored `shoalmark.py`:
  the tool asked git to filter trailers by key, a `<name>=<value>` shape in the source. It now reads git's plain
  trailer block and picks `Session:` and `Reviewed:` in Python — the same values, in the same order.
- Nothing to do: no setting, label or command changed.

## 0.17.6 — 2026-09-23

**A seat's commit names its session, and the record knows the session** (FM-024, slice 1). The seat says who may; it
could not say which run — two sessions of one seat are one author in git, and a Reviewer run as a sub-agent of the
author's session looked as independent as any other.

- **`seat.session`, a second per-worktree setting beside the badge.** `git config --worktree seat.session <id>` — the
  harness's session id, its first eight hex characters; `--session new` prints one no row carries. `--init` names
  both settings.
- **The trailer.** `--install-hook` now also writes a `prepare-commit-msg` hook that appends `Session: <id>` to every
  commit made in a worktree with `seat.session` — nothing where it is unset (the Owner's checkout), nothing when the
  message carries one. *A repository with its own hook runner calls `--session-trailer "$1"` from its
  prepare-commit-msg hook; README §6 gives the lefthook line. Run `--install-hook` again to get the hook.*
- **The registry, `<tracker dir>/sessions.md`.** `--session open <id> <seat> "<convened by>" "<scope>" [<worktree>]`
  writes a row and stages it; `--session close <id>` dates its end. A sub-agent's id is `<parent>/<seat>-<n>`:
  when *convened by* carries a session id (eight hex characters, or `<id>/<seat>-<n>`), `--session open` refuses an id
  that does not derive from it — a plain word never names a parent. An id
  is used once; a worktree an open row holds is refused to a second session.
- **The gate, where the registry exists.** A seat's commit — never the Owner's — must carry a `Session:` whose row is
  open and names the author's seat, in a worktree no earlier open row holds; exit 4 otherwise, with one of three
  lines. Judged on the commit being made, the commit at HEAD and every commit a merge brings, each against the
  registry in its own tree. A seat's commit that removes the registry, drops a row or re-opens an ended one is refused
  and judged against its parent's registry: only the Owner removes it. *Nothing changes for your repository until it opens its first session: a tree without
  `sessions.md` is not judged, and neither is any commit made before the file existed.* The pre-commit hook runs the
  session rule on every commit, a tracker staged or not (`--session-check`, cheap: no tracker is read). *With your own
  hook runner, add that line to its pre-commit as well; README §6 has both lines.*
- **Abandoned rows.** An open row with no commit for a day: `--check` lists it, the next `--triage` closes it —
  *closed by the pass of <date>* — and prints it for the pass's paragraph.
- **Verdicts reported, not refused.** A review commit names the tip it judged with `Reviewed: <sha>`. `--check`
  reports each verdict of the last `triage_days` days as *independent*, *same session* (its session root is one of the
  reviewed branch's own commits' — never what the branch merged in from the trunk), *untraced*, or *on trunk* for a
  tip on the trunk's first-parent line. The refusal of a same-session verdict is a later slice, after a week of counts.
- **Seen.** The board's first lines name the open sessions (seat, scope, an abandoned one marked) and count the week's
  verdicts; `--owner` ends with the open sessions by seat. **Labels:** five new — `sessions.open`,
  `sessions.abandoned`, `reviews.week`, `reviews.untraced`, `reviews.trunk` — in English and in `examples/de/labels.yaml`.

## 0.17.5 — 2026-09-23

**One id finds one row, and an empty section says why.** Two things an Owner read as defects on his board, and the
intent he found hard to start.

- **A whole id in the board's search shows that tracker alone.** The search matched each word as a substring of
  about thirty fields of a row, the ids its body links to among them. So an id found its own row **and every row
  that links to it**: `FM-005` showed itself and every row that links to it, on a large board most of the list. A
  query that is exactly one known id (trimmed, any case) now shows that tracker alone, whether or not it is open. A
  partial id (`FM-00`) and a query of several words still match by substring. The full help is the search box's
  tooltip; the placeholder, `search · ~ID`, fits the box at its 200 px minimum. *What links to an id is `~ID`: what its body links to and what links to it, by Markdown link only.
  A story's chapters are the story view. A chapter's `epic:`, a `blocked-by:` or an id in plain text is in neither.*
- **The empty `progress` section says why.** `progress` holds only what a triage pass kept, so until a first pass
  has run it reads 0 beside work in progress. While no tracker carries `triaged:` and `TRIAGE.md` records no pass,
  its line now reads *empty until a first triage pass has run — --triage*. The rule is unchanged. `INDEX.md`,
  `--triage` and the board still agree on what is owed a pass.
- **`--init` gives the intent a way in.** The three lines were bare: `for —` · `so that —` · `never —`. The scaffold
  now opens them with a lead-in: they describe the repository as a whole, what all of it is for, what is true when
  it works, and what no pass or seat may do to get there. Each line carries an example in italics, a whole product
  to overwrite. **The intent a pass prints is what the Owner wrote — only the scaffold's own lead-in and examples
  are left out**, recognised by their exact text, never by italics, bold or length. So an untouched scaffold is no
  intent, one line of his own is that line alone, and an example with one word changed is his. *`--triage` no
  longer prints the template's italic note above your intent. A `TRIAGE.md` you already have is never rewritten;
  README §6 carries the lead-in and the example, and `examples/de/TRIAGE.md` carries them in German.*
- **Labels:** three new labels, `desc.progress.none`, `count.id` (the counter over an id searched alone:
  *1 tracker · <id>*) and `search.help` (the search box's tooltip: the whole help), and `search` shortened to fit
  the box at its 200 px minimum. All in English and in `examples/de/labels.yaml`. *A `labels.yaml` of your own that sets
  `search` keeps its old hint. One without the new labels shows the English words.*

## 0.17.4 — 2026-09-23

**The answer says what it does** — the Owner's one command, and everything around it, met by an Owner on one morning.

- **A load no longer spawns git once per tracker.** `answered-by:` empty or `<you>` is filled from
  `git config user.name` — and the test was *the key is empty*, true of every tracker with no answer at all. On a
  505-tracker corpus that was 504 git processes and 15.2 s of a 16.8 s load; `--answer` pays for a load about four
  times (itself, the checkout hook, the pre-commit gate). The name is now read only where a tracker carries an
  `answer:`, and at most once per run. Measured on the same corpus before and after: **16.4 s → 0.80 s, 504 → 0 calls.**
  Every run that reads the trackers is faster — the gate in your pre-commit hook above all.
- **`--answer` says each step as it starts**, on stderr, flushed: `answering <id> — 1/4 reading the trackers` ·
  `2/4 cutting answer/<id> from <branch>` · `3/4 committing, signed` (your key may ask for a touch; the gate runs) ·
  `4/4 pushing to origin`. Silent until its last line, it was stopped by an Owner who took it for hung. Its last lines
  are unchanged.
- **A failed `--answer` leaves nothing behind.** When the gate refuses the commit — or anything fails after the run has
  written — it restores every tracked path it changed (it begins only on a tree with none), goes back to the branch it
  started on, deletes an `answer/<id>` it cut that carries no commit, and prints what refused it (the hook's own
  output, not git's last line), the answer, and **the command that gives it again**. At 0.17.3 it left the answer
  staged, INDEX.md rewritten and the empty branch checked out, and the next `--answer` refused as a dirty tree.
- **The dirty-tree refusal names the paths.** Where one is a tracker carrying an answer that was never committed — what a
  failed 0.17.3 run left — it says so, prints one command that restores only the tool's leftovers, and the answer to
  give again. *If you have such a leftover from 0.17.3, the refusal tells you what to run.*
- **The board's answer dialog has a second screen.** OK used to disable itself and leave one enabled button, *abort*,
  which read as taking the decision back — and it said *Copied* whether or not anything was. Now OK opens *Sign your
  answer*: the command with *Copy again*, where to run it (the board names the branch it was built from — one
  `git branch --show-current` per board build), what it does in four steps, what success looks like, how to check the
  signature (`git log -1 --format=%G? answer/<id>` prints `G`), the signing page for when it fails — and **Done**, the
  one way out; Esc too. *Copied* appears only when the clipboard said so.
- **Labels:** 22 new — `answer.sign.*` and `answer.done`, in English and in `examples/de/labels.yaml`. **`answer.run` is
  gone** with the line it drove: a `labels.yaml` that sets it is now told it is not a label — delete the line.
  `answer.sign.url` is the signing page the dialog links to; point it at your own if you have one.
- **The seat that acts on an answer can record that it did.** `--clear-ask` drops the three answer lines and writes the
  exchange under `## Asks`; under `[seats]` the gate read any change to those lines as `answer` — the owner's right — and
  refused the principal. A change that removes the lines **and** adds the matching record (same question, answer and
  answered-by) is now the **`ask`** right's move. Removing the answer without its record, or editing its text, is
  still `answer`. *Answers your seat could not clear are still in the front matter: clear them now.*
- **`[seats]` no longer drops a signature `answerers` asked for.** From 0.17.1 `[seats]` alone decides who may answer,
  so `answerers = ["alice signed"]` beside `[seats] owner = "alice"` accepted Alice's unsigned answer and `--answer`
  stopped signing — while the note said `answerers` *still works*. **The gate now refuses that configuration**, naming
  both lines: add `signed` to the seat, or remove `answerers`. Where no seat is spelled like the entry (a name there,
  an email here), every seat holding `answer` stands in for it. `--answer` refuses the same way before it touches
  anything. *A repository with both keys may turn red on vendoring this — that is the point; the fix is one line.*
- **The deprecation note says what is read.** With `[seats]`: `answerers` *is not read for answers here — `[seats]`
  decides … It can be removed.* Without `[seats]`: unchanged, and `answerers` is still removed no sooner than the release
  after 0.17.3.
- **A merge commit is no longer the merger's.** On a clean tree the gate judged HEAD against HEAD~1 — for a merge,
  everything the pull request carried, every answer and close in it attributed to whoever merged. The forge's merge
  identity is no seat and signs with its own key, so `--check` on a trunk went red on every merge that carried a status
  change; shoalmark's own `main` was red this way at 0.17.3. Now a merge is judged by its **own** change — the tracker
  files where it differs from every parent, under the merger — and **each commit it brings** against its own parent,
  under its own author and signature, so a commit made with `--no-verify` or in the forge's editor is still read, and a
  refusal names that commit. The same rule in the pre-commit run of a merge, and when asking whether an answer a merge
  brings in is committed. The brought commits are read only when HEAD is a merge — one `git log`; a merge bringing 20
  commits checks in about 1.6 s. *Merging with a merge commit is what keeps the Owner's signed answers: keep doing it.*
- **Known, not in this release:** an ask the Owner has answered is still offered on the branch he returns to, until the
  merge brings the answer there — and answering it again is refused with advice to delete the branch that carries the
  first answer. Don't. Filed; the way forward is the Owner's to rule, with the rest of the answer flow's shape.

## 0.17.3 — 2026-09-22

- **A consumer one release behind was told nothing had changed.** The version was declared twice — `VERSION`, which
  ships to the copy, and `__version__`, a constant beside it — and 0.17.1 and 0.17.2 moved the file and left the
  constant at `0.17.0`. Both tags shipped that way, so `--version` under-reported on each of them.
- Where that stopped being cosmetic is `--vendor`. It reads `had` from the **consumer's** `VERSION` file and compares
  it against **our constant**: `if had and had != __version__ and changes_since(had)`. A copy pinned at exactly
  0.17.0 satisfied `had == __version__`, so the guard was false and the line that exists to say *what a repository
  takes on by vendoring again* never ran. The copy received 0.17.2's files, was told they were 0.17.0's, and was
  shown neither the `(was …)` clause nor a single changelog section — while the two it was owed were the answer
  gate's correctness fixes. A repository further behind was saved by accident: `had != __version__` held for it, and
  the changelog printed. Being one release behind is what hid it.
- **The version is now the `VERSION` file and nothing else**, read at import. `VERSION` already ships in
  `TOOL_FILES`, so a vendored copy carries it, and the comparison is then between the consumer's file and ours — the
  artifact actually being copied — rather than between a file and a constant that happened to agree with it. Two
  checks pin it: that the version named is the version that lands in the copy, and that the file and `__version__`
  cannot disagree. v0.17.2 is not re-cut; the fix goes forward.
- **The `answerers` deprecation never reached the repositories it was for.** The note was guarded on
  `ANSWERERS and SEATS`, so it spoke only where *both* keys were present — a repository already part-way through the
  migration. One still wholly on `answerers`, which is the entire population the deprecation addresses, heard
  nothing, and the note it never saw was the only thing scheduling the key's removal. Dropping `answerers` on that
  promise would have broken exactly the repositories that were never warned: with no `[seats]`, `may_answer()` falls
  back to `answerers`, so the key's removal refuses every answer and takes `--answer` with it.
- The guard is now `ANSWERERS` alone — any repository carrying the key is told, whether or not it has `[seats]`; one
  on `[seats]` with no `answerers` is still never warned about a key it does not use. **The removal clock restarts:
  `answerers` is removed no sooner than the release after 0.17.3.** That is the first release whose note reaches the
  affected repositories, so the clock starts there — and the note carries the version rather than *"the release after
  this one"*, which prints unchanged in 0.18 and every release after it and would restart the countdown each time it
  was read. Three checks, one per configuration.
- Both were reported by an outside repository vendoring the tool — the first found by reading `--vendor`'s guard, the
  second on the day that repository moved onto `answerers` and noticed the silence. Neither is visible from inside
  this one: it has `[seats]` and no `answerers`, and it is never its own consumer.

## 0.17.2 — 2026-09-22

- **The gate refused an answer as somebody else's unsigned commit — the answerer's own.** Who set a front-matter line
  is read from the version control system, and under git the reader asked `git log -S <key>:`, a **substring** search
  over the whole patch. A tracker's body discusses its own keys: the sentence *"an `answer:` counts only from the
  account it is filed from"* is written into the very tracker that rule governs. The pickaxe found the commit that
  wrote that **sentence** and named its author as the one who filed the answer.
- The second test had the same shape. *"Is this line committed yet?"* was `key not in <the file at HEAD>` — and with
  the sentence in the body at HEAD, a line that was staged and had never been committed read as committed. Together:
  the answer was attributed to the prose commit, and then judged as if that commit were the answer's.
- **The reader anchors to the line.** Git's `-G` runs its regex over each changed line with the `+`/`-` stripped, so
  `^<key>:` matches only a commit that changed the front-matter line itself; `--full-history` stays (0.17.1), and `-m`
  stays out. The committed test is now *"no line at HEAD starts with the key"*. A commit that rewrote the line's text
  still counts — the setter is whoever wrote the line the file carries now.
- **`--answered` had it too.** The commit that cleared an ask was found with `-S "ask:"`, so any later edit of a body
  that mentions `ask:` became *"acted on"* and put a tracker cleared long ago back on today's agenda. Same anchor.
- **The pattern is the same one on every platform.** `-G` compiles a POSIX *extended* regular expression, and git
  carries a different engine depending on where it was built. Escaping the key with Python's `re.escape` would send
  the space in `next: owner` as `\ ` and the hyphens in `kind-of-problem:` as `\-` — and a backslash before an
  ordinary character is *undefined* in ERE: every engine happens to read it as the literal today, none of them
  promises to. `line_regex()` builds the pattern for both readers and escapes only what ERE actually reserves, so git
  is handed exactly `^next: owner`. Two checks pin the command line the tool sends, not the answer it gave on the
  machine the suite ran on.
- `--answered` gets **`--full-history`** as well, for the reason the one reader has it: an ask cleared, re-asked and
  cleared again on a branch merges to a file byte-identical to one the trunk already had, and git's default
  simplification walks past the whole branch.
- Under Subversion nothing changes: `svn blame` was always line-wise. Four checks pin the anchoring, each shown to
  fail when the substring search is put back.

## 0.17.1 — 2026-09-22

- **Two asks the Principal had re-asked were shown to the Owner as *"sent back — not for you"*.** The seat that sets
  a line is read from the version control system, and `line_author` asked git for it with `git log -1 -S` — which runs
  under git's **default history simplification**: a merge TREESAME to its first parent is followed down that parent
  alone, and the branch it merged is never walked.
- Why it bit here: a branch that moves a line away and back — `next: owner` → `review` → `owner` — merges to a file
  byte-identical to the one the trunk already had. Git skipped the branch and answered with the commit *before* it, so
  the gate read the re-asked trackers as authored by a seat that holds no `ask` right, and the queue hid them.
- The one reader now passes **`--full-history`**, which follows every parent of a merge. Not `-m`: that splits a merge
  against each parent, and a line that arrived only through a branch would then match on the merge itself and name the
  merger as the seat that wrote it. Both are pinned by a check. Under Subversion nothing changes — `svn blame` names
  the revision that last touched the line and never simplified anything.
- **A repository that had moved to `[seats]` could not answer at all.** 0.17.0 says `answerers` is the old name for
  the owner seat's `answer` right, but the answer gate and `--answer` still read `answerers` alone: with `[seats]` and
  no `answerers`, every answer was refused as *"an answer, but `answerers` names nobody"* — and `--answer`, the only
  way in, refused before it cut the branch. **Who may answer is now read in one place, `may_answer()`:** with
  `[seats]` it is every seat that holds `answer` (the built-in `owner`, or any name `[rights]` gives it), matched on
  the identity the version control system reports and asked to sign where the seat says `signed`; `answerers` is
  consulted only where there is no `[seats]`, and its deprecation note is unchanged. A `[seats]` table with no
  `answer` right now says *that*, instead of naming a key the repository no longer has.

## 0.17.0 — 2026-09-22

**An ask reaches the Owner only through the gate** — the Owner, on the shadow week's first day: *"without enforcing
this kind of rules my gut feeling tells me that this process will break as soon as we let other CLI agents into the
system."* Everything the ask flow assumed an agent had read in `AGENTS.md` is now held by `lint`, which the pre-commit
hook, `--check` and every board build already run — and by the Owner's queue itself, which lists only what passes:

- **No ask without a recommendation.** `next: owner` wants `ask:`, `ask-kind:`, `ask-since:` and `ask-proposal:`; the
  refusal names the id and every key that is missing. A question with no recommendation moves the decision and none of
  the work.
- **One question.** One `?`, at the end, at most 300 characters. At most five `ask-options:`, 120 characters each, none
  of them twice. **No duplicate question:** an ask whose text matches another open one — lower case, whitespace
  collapsed, trailing punctuation dropped, and *exactly*, never fuzzily — is refused, naming the other id.
- **Draft → review → owner.** An `ask:` with `next: review` is a draft: any seat writes it, it needs no proposal, and
  the Owner never sees it. The Principal rewrites it, orders the options and sets the proposal, the date and
  `next: owner`.
- **The third layer: `owner_queue` lists only asks that pass.** One that got in another way — a merge, `--no-verify`,
  an agent that never ran the gate — is shown apart on the board and in `--owner`/`--standup` as *"N asks sent back —
  not for you"*, with the reason. The Owner never reads a malformed question as a question.
- **`[seats]` and `[rights]`: who is at the keyboard, and what that seat may change.** Four rights, each a front-matter
  transition the gate sees in a diff — `answer` · `ask` · `close` · `triage`; four built-in names — owner, principal,
  reviewer, implementer; any other name says so in `[rights]`, and a fifth right word is refused by name. The identity
  is the version control system's, never the file's: git's author email (with `signed`, the commit must verify under a
  key trusted for it — the answerers' own verifier, not a second one), or on Subversion the account its server
  authenticated, where `signed` is refused as meaningless. Absent `[seats]`, nothing changes. `answerers` keeps working
  as the old name for the owner's `answer` right — a deprecation line in the gate's output, never a refusal; it goes in
  the release after this one.
- **Clearing an ask keeps the record.** A commit that drops an answer without the exchange in the body is refused;
  **`--clear-ask <id> <next move>`** moves it under `## Asks` (date · question · answer · answered-by, newest last),
  clears the lines and sets the move. `--answered` now also reports what a seat acted on since the last standup, by the
  commit that cleared the ask.
- **The bottleneck line.** Past five asks, the board's first line and `--owner` say *"you are the bottleneck — N asks,
  M trackers held up"*. Not a tracker's problem: his.
- **Two things `--answer` could not say:** an `answer/<id>` branch that exists and does not carry the ask is refused
  instead of switched to, and an ask that is not its own front-matter line gets a refusal instead of a traceback.
- The standup's *not said which kind* group is gone — `ask-kind:` is now one of the four lines an ask carries, so such
  an ask never reaches a sitting. `[headings]` gains `asks`, the body section an exchange is moved into.
- **Cost:** the rules that need a version-control call are asked only of what a commit stages (`--check` asks them of
  everything), and with `[seats]` absent they make no call at all.
- **Every git call the tool makes about its own root is now immune to the hook's environment.** Git exports `GIT_DIR`,
  `GIT_WORK_TREE`, `GIT_INDEX_FILE` and `GIT_PREFIX` into a hook and they override `cwd`, so a pre-commit run answered
  for the repository being committed to: *last worked on* read the wrong log, and the suite built its scratch
  repositories inside the wrong repository. `nested_git_env()` existed for this and was used on two calls; it is on all
  of them now.

## 0.16.0 — 2026-09-22

**The answer, redesigned by the Owner** — *"human users reject any friction"*:

- **Two buttons, accept · reject, and a dialog.** It shows the whole ask with its context — the question, the seat's
  proposal, what it holds up, how long — so the Owner can look and abort. *Accept* offers **the ask's options**, one
  radio each, and last **Other:** with a box; *reject* requires the reason and how to reword. OK yields **one command**.
- **`--answer <id> accept|reject ["text"]`** — the Owner's one command: it cuts `answer/<id>` from the branch that
  carries the ask, writes the three lines with his git name, commits **signed**, pushes, and reports. It refuses before
  touching anything when it cannot end in a verified answer: no signing key, a dirty tree, a rejection without a reason,
  an ask that is answered already, an author the environment would impose over `user.name` — and after the commit, a
  signature the gate would refuse is never pushed. A browser cannot sign; the dialog decides, the terminal signs.
- **The answer is ONE front-matter line.** Every run of whitespace in the text collapses to one space: a newline would
  close the line and the fragment after it would be read as the next key. A long answer goes in the body, as before.
- **`ask-options:` · `ask-proposal:`** — an ask offers its choices as one line, `a | b | c`, and the proposal is the one
  the seat **recommends**: it is offered first and marked, and where options are named the gate refuses a recommendation
  that is not one of them. A proposal alone is a list of one. Whatever is picked goes into the command verbatim.
- The board no longer opens a forge editor, needs no forge, and has no `accept with change` button.

## 0.15.1 — 2026-09-22

What the Owner's first real answer found, in order:

- **The pre-commit run refused every first answer** — it checked "is the answer committed?" before the commit
  existed. Now the pre-commit run reports the answer as *pending*; author and signature are verified on the commit,
  by the next run and by `--check`.
- **`answered-by:` need not be typed:** left empty or as `<you>`, it is the committer's `git config user.name`.
- **The board shows how to answer with each row, before any click** — which file, which branch, which commit.
  Any dash after `accepted` / `rejected` is fine; a long answer goes in the body under a heading, one line in front.
- Named, not yet built: `--answer <id> accept|reject [text]` — one command that cuts the answer branch, writes the
  lines, commits signed and pushes. The Owner: *"human users reject any friction."*

## 0.15.0 — 2026-09-22

**An answer counts only from the account that gave it** — the pre-mortem's rule, enforced:

- **`answerers = ["name"]` in `shoalmark.toml`** names who may answer. Empty, nobody may: every answer is refused with
  that message. A seat cannot add itself unseen — the change is in the same diff as anything it would allow.
- **The gate reads who committed the `answer:` line from the version control system**, never from the file: git's
  author, or Subversion's server-authenticated one (`svn blame`). Uncommitted, or committed by someone else: refused.
- **A git author is only a string — `"name signed"` makes the commit prove it.** The commit that carries the answer
  must verify (`%G?` = G, GPG or SSH) *and* the identity the key is trusted for must be the author's email: a good
  signature under a trusted key still says nothing about whose name is on the commit. Name-only entries under git get
  a note that the identity is unverified. Subversion needs no signature: its server already authenticated the commit.
- The configuration reader learned one shape: `key = ["a", "b"]`, strings only.
- The board's answer buttons: GitLab's editor too (`/-/edit/`); with no forge configured, the file name and the commit
  command are shown instead.

## 0.14.0 — 2026-09-22

**The Owner answers an ask in his own commit** — chat is a conversation, git is the record:

- **`answer:` · `answered:` · `answered-by:`** in the ask's tracker, written by the Owner: `accepted`, `accepted — <his
  change>`, or `rejected — <why, and how to reword the ask>`. The commit's author is the proof; the field is the label.
  The gate wants all three lines, and a question to answer. An answered ask leaves his queue.
- **On the board, each stated ask carries three actions — accept · accept with change · reject.** A click copies the
  three lines to the clipboard and opens the file in the forge's editor under the viewer's own login (`blob` names the
  forge; nothing else is needed — no server, no token, and the seat that asked is nowhere in the path).
- **`--answered`** — the seat's side: what the Owner answered and nobody has acted on yet.
- Four labels (`answer.*`); `examples/de/labels.yaml` has them.

## 0.13.0 — 2026-09-21

**What needs the Owner comes first** (FM-005; three outside agents and one real queue agreed on this and on little else):

- **`ask:` · `ask-kind:` · `ask-since:`** — what is asked of the Owner, as one sentence he can answer; its kind
  (`ruling` · `action` — hands only he has · `determination` — evidence could settle it · `ceremony` — a button);
  and since when. With `next: owner`. Optional: nothing that exists turns red.
- **The board's first words are the answer:** *waiting for you: 2 · oldest 3 days · holding up 2 more*, then each
  question — oldest first, with its kind, its age and what it holds up, transitively — above the path and the table.
  An ask never stated is shown as exactly that.
- **`--owner`** — the same as a digest; `--next` ends with it. **The contract asks a session to end its last message
  with it:** a board has to be opened, a message arrives.
- **`--standup`** — humans have office hours, agents have budgets: the agenda of the Owner's one sitting, by kind,
  and inside a kind what frees the most first. **`--standup FILE.ics`** writes the recurring calendar invite
  (weekdays at `standup = "09:00"`, for `standup_minutes`).
- Nine new labels (`waiting.*`, `ask.*`); `examples/de/labels.yaml` has them in German.

## 0.12.1 — 2026-09-21

What three outside agents hit in their first twenty minutes (FM-004):

- **`--next` answers before any pass has run:** open work, work in progress first, whose move each is, and what
  waits for the Owner. A pass adds the order; it is no longer the price of being told anything.
- **`--new KEY-037 "title"` takes a free id of your choosing** — a project that already numbers its work keeps its numbers.
- **`<tracker dir>/TEMPLATE.md`, if there is one, is the template** — a repository's language and sections.
- The contract names the repository's own `[headings] state`; `--init` writes no `.gitignore` outside git;
  `--new` files one tracker and its help says so.
- `examples/de/`: a complete German start — `shoalmark.toml`, `TEMPLATE.md`, `TRIAGE.md`, `labels.yaml`, and a picture of the board.

## 0.12.0 — 2026-09-21

- **Runs on Windows, and with Subversion — proven in CI** on Windows, Linux and macOS (Python 3.9 and 3.12), both
  suites, Subversion installed on each, the board rendered in a browser on each.
- **Subversion:** the root is found by `.svn` too; a pass's *last worked on* comes from one `svn log`; `--init` sets
  `svn:ignore` for the board (no `.gitignore`) and writes a contract that says the true thing — **run the tool before
  `svn commit`**: Subversion's command line has no client-side hook. `--install-hook` sets `tsvn:startcommithook`
  and `tsvn:precommithook`, so **TortoiseSVN** writes `INDEX.md` before its commit dialog lists the files and
  refuses a violation (it asks the user once). For a gate nobody can skip: `--check` from the server's pre-commit hook.
- **Windows:** messages, hooks and the contract say `python`, not `python3`; a cp1252 console no longer crashes a
  run; every written file is UTF-8 with `\n` on every system; `--print-written` prints `\n` and forward slashes (a
  git hook on Windows fed `git add` a name ending in a carriage return); a deriver is run by this interpreter.
- **A PIN survives line-end conversion** (git's `autocrlf`, `svn:eol-style`): hashes are taken over `\n` text.
  Vendor again to get a PIN made this way.

## 0.11.0 — 2026-09-21

- **A repository that is not in English: `[headings]` in `shoalmark.toml`** names the seven sections the tool reads
  and writes — `state`, `why`, `done`, `log` in a tracker; `intent`, `path`, `passes` in `TRIAGE.md`. `--new` and
  `--init` write them; the gate and the triage pass read them. The English names stay understood, so a repository
  can change language a file at a time. They are configuration and not a label because the gate depends on them —
  what the gate says stays a function of the repository alone. **No table, no change.**
- A pass under *Passes* is a paragraph that carries its date (it always was, by the contract) — the template's notes
  are told apart by that, not by their English words.

## 0.10.0 — 2026-09-21

- **The board has a light / dark button**, in the header: `◐ auto` → `light` → `dark`. It switches every theme's
  `@media (prefers-color-scheme: …)` rule on or off by hand, so **a brand needs no change** — provided its dark colours
  sit under that rule, as the starter's do. The choice is kept in the viewer's browser (the board still works where
  storage is refused); printing is always light. Three new labels: `scheme.auto`, `scheme.light`, `scheme.dark`.

## 0.9.0 — 2026-09-21

- **A repository's brand has a folder of its own: `<tracker dir>/brand/`** — the same name the organisation's place
  has (`tools/shoalmark/brand/`). **Move `theme.css`, `logo.svg` / `logo.png` and `labels.yaml` there**: left loose
  beside the trackers they are no longer read, and a warning says so.
- **A path in a `theme.css` is written relative to that file**, as an editor resolves it, and the tool re-bases it onto
  the page — so `url("fonts/mine.woff2")` finds `brand/fonts/mine.woff2`, and an `@import` or a font now works from the
  organisation's and the person's place too. **If your theme imports something, its path changes** (one `../` more,
  from inside `brand/`).

## 0.8.0 — 2026-09-21

- **A board anyone can brand — three optional files, no setting** (README §9). `theme.css` (colours, fonts),
  `logo.svg` or `logo.png` (the header and the browser tab), `labels.yaml` (every word of the board, flat
  `key: value` — a German board is this file). The same names in three places, the later one winning:
  `tools/shoalmark/brand/` (the organisation — `--vendor` copies and pins it), beside the trackers (the repository),
  `~/.config/shoalmark/` (the person). **Only the git-ignored board reads them** — `INDEX.md` and the gate are the same
  whoever runs them.
- `--brand` says which place gave the board its theme, logo and labels; `--brand DIR` writes a commented starter.
- The board shows the repository's `name`, a `tagline` and a `footer` (both labels, both empty by default), and
  prints in the light palette.
- **If you already have a `theme.css`:** it is now its own stylesheet instead of being appended to the tool's, so
  `@import` and `@font-face` work in it — and a theme whose `@import` is missing is left out whole, with a warning,
  because a colour mapped onto a missing variable is invalid, not the default.
- A theme that is hard to read, an oversized logo and a mistyped label are warnings, never failures.

## 0.7.1 — 2026-09-21

Found by an independent review of the first port onto this tool. **If you have a deriver, read the first item.**

- **A deriver no longer sees the environment, and is told things on stdin.** It now receives `mode`
  (`write` · `check` · `board` · `read`) and `flags` — whatever was typed as the new `--derive-flag NAME` on that
  run — and runs with `PATH`, `HOME` and the locale only. A deriver that took an override from an environment
  variable let a stray `export` in the committing shell rewrite derived cells and stage them, exit 0. **Move any
  such switch to `flags`.** `mode: board` is how a deriver knows it may stand a guard down: nothing that run
  produces can be committed.
- A deriver that does not answer within 60 s is refused; it used to hang the gate for as long as it liked.
- **A vendored copy whose `PIN` was deleted is refused.** It used to pass, silently, with its integrity check off.
  Messages about the pin name a repository-relative path.
- `--help` names the command the repository teaches (`SHOALMARK_CMD`). The write log says how many trackers are
  `In Progress` and how many files the deriver generated.
- Two behaviours the hook contract rests on have checks again: `--print-written` still names its paths under a lint
  while exiting 4; `--check --print-written` writes and prints nothing.

## 0.7.0 — 2026-09-21

- **Licensed under `Apache-2.0 OR MIT`, at your option.** It was *proprietary, no licence chosen*. `LICENSE-APACHE`,
  `LICENSE-MIT` and `NOTICE` ship in the vendored copy, pinned like the rest. A repository that vendors shoalmark may
  use, change and redistribute it under either licence; a copy edited in place still refuses itself — that is the
  tool's own integrity check, not a licence term: re-vendor, or write a new `PIN`.
- `--next` prints the links in the current path as their labels.

## 0.6.1 — 2026-09-21

- **Fixed: `epic <ID>` and `merge <ID>` verdicts were refused in a repository whose ids are not `FEAT-`/`BUG-`.** One
  pattern in the verdict parser still named that pair; it reads the configured prefixes now. Found by checking the
  README's verdict table against the tool.
- **`README.md` is written for the agent that uses the tool, and ships in the vendored copy** (pinned like the rest):
  start · file · stop · triage · what to do when the gate refuses · install · the deriver's JSON · working on the tool.

## 0.6.0 — 2026-09-21

- **The tool is called `shoalmark`** — it was `fathom-mark` until here. The file is `shoalmark.py`, the configuration
  `shoalmark.toml`, the vendored directory `tools/shoalmark/`, the environment variable `SHOALMARK_CMD`.
  **To move a repository:** vendor into `tools/shoalmark/`, delete `tools/fathom-mark/`, rename `fathom-mark.toml` to
  `shoalmark.toml`, run `--init` and `--install-hook` — a contract block and hooks written under the old name are
  recognised and replaced, never left stranded. Tracker ids do not change: an id never does.

## 0.5.0 — 2026-09-21

What the exploration of the first real port forced — each item answers a measured difference
(`docs/work-tracker/evidence/FM-001/port-rd.md`). All of it is the deriver's output or a convention; no setting.

- **One model, two renderings.** `_index` and `_board` say which derived values `INDEX.md` prints and which the board
  shows — default: all. Every derived value stays a view, a fact and a search word on the board.
- **A value may be a pair, `[value, display]`.** The value groups, sorts, searches and is what `INDEX.md` prints; the
  display form is for the board's cells (`→ 0.16.x`, `0.16.4 ✓`).
- **`_notes`** — paragraphs for `INDEX.md`'s header. **`_needs`** (per tracker) — what open work still needs, shown
  with the core's own marks on the ranked table and the board.
- **A group header on the board sums its rows up by the board's columns.**
- **`theme.css` beside the trackers** is appended to the page's style — a repository's own palette and fonts.
- **`FATHOM_MARK_CMD`** — a repository that wraps the tool is named by its own command in every message.

## 0.4.0 — 2026-09-21

- **One seam, by convention — a deriver.** If `<tracker dir>/derive` exists and is executable, the core runs it first,
  on every run: every tracker's id, status, file and front matter go in as JSON on stdin; JSON comes back on stdout.
  `{"<ID>": {"Column": "value"}}` adds columns to `INDEX.md` and the board, and each is also a view on the board ·
  `_keys` adds front-matter keys to the schema gate (never redefines one) · `_problems` are counted with the core's ·
  `_files: {path: text}` are other generated files — the deriver has no side effects; the core writes them, lists them
  under `--print-written` and counts them as drift under `--check`. A non-zero exit — a crash included — **refuses the
  run before anything is written**. Nothing derived is stored, so nothing derived can be stale. No setting.
- **A repository without a deriver pays nothing**: same `INDEX.md`, byte for byte.
- Proven before it was merged, against a 501-tracker corpus: `docs/work-tracker/evidence/FM-001/seam-bprime-rd.md`.

## 0.3.0 — 2026-09-21

- **Runs on Python 3.9** — the Python that ships with macOS. The configuration is read without `tomllib`; the
  subset is what `--init` writes (`[table]`, `key = "text"`, numbers, `true`/`false`, comments).
- **`--init` writes the agent contract** into `AGENTS.md`, between markers it owns (your text outside them is
  kept), and a three-line `CLAUDE.md` router if there is none. Run `--init` again after vendoring to refresh it.
- **`--next`** — the cold-start question: the ranked work in order, each with its next move and what is true now.
- **`--install-hook`** — plain git hooks; no hook runner needed. A hook that is not fathom-mark's is left alone.
- **`--vendor` refuses to overwrite a copy that was edited in place**, and prints what changed since the
  version it replaces.
- `--related` skips German stop words. The triage rules say *harm to people who use it today* where they said
  *harm in production*. The board's palette is neutral.

## 0.2.1 — 2026-09-21

- An unfilled `TRIAGE.md` is no longer printed as if it were a path. An INDEX row shows the hook without its
  quotation marks. A filename's slug ends on a word, is capped at 60 characters and transliterates umlauts.
  `--related` reads words in any alphabet. A tracker's own id in its own heading no longer links to itself.

## 0.2.0 — 2026-09-21

- **One id space per repository, keyed by the project** (`--init --key MSR` → `MSR-001`). `--new "title"` needs
  no prefix where there is one. `bug` joins the tag vocabulary. Branch names may carry ids of any length.

## 0.1.0 — 2026-09-21

- The core: a front-matter schema and its gate, a filing looks first, the triage pass, the read-only board.
