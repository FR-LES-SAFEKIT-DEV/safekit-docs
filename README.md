# SafeKit documentation

Documentation website for SafeKit, built with [Hugo](https://gohugo.io/) and deployed to GitHub Pages.

Website: https://safekit-dev.eviden.com/

## Local development

Install Hugo Extended `0.165.0`, then run from the repository root:

```powershell
hugo server --disableFastRender
```

Open http://localhost:1313/ in a browser.

To generate the complete Markdown files in `public/` and `resources`, run the exporter after the Hugo build:

```powershell
python scripts/expand_all_shortcodes.py
```

GitHub Actions runs this script automatically during deployment.

To update `title`, `topics`, and `hashpart` in content front matter using the
expanded Markdown headings, run `python scripts/sync_headings_frontmatter_llms.py`.
Add `--dry-run` to preview changes. The script also synchronizes the link titles
and topics of `static/llms.txt`; use `--llms-only` to update only that file, or
`--no-llms` to leave it untouched. Expansion uses a temporary directory, does
not modify `public/`, and follows the exporter's shortcode exclusions, including
the SafeKit hub and four-buttons shortcodes. Shortcode parameters and their
supported local defaults are resolved before headings are synchronized; an
unresolved template expression in a heading is reported instead of being saved.

## Content

Documentation is stored in `content/` and organized by language and topic.

Shared site images are stored in `assets/images/en/` and published at
`/images/en/`. Hugo also processes Markdown images from this directory into
responsive variants. Localized images are stored and published under the
corresponding language directory, for example `assets/images/fr/` and
`/images/fr/`. Images belonging to the bundled user guides and release notes
remain alongside their HTML under `static/`.

Social sharing metadata uses a page's `socialImage` front matter field if set,
then its `image` field, then the default `params.socialImage` from `config.toml`.
Image values can be absolute URLs or site-root-relative paths. Twitter cards
use the `summary` layout by default; `twitterCard` overrides it. Optional
`socialImageWidth`, `socialImageHeight`, and `socialImageType` describe the
selected social image. `og:image:alt` uses `socialImageAlt` if provided,
otherwise `imageAlt` when the selected social image matches `image`, or the
alt text of a matching Markdown image. If no matching description is available,
the default SafeKit icon uses "SafeKit" and other images use the page title.
Set the appropriate front matter field for a more accurate description.
`image_alt` can instead provide the description for both a matching Markdown
image and its `og:image:alt`. If the displayed image uses a different format,
set `display_image` to its path so the same `image_alt` applies to it.
Set `primary_image: true` to identify `image` as `primaryImageOfPage`, and
`large_image_preview: true` to allow large search image previews on an
indexable page.
The sitemap index also references `sitemap-images.xml`, generated from
indexable pages in all languages whose `primary_image` is true and `image`
is a JPG. Each entry links the canonical page URL to that original JPG;
pages with a canonical URL differing from their permalink are omitted.
After a Hugo build, run `python scripts/check_image_sitemap.py` to validate
the sitemap index, image URLs, and published files. Deployment runs this check.
The home and product pages also describe SafeKit with `SoftwareApplication`
structured data in every language.

Indexable pages receive page-specific JSON-LD: `Article` for individual
use-cases pages, `TechArticle` for individual quick-install, best-practises,
architectures, and solutions pages, `CollectionPage` for section indexes,
`ContactPage` for contact forms, and `WebPage` otherwise. Set `schemaType` in
front matter to override the default with `WebPage`, `CollectionPage`,
`ContactPage`, `Article`, `TechArticle`, or `Course`. Pages link to the same
SafeKit software and website entities and identify Eviden as their
organizational author. The page's `about` field references SafeKit by its
`@id`; the complete software entity is declared on the home, product, and
trial pages.
Pages marked `noindex`, redirects, and 404 pages do not receive this structured
data.

Optional front matter fields `schemaApplications`, `schemaSector`, and
`schemaMentions` identify applications, sectors, and organizations discussed
on the page. Applications listed in `schemaApplications` are represented as
named `Thing` subjects rather than incomplete `SoftwareApplication` entities.
`schemaFaq` holds questions and answers already visible on the page; keep it
synchronized with the content. `schemaTrial` and
`schemaDownloads` describe the free trial and its visible download links.
Section `ItemList` entries and quick-install module downloads are derived from
links visible in the page content.
The `image` front matter field sets the page's JSON-LD image. Prefer a
representative image visible on the page; the SafeKit icon is used where no
suitable image was found and may be ignored by Google.

For JSON-LD `hasPart`, `topics` and `hashpart` must have matching entries
separated by comma and space. For Arabic, Japanese, and Simplified Chinese,
localized `topics` separators (`،` or `、`) are also accepted when there are
multiple anchors and no comma-space separator.

The HTML head and language sitemaps advertise the same available, indexable
translations using `hreflang`. English is also the `x-default` where available.
Pages excluded from the sitemap, marked `noindex`, or redirected are excluded
from these groups, as are pages whose canonical URL does not match their
permalink. Groups with fewer than two eligible pages are omitted.
