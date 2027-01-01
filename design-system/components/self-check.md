# Self check
Signs to tick and, beside them, what the answer means: the likely cause, the first step, the time and the price. Used for "Sound familiar?" on AI MVP cleanup.

**Markup** `<SelfCheck legend signs={[{ name, text, urgent }]} unit results={[{ id, name, text, facts, cta }]} source />`. `id`: `none`, `few` (one or two), `many` (three or more), `urgent` (a sign marked `urgent` is ticked, whatever the number).

**Behaviour** every result is in the page; a small script shows the one that fits. Nothing is stored or sent.

**Layout** the signs in two columns on the left, the answer on black on the right; one column up to 1000px.

**Accessibility** a named group of checkboxes, each card is the label. The answer is a polite live region.
