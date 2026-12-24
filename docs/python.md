# Use from Python
<!-- agent-hint
covers: the extractor class, its entry point, the plugin loader and PluginStream
source: ovos_ocp_rss_plugin/__init__.py, pyproject.toml
generated: no
verify: python3 docs/check_examples.py
see: feeds.md
-->

This page shows how to call the extractor from your code, directly or through the loader of `ovos-plugin-manager`.

## Call the extractor

`get_rss_first_stream` is a static method. It accepts a feed address with or without the `rss//` prefix.

```python
from ovos_ocp_rss_plugin import OCPRSSFeedExtractor

stream = OCPRSSFeedExtractor.get_rss_first_stream(
    "https://www.pbs.org/newshour/feeds/rss/podcasts/show"
)
print(stream)
```

The keys of the result are in [Result keys](feeds.md#result-keys).

## Call the loader

The players use the loader. It gives the URI to an extractor that accepts it.

```python
from ovos_plugin_manager.ocp import load_stream_extractors

extractors = load_stream_extractors()
stream = extractors.extract_stream("rss//https://www.pbs.org/newshour/feeds/rss/podcasts/show")
print(stream["uri"])
```

`load_stream_extractors` makes the loader one time in each process. After you install a plugin, restart the process. When the plugin finds no audio, `stream["uri"]` is the URI that you gave.

## Return a feed from a media provider or a skill

A media provider can set the URI of a release to `rss//<feed URL>`. The player resolves it at playback. Media providers replace OCP search skills. An OCP search skill can return a `PluginStream` in place of a URI:

```python
from ovos_utils.ocp import MediaType, PlaybackType, PluginStream

entry = PluginStream(
    extractor_id="rss",
    stream="https://www.pbs.org/newshour/feeds/rss/podcasts/show",
    title="PBS NewsHour",
    media_type=MediaType.NEWS,
    playback=PlaybackType.AUDIO,
    match_confidence=80,
)
```

Set `playback`. `ovos-media` does not resolve an entry with an undefined playback type.

Set `match_confidence`, from 0 to 100. When the user names no skill, the OCP pipeline drops a result below 50 by default.

## The class

`OCPRSSFeedExtractor` is a subclass of `ovos_plugin_manager.templates.ocp.OCPStreamExtractor`.

| Member | What it does |
|---|---|
| `supported_seis` | class property with the value `["rss"]` |
| `validate_uri` | inherited method: `True` when the URI starts with `rss//` |
| `extract_stream` | `extract_stream(uri, video=True)` returns the result of `get_rss_first_stream(uri)` |
| `get_rss_first_stream` | static method: reads the feed and returns the result dictionary |

The constructor is `OCPRSSFeedExtractor(ocp_settings=None)`. It keeps `ocp_settings["rss"]` in `settings`. No method reads a key from it.

## Entry point

| Group | Name | Object |
|---|---|---|
| `opm.ocp.extractor` | `ovos-ocp-rss-plugin` | `ovos_ocp_rss_plugin:OCPRSSFeedExtractor` |

The stable release 0.1.2 uses the deprecated group `ovos.ocp.extractor` with the same name and object. `ovos-plugin-manager` loads both groups.

---
[← Prev](feeds.md) · [Home](index.md)
