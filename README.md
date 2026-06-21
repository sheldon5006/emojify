# emojify

Replace `:word:` shortcodes with emoji — like Slack/GitHub's parser, fully
offline, no API calls, no dependencies.

```
shipped it :rocket:  →  shipped it 🚀
```

## Install

```bash
pip install emojify
```

## Use it as a Python library

```python
from emojify import emojify

print(emojify("good job :tada:"))
# good job 🎉
```

You can also pass your own shortcode mappings, merged on top of the built-ins:

```python
emojify("hello :wave:", custom_map={"wave": "🙋"})
# hello 🙋
```

## Use it from the command line

```bash
emojify "shipped it :rocket:"
```

Or pipe text in:

```bash
echo "good job :tada:" | emojify
```

See every supported shortcode:

```bash
emojify --list
```

## Why

Slack, GitHub, and Discord all support `:word:` shortcodes for emoji.
`emojify` brings that same parsing to your own scripts, CLI tools, or text
pipelines — fully offline, no third-party emoji API required.

## Development

```bash
git clone https://github.com/sheldon5006/emojify
cd emojify
pip install -e ".[dev]"
pytest
```

## License

MIT
