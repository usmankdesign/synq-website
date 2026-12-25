# Contributing and version control

## Branches and commits
- `main` always matches what is approved for the live site.
- Work on a branch: `ds/{topic}` for design-system work, `page/{name}` for page work, `fix/{topic}` for bugs.
- One concern per commit. Say in the message whether it changes visuals: "(no visual change)" or "(visual: approved by Usman on DATE)".

## Versioning
The design system follows semantic versioning in `VERSION` and `CHANGELOG.md`:
- **Patch** (1.0.x): documentation, refactors with zero pixel difference.
- **Minor** (1.x.0): new tokens, components or variants that leave existing pages unchanged.
- **Major** (x.0.0): any change to an approved visual (token values, component looks, breakpoints).

Tag releases `ds-v2.0.0`, `ds-v2.1.0`… on `main`, and tag each approved visual baseline `approved-X.Y.Z`.

## Change process
1. Open a branch and describe the change.
2. For visual changes, get Usman's approval first, with before and after screenshots from `tools/snap.py` and the `tools/diff.py` report.
3. Run the full QA suite (see `design-system/implementation.md`).
4. Update docs: the token changelog for token edits, the component doc for component edits, `exceptions.md` if you add or resolve an exception.
5. Bump `VERSION` and add a `CHANGELOG.md` entry.
6. Merge to `main`, tag, then update the live site.

## Review checklist
- [ ] No literal design values added to `css/`
- [ ] Tokens use the right layer and naming pattern
- [ ] No component CSS copied into a page file
- [ ] Screenshot diff is 0, or the change is approved
- [ ] Hover, focus and behaviour checks pass
- [ ] Reduced motion and keyboard focus still work
- [ ] Docs, changelog and version updated

## Deprecation
1. Mark it: add `/* deprecated X.Y: use --new-token */` beside a token, or a "Deprecated" line at the top of a component spec, and log it in `token-changelog.md` or `CHANGELOG.md`.
2. Keep it working for one minor version, with nothing new using it (`lint_tokens.py` and review).
3. Remove it in the next major version, with the migration in `CHANGELOG.md`.
