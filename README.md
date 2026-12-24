# Groat docs

The documentation site for [Groat Terminal](https://github.com/JayPrIO/groat-app), built with [Hugo](https://gohugo.io) and published to GitHub Pages and Cloudflare Pages.

## Write

Each page is a Markdown file in `content`. The folder is its section and `weight` sets the order.

    scripts/hugo.sh server      # live preview at http://localhost:1313/
    scripts/build.sh            # builds for GitHub Pages and checks every link
    scripts/build.sh cloudflare

Hugo is fetched into `.tools` on first use. Nothing else needs installing.

- Link to other pages by path, such as `[Markets](/using/markets)`. A wrong path stops the build.
- Add a picture by putting a PNG in `assets/shots` and writing `{{< shot name="markets" alt="What it shows" >}}`. To take new ones, run the app with `GROAT_SHOTS` set to an empty folder. Set `GROAT_HOME` too, so your own data stays out of them.
- Boxes start with `> [!NOTE]` or `> [!WARNING]`.

## Search engines and feeds

`sitemap.xml` lists every page and `feed.xml` the 20 changed most recently. Both are built automatically, with dates from the Git history.

## Publish

Every branch is built and checked. `main` is published to two environments:

| Environment | Address | Set up |
|---|---|---|
| `github-pages` | https://groat.docs.jaypr.io/ | Settings, Pages, Source: **GitHub Actions** |
| `cloudflare-pages` | https://groat-docs.pages.dev | See below |

### Cloudflare, once

1. In Cloudflare, create a Pages project with **Direct Upload**, named `groat-docs`.
2. Create an API token with the permission **Account, Cloudflare Pages, Edit**.
3. In this repository's settings, open **Environments**, create `cloudflare-pages`, and add the secrets `CLOUDFLARE_API_TOKEN` and `CLOUDFLARE_ACCOUNT_ID`.
4. Under **Secrets and variables, Actions, Variables**, add `CLOUDFLARE_PROJECT` with the project's name. Until then, that job is skipped.

If the address is not `groat-docs.pages.dev`, or you use your own domain, add the variable `CLOUDFLARE_URL`. `PAGES_URL` does the same for GitHub. Search engines are pointed at `canonical` in `hugo.toml`, so change that too if the main address changes.

## Licence

Copyright (c) 2026 Jay Prajapati. See [LICENSE](LICENSE).
