# XOSH.ORG

This is a build-free static website. Every published page is an ordinary HTML file, with shared styles in `css/` and assets in their own folders.

## Edit a page

Open the page's `index.html` and edit it directly. For example:

- `text-to-diagram/index.html`
- `p2p-tools/index.html`
- `cv/index.html`

To add a new page, create `your-page/index.html`, then link to it from whichever page should lead to it. Pages may use entirely different markup, CSS and JavaScript when that makes sense.

The project catalogue is in `projects/index.html`. Add a `.project-card` with the project page URL, source repository, summary, tags and optional screenshot. Use the repository description verbatim when one exists. Thumbnails are static 640 × 360 WebP files in `projects/thumbnails/`, each under 100 KB; do not link to full-size originals or animated GIFs. See [the thumbnail guide](projects/thumbnails/README.md) when adding one. Filters are built from the cards' `data-tags`; add a label in the page's `labels` object when introducing a new tag.

The `lists/index.html` page links to the public Gists index and curated reference lists on this site.

If it is a blog post, add its link to `index.html` and `blog/index.html`. Update `index.xml` and `sitemap.xml` too when you want it in the RSS feed and sitemap. Nothing will later regenerate or overwrite those files.

## Publishing

Push or merge into `source`. The deployment workflow copies the static files to `master`, which GitHub Pages serves. It does not transform or generate the site.
