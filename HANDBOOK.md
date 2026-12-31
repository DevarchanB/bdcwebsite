# How to run the BDC website

This is for whoever looks after the site. You don't need to know how to code, and you don't need Claude.

The site is a folder of ordinary files on GitHub. When you save a change there, GitHub rebuilds the site by itself, usually within a few minutes.

## Publish an article

1. Open `ARTICLE-TEMPLATE.md` on GitHub and copy everything in it.
2. Go to the `_posts` folder. Click **Add file**, then **Create new file**.
3. Name the file with the date and a short title, in this form: `2027-01-15-why-factories-left.md`. Use small letters, with hyphens instead of spaces. The article's address will be `bdc.org.in/post/why-factories-left`.
4. Paste the template and replace its words with yours. Keep the block between the two `---` lines at the top, and keep the quotation marks.
5. Click **Commit changes**. The article appears on the blog and the home page by itself.

An article dated in the future doesn't appear until the site is next rebuilt after that date.

**Topics in use:** Climate and energy, Economy, Health and gender, Migration and work. You can write a new one.

## Add a picture

1. Go to `images/posts`. Click **Add file**, then **Upload files**.
2. Use a short name without spaces, such as `factory-gate.jpg`. Keep it under 1 MB if you can.
3. In the article, write `![What the picture shows](/images/posts/factory-gate.jpg)`.

Use only pictures you have the right to publish.

## Correct something

Open the file, click the pencil, make the change and click **Commit changes**.

| To change | Open |
| --- | --- |
| An article | its file in `_posts` |
| The four figures on the home page | `_data/home_facts.csv` |
| The headline on the home page | `index.html` |
| People | `_data/team.yml` (photos in `images/team`) |
| About | `about.md` |
| Email and social links | `_config.yml` |
| The menu | `_includes/menu.html` |
| Colours and sizes | `assets/style.css` and `assets/menu.css` |

## Undo a mistake

GitHub keeps every earlier version. Open the file and click **History** to see them. Open the version you want, copy its text, and paste it back into the file with the pencil.

If a change doesn't appear after ten minutes, open the **Actions** tab. A red cross means GitHub couldn't rebuild the site, and the old version stays online. The usual cause is a missing quotation mark or `---` line at the top of an article.

If it says **Queued** for more than an hour, GitHub hasn't started yet and your change is safe. Your next saved change should start a new build that includes everything waiting.

## Update the Atlas

The Atlas is one large page, `atlas/index.html`, with its figures inside it. Changing figures is a job for someone who knows some Python:

1. The source spreadsheets and the program that builds the page are in the separate Atlas folder (`bengal-development-atlas.zip`). Its README explains how to rebuild it.
2. Then run `python3 tools/add_atlas.py path/to/new/index.html` in this folder, which adds the site's menu to the new page.
3. Upload the new `atlas/index.html`.

The home page map is a separate drawing, `_includes/map.svg`. Its figures don't change when the Atlas does.

## Keep these safe

- The GitHub account that holds this site.
- The Zoho account where bdc.org.in is registered. It is paid until December 2036, and the site disappears if it lapses.
- A copy of this folder. On GitHub, click **Code**, then **Download ZIP**, every few months.

## How bdc.org.in reaches this site

These settings are already in place. You only need them if the address stops working.

- **On GitHub:** Settings, then Pages. The custom domain is `bdc.org.in`, with **Enforce HTTPS** ticked. Don't delete the file called `CNAME`, which holds the same setting.
- **At Zoho (domains.zoho.com):** the domain uses Zoho's nameservers and has these records.

| Hostname | Type | Value |
| --- | --- | --- |
| `bdc.org.in` | A | `185.199.108.153`, `185.199.109.153`, `185.199.110.153` and `185.199.111.153` |
| `www` | CNAME | `devarchanb.github.io` |

GitHub renews the security certificate by itself.

## For a developer

This is a Jekyll site on GitHub Pages, with no custom plugins or paid services. To preview it locally, run `bundle install`, then `bundle exec jekyll serve`. The Atlas loads Leaflet and Chart.js from a public library host, and the fonts come from Google Fonts.
