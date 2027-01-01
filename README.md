# Random Joke

A [TRMNL](https://trmnl.com) plugin that brings a fresh random joke to your ePaper display.

<img width="150" alt="Works with TRMNL" src="https://trmnl.com/images/brand/badges/light/works-with-trmnl/trmnl-badge-works-with-light.svg" />

## Features

- Random jokes supplied by [JokeAPI](https://jokeapi.dev/)
- English, German, and French language options
- Safe mode enabled by default; only explicitly selecting Off disables it. Racist and sexist flags are always excluded.
- Layouts for full screen, half horizontal, half vertical, and quadrant views
- Automatic refresh every four hours

## Development

Templates and settings live in [`src/`](src/) and can be previewed locally with [trmnlp](https://github.com/usetrmnl/trmnlp):

```sh
gem install trmnl_preview
trmnlp serve
```

This repository is connected through [TRMNL GitHub Sync](https://help.trmnl.com/en/articles/15977899-github-sync).

## License

Published under the [TRMNL Community Plugin License](LICENSE). The plugin's visual design, data parsing logic, and markup are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
