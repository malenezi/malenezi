# Backup and rollback

## What protects production

- Production is the `master` branch on GitHub, served by GitHub Pages.
- Tag `production-2026-12-20` marks the production commit (`a9e4d32`) that this work started from.
- All new work happens on branch `platform-v2`, in a separate working copy. The production working copy on the owner's computer is not touched.
- Nothing is merged into `master` until the preview has passed `_docs/ACCEPTANCE.md` and the owner has approved the first release.

## Before the launch merge

1. Push the tag: `git push origin production-2026-12-20`.
2. Create a second tag on the then-current `master` if it has moved: `git tag production-pre-launch origin/master && git push origin production-pre-launch`.
3. Download a zip of `master` from GitHub and keep it outside the repository.

## Rolling back after launch

Fast path, keeps history:

```
git checkout master
git revert -m 1 <merge-commit>
git push origin master
```

Full restore to the pre-launch state:

```
git checkout master
git reset --hard production-pre-launch
git push --force-with-lease origin master
```

GitHub Pages republishes within a few minutes of either push.

## After a rollback

- Medium canonical links set to new URLs will point at pages that no longer exist. Clear them in each story's settings, or restore the pages.
- Redirect stubs (`myblog/`, the `_arabic.html` pages) return to their old content automatically.
- Record what failed in `_docs/ACCEPTANCE.md` before trying again.
