# Fact table
Short facts in words, side by side: platforms across the top ("Framer, Webflow or code?"), or a project, our pick and the reason ("How we choose"). On the development pages.

**Markup** `<FactTable label corner heads={[{ name, marks }]} rows={[{ name, on, cells: [{ text, marks }] }]} own="This page" note={{ text, href, label }} />`. `marks` are platform ids for `<PlatformLogo>`. A page with the Astro mark holds `<AstroFlame />` once (ServicePage does it).

**Look** the choice table's darker gray header over light gray rows. `own` puts the first option in white with a tag; `on` marks the rows that the page is about. Checks without words are the choice table; Synq beside other ways to work, on black, is the compare table.

**Small screens** up to 760px every row is a block: its question, then each fact beside the name of its column. Nothing scrolls sideways.

**Accessibility** a real table with a name, column headers and row headers. The logos are hidden from screen readers, the names stand beside them.
