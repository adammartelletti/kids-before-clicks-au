# Working on Kids Before Clicks Australia

Read [BRIEF.md](BRIEF.md), [TODO.md](TODO.md) and [README.md](README.md) first. The founder wants work committed regularly and kept public. A public commit is visible immediately after push, including draft text and previous versions.

## One task at a time

- Take the assigned ID. If none is assigned, choose the first ready item without an existing assignment, branch or completed deliverable. Check the remote and local work before starting. One coordinator owns the queue and shared files.
- Work in the assigned checkout. For an independent checkout use a branch named `work/<id>-<short-topic>`. Never switch branches under another worker in a shared checkout. In a shared workspace use only your assigned paths and commit by explicit path. Do not stage other people's edits.
- Research and content tasks write to `work/<ID>/` only. Include a public-safe README with the proposed text, source links and access dates, limitations, suggested placement, checks and open decisions. Keep the generator, homepage and public output with the integration owner.
- Verify current legal, safety and product claims with primary sources. Record provider, product edition, jurisdiction, scope, dates, evidence type and unanswered questions. Link to sources instead of republishing restricted reports. Use public documents and authorised demonstration data. Never seek access to real children’s information or test third-party systems for weaknesses.
- No children’s personal details, contact lists, credentials, analytics exports, screenshots of accounts or incident material in Git, issues or PRs. Stop and flag unexpected sensitive data privately. Do not publish accusations, unreviewed legal conclusions or identifiable stories.

## Save each meaningful checkpoint

1. Inspect `git status --short`, the current branch and remote. Check the files for private material, including metadata and embedded links. Run the README checks for site changes. Inspect the rendered result where available and record any missing verification.
2. Stage only intended paths. Review `git diff --cached --stat`, `git diff --cached --check` and the actual patch. Commit each coherent, tested change with the task ID. Push to the public origin on the assigned branch. Never force-push. If permission or connectivity blocks a push, preserve the local commit and report the exact status.
3. Confirm the remote branch SHA matches the local commit. Return the commit link, changed paths, sources, checks, remaining risks and whether production changed. The coordinator updates TODO when integrating. A pushed branch, a merged change, a deployed page and an indexed URL are four different states.

## Integration and release

Use the README build steps. Review generated changes alongside sources and ensure public contains only site files. Confirm the Netlify target is kidsbeforeclicks.au before any authorised deployment. Verify normal DNS, HTTPS, the deployed content and affected interactions after release. Keep the previous deployment identifier for rollback.

This queue authorises public repository work. It does not restart outreach, authorise social posting, change account or DNS settings, lodge forms, spend money or grant production access. Use the founder’s current instructions for those actions.
