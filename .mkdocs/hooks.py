"""MkDocs hooks for the site build.

Two parts of README.md are for GitHub only, so they are dropped from the
site's home page:

- The "Read it as a website" line: on the site itself it would link to the
  page you are already on.
- The "## Health Audit" section, up to the next "## " heading. The full
  report in reports/ is kept off the site too (see exclude_docs in mkdocs.yml).
"""

GITHUB_ONLY_SECTIONS = {"## Health Audit"}


def _drop_sections(lines, headings):
    kept, skipping = [], False
    for line in lines:
        if line.startswith("## "):
            skipping = line.strip() in headings
        if not skipping:
            kept.append(line)
    return kept


def on_page_markdown(markdown, page, config, files):
    if page.file.src_uri != "README.md":
        return markdown
    lines = markdown.splitlines(keepends=True)
    if config.site_url:
        site_url = config.site_url.rstrip("/")
        lines = [line for line in lines if f"]({site_url}" not in line]
    return "".join(_drop_sections(lines, GITHUB_ONLY_SECTIONS))
