# Scene cards
White cards with a picture, a name and a sentence. Used for "Why Astro", "Why Next.js" and "Sound familiar?" on AI MVP cleanup.

**Markup** `<SceneCards items={[{ name, text, picture }]} />`; `picture` is the data of a `<Scene>`.

**Layout** three in a row, two up to 1080px, one up to 760px. On a Mist section. The picture is inset by `--card-media-inset`.

**Accessibility** each picture is one image with a text alternative.
