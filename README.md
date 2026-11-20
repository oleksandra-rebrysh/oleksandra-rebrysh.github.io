# Oleksandra Rebrysh — personal site

Static site. No framework, no build step needed to *view* it — only to regenerate
the pages after you edit the text.

## Open it

```
cd site
python3 -m http.server 8000
```

then open <http://localhost:8000/>. The root `index.html` redirects to `en/about.html`.

(Opening the files directly with `file://` also works, but the light/dark choice
is not remembered between pages that way. Use the little server above.)

## Structure

```
index.html              redirect to en/about.html + links to all languages
en/ uk/ es/ it/ de/ fr/ sv/
    about.html research.html experience.html cv.html
    skills.html publications.html contact.html      ← generated, do not edit by hand
assets/
    css/theme.css       colours only: light tokens in :root, dark in [data-theme="dark"]
    css/base.css        reset and typography
    css/layout.css      header, hero, sections, footer, language picker, AI notice
    css/components.css  cards, figures, tabs, timeline, skill grid, CV blocks
    js/theme.js         light/dark toggle, remembered in localStorage
    js/nav.js           marks the current page in the menu
    js/lang.js          the language selector
    img/                your photos go here (portrait.jpg)
    cv/cv.pdf           PLACEHOLDER — replace with your real CV, keep the file name
templates/page.html     the shared page shell
content/en.py           the master text — English
content/uk.py es.py it.py de.py fr.py sv.py        translations
build.py                regenerates every html file
check.py                lists anything not yet translated in a given language
```

## Editing the text

Edit `content/en.py` (English is the master), then:

```
python3 build.py
```

Each translation file is a list of pairs: English on the left, the translation on
the right. Nothing but visible wording lives there, so a translation can change the
words but can never break the page layout or a link.

```
python3 check.py uk es it de fr sv
```

prints, per language, any key that no longer matches the English text and anything
still showing in English. Paper titles, author lists, instrument names and journal
references are deliberately left in English.

After editing English, run `check.py` — sentences you changed will show up as
"left in English" for each language until you update them there too.

## Languages

| folder | shown in the picker as | state |
|--------|------------------------|-------|
| `en`   | English                | master |
| `uk`   | Українська             | to check manually |
| `es`   | Español                | to check manually |
| `it`   | Italiano               | to check manually |
| `de`   | Deutsch                | AI notice shown at the top |
| `fr`   | Français               | AI notice shown at the top |
| `sv`   | Svenska                | AI notice shown at the top |

German, French and Swedish carry a line at the top of every page saying the
translation was made with AI and asking for corrections at arebrysh@gmail.com.
To remove that line once a language is checked, set its flag to `False` in the
`LANGS` dictionary in `build.py` and rebuild.

To add a language: copy any translation file, translate the right-hand sides, add
the code and its own-language name to `LANGS` in `build.py`, rebuild.

## Before you publish

- `assets/cv/cv.pdf` — replace the placeholder.
- `assets/img/portrait.jpg` — add a photo and replace the portrait block in
  `content/en.py` (search for `class="portrait"`).
- Anything in grey italics on the page is a placeholder: search `class="ph"` in
  `content/en.py`.
- Your institutional email appears in `foot_right` and on the Contact page
  (`mailto:you@inaf.it`) — in every content file.
- The three photographs are ESO images, CC BY 4.0, credited on the page; they are
  loaded from ESO's own server. To keep local copies instead, save them into
  `assets/img/` and change the three URLs at the top of `content/en.py`.
