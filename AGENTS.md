# ovos-ocp-rss-plugin

An OCP stream extractor plugin. It resolves an `rss//<feed URL>` URI to the audio link of the first entry in the feed.

## Map

| Path | Content |
|---|---|
| `ovos_ocp_rss_plugin/__init__.py` | the class `OCPRSSFeedExtractor`, all of the behaviour |
| `ovos_ocp_rss_plugin/config.py` | `OCPRSSFeedExtractorConfig`, which no code in the repository imports |
| `ovos_ocp_rss_plugin/version.py` | the version, written by the release workflows |
| `pyproject.toml` | metadata, dependencies and the `opm.ocp.extractor` entry point |
| `test/test_extractor.py` | unit tests, with `feedparser` replaced by a mock |
| `scripts/` | version bump scripts |
| `docs/` | user documentation and `check_examples.py` |

## Setup and test

```bash
uv venv
uv pip install --python .venv/bin/python --prerelease=allow . pytest
.venv/bin/pytest test
```

`.github/workflows/build-tests.yml` builds the wheel, installs it and runs `pytest test`.

## Lint

`.github/workflows/lint.yml` runs this command:

```bash
ruff check . --exclude _gh_automations
```

## Docs check

```bash
python3 docs/check_examples.py
```

It compares the tables and the Python blocks of the docs with the source. No workflow runs it.

## Rules

- The entry point group is `opm.ocp.extractor`. A test fails if `pyproject.toml` contains `"ovos.ocp.extractor"`.
- `supported_seis` is `["rss"]`. A test asserts this value.
- `extract_stream` must not raise on a bad input. A test asserts that `rss//` gives `{}`.
- `.github/workflows/opm-check.yml` requires that the wheel builds and installs. It reports whether the plugin manager finds a stream extractor and whether the class imports. These two results do not fail the job. The check does not test the base class.
- Do not edit `version.py` or `CHANGELOG.md` by hand. The release workflows write them.
- A pull request goes to `dev`. `.github/workflows/conventional-label.yml` labels it from its conventional commit title.
