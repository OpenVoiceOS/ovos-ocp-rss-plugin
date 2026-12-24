# How a feed resolves
<!-- agent-hint
covers: the URI form, the selection rule, the result keys and the failure behaviour
source: ovos_ocp_rss_plugin/__init__.py
generated: no
verify: python3 docs/check_examples.py
see: python.md
-->

This page tells you which URI the plugin accepts, what it selects from a feed and what occurs when it finds no audio.

## The URI

Put `rss//` before the address of the feed:

```text
rss//https://www.pbs.org/newshour/feeds/rss/podcasts/show
```

The plugin loader sends a URI with this prefix to the plugin. A feed address without the prefix does not go to this plugin through the loader.

## What the plugin selects

1. It removes the `rss//` prefix, then the spaces at the start and end of the address.
2. It reads the feed with [`feedparser`](https://pypi.org/project/feedparser/).
3. It takes the first entry of the feed. It does not sort the entries by date.
4. In that entry, it takes the first link whose media type contains `audio`. In an RSS feed, this link is usually the `<enclosure>` element.

The plugin reads no other entry. It does not select a video link. The `video` argument of `extract_stream` has no effect.

## Result keys

| Key | Value |
|---|---|
| `uri` | the address of the audio link |
| `title` | the title of the entry, or `None` |
| `timestamp` | the publication date of the entry as a number of seconds, or `0` when the plugin gets no date |
| `duration` | the `length` attribute of the audio link, or `None` |

The `duration` key does not hold a time for an RSS enclosure. The `length` attribute of an enclosure is the size of the file in bytes ([RSS 2.0 specification, `enclosure`](https://www.rssboard.org/rss-specification#ltenclosuregtSubelementOfLtitemgt)).

The `timestamp` key can differ from the true Unix time by the UTC offset of the machine. The plugin reads the UTC date of the feed as local time.

`ovos-media` uses the `uri` key. It uses the `title` key only when the media entry has no title. A media entry has no field for `timestamp` or `duration`.

## When the plugin finds no audio

The plugin returns an empty dictionary in these cases:

- it cannot read the feed
- the feed has no entry
- the first entry has no audio link
- a link of the first entry has no media type and comes before the audio link

The plugin writes no log line. The plugin loader then returns the URI with the `rss//` prefix, unchanged. `ovos-media` refuses this URI, and its log shows `invalid stream`.

To examine a feed, call the extractor from Python: see [Use from Python](python.md#call-the-extractor).

---
[Home](index.md) · [Next →](python.md)
