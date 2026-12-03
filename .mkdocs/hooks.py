"""MkDocs hooks for the site build.

- The README links to the published site. That line is useful on GitHub,
  but on the site itself it would link to the page you are already on,
  so it is dropped from the home page here.
- reports/ is kept off the site (see exclude_docs in mkdocs.yml). Links
  into it are pointed at the file on GitHub, so they still work.
"""

import re

REPORTS_LINK = re.compile(r"\]\((?:\./)?reports/")


def on_page_markdown(markdown, page, config, files):
    if page.file.src_uri != "README.md":
        return markdown
    if config.site_url:
        site_url = config.site_url.rstrip("/")
        lines = markdown.splitlines(keepends=True)
        markdown = "".join(line for line in lines if f"]({site_url}" not in line)
    if config.repo_url:
        blob = config.repo_url.rstrip("/") + "/blob/main/reports/"
        markdown = REPORTS_LINK.sub(f"]({blob}", markdown)
    return markdown
