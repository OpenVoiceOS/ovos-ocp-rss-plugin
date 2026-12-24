# OCP RSS Plugin
<!-- agent-hint
covers: what the plugin does, how to install it, the rss// URI and one Python example
source: ovos_ocp_rss_plugin/__init__.py, pyproject.toml
generated: no
verify: python3 docs/check_examples.py
see: docs/index.md
-->

This [OpenVoiceOS](https://github.com/OpenVoiceOS) plugin lets the media player play a podcast or a news feed. It is an OCP stream extractor. It reads an RSS feed and gives the player the audio link of the first entry.

## Install

```bash
uv pip install ovos-ocp-rss-plugin
```

Run this command in the environment that runs OpenVoiceOS. Then restart OpenVoiceOS. The plugin needs network access to the feed.

The stable release 0.1.2 requires `ovos-plugin-manager` below 3.0.0. If your system has `ovos-plugin-manager` 3, you need version 0.1.4a1 or later of this plugin. Use this command in place of the first one:

```bash
uv pip install --prerelease=allow ovos-ocp-rss-plugin
```

## Configuration

The plugin has no settings. You add nothing to `mycroft.conf`. `ovos-plugin-manager` loads each installed stream extractor.

## Play a feed

Put `rss//` before the address of the feed:

```text
rss//https://www.pbs.org/newshour/feeds/rss/podcasts/show
```

A media provider or a skill returns this URI, and the player resolves it at playback. The plugin reads only the first entry of the feed. If that entry has no audio link, the plugin returns no stream.

## Example

```python
from ovos_ocp_rss_plugin import OCPRSSFeedExtractor

extractor = OCPRSSFeedExtractor()
stream = extractor.extract_stream("rss//https://www.pbs.org/newshour/feeds/rss/podcasts/show")
print(stream.get("uri"))
```

The result is a dictionary with the keys `uri`, `title`, `timestamp` and `duration`. It is empty when the plugin finds no audio.

## Documentation

| Page | What you get there |
|---|---|
| [How a feed resolves](docs/feeds.md) | what the plugin selects, the result keys and the failures |
| [Use from Python](docs/python.md) | the class, the entry point and the plugin loader |
| [OCP plugins in the OVOS technical manual](https://openvoiceos.github.io/beta-technical-manual/ocp-plugins/) | the other stream extractors and their place in the player |

## Related projects

- [ovos-media](https://github.com/OpenVoiceOS/ovos-media), a media player that loads this extractor
- [ovos-ocp-audio-plugin](https://github.com/OpenVoiceOS/ovos-ocp-audio-plugin), a media player that loads OCP stream extractors
- [ovos-ocp-news-plugin](https://github.com/OpenVoiceOS/ovos-ocp-news-plugin), a stream extractor for news providers

## License

[Apache-2.0](LICENSE)
