# Audit report
An example of the report a code audit ends with. On top the verdict as one bar: parts to keep, repair and rebuild. Below, findings to choose from, each in words for founders or for developers. Used for "What the audit hands you".

**Markup** `<AuditReport title example legend readers calls labels findings />`, from `report.sheet` in the page's data. Up to five findings; a sixth needs its selector in the stylesheet.

**Behaviour** radio buttons and CSS `:has()`, no script. All findings are in the page for readers, search and AI, and lie on one another, so the report keeps its height.

**Look** white for keep, yellow for repair, black for rebuild, always with the word.

**Accessibility** two named groups of radio buttons; arrow keys change the finding. The tag says "Example", because the app in it is made up.
