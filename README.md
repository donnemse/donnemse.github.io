# donnemse.github.io

Support pages and privacy policies for my apps, served by GitHub Pages at https://donnemse.github.io/.

Each app has a folder with `index.md` (support URL `/<app>/`) and `privacy.md` (privacy policy URL `/<app>/privacy/`). Both set `app` and `app_name` in their front matter; the layout builds the navigation and the contact footer from them and from `email` in `_config.yml`.

An app may also have a download page, the address given out to people: `/<app>/app/` sends a browser to the page in its language, `/<app>/app/<lang>/` (`<app>/app/<lang>.md`, layout `app`, the texts in the front matter; the store pictures in `assets/<app>/<lang>-1.jpg` and `-2.jpg` and the phone alone cut from each in `<lang>-phone-1.jpg` and `-phone-2.jpg`, which the page shows (`sips -c 1082 506 --cropOffset 192 46`, then `-Z 900`), the slow motion comparison in `slow-motion.mp4` with its still `slow-motion.jpg`, the link preview's picture in `og-<lang>.jpg` and the icons in `icon-48.png` and `icon-180.png`, made by `tools/make_share_images.py`). `description` is what a search result and a link's preview say under the title (the page's `hero.lead` when it is left out). A language's own name for the app (`local_name`, 샷패스) is shown beside the name and given to search engines. One page per language there, so that a link's preview and a search result are in the reader's language.

The site's own icon, on the pages of no app (the home page), is the icon of the app `icon_app` in `_config.yml` names: a search engine shows one icon for the whole site, the home page's.

An app may have a guide too, an article for people who look for how to do what the app does: `/<app>/guide/<lang>/` (`<app>/guide/<lang>.md`, layout `guide`, the text in Markdown). It takes the app's names and stores from the download page in its language.

`llms.txt` says what the app is and where its pages are, for an AI assistant that reads it. Its facts (platforms, what is free) are the download pages': change both together.

To add an app: copy a folder, change `app`/`app_name` and the text, and add a section to `index.md`.

URLs given to App Store Connect must keep working. Don't rename a folder of a released app.

`sitemap.xml` lists the pages meant to be found, and `robots.txt` points at it. The `google….html` and `naver….html` files prove ownership to the search consoles: don't delete them. The file named by 32 hex digits is the site's IndexNow key: with it Bing, Naver and others can be told of a changed page (`https://api.indexnow.org/indexnow?url=<page>&key=<key>`).
