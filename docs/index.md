# OCP RSS Plugin documentation
<!-- agent-hint
covers: the reading order of the documentation
source: ovos_ocp_rss_plugin/__init__.py
generated: no
verify: python3 docs/check_examples.py
see: feeds.md, python.md
-->

The plugin turns an `rss//<feed URL>` URI into the audio link of the first entry in the feed.

```mermaid
flowchart LR
    A["rss//feed URL"] --> B["read the feed"]
    B --> C["take the first entry"]
    C --> D{"audio link?"}
    D -- yes --> E["uri, title, timestamp, duration"]
    D -- no --> F["empty result"]
```

For the install command and a first example, read the [README](../README.md#install).

| Page | What you get there |
|---|---|
| [How a feed resolves](feeds.md) | the URI form, the selection rule, the result keys and the failures |
| [Use from Python](python.md) | the class, the entry point, the plugin loader and `PluginStream` |
