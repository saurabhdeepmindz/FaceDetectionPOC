# Back end

Commands: `make lint-structure` (structure checker), `make check` at the root for everything.
Gotchas: Python 3.12; folders and files are lower_snake_case; a new library needs a layer in `structure.config.json`; model files are fetched at build time and are not committed; `.env` is never copied into an image.
