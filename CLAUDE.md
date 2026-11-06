# Copy Filepath to Clipboard

Autodesk Flame 2025+ plugin (Python 3.11, PySide6). It copies the source
filepaths of the selected items in the Media Hub, Media Panel and Timeline to
the clipboard, one per line, without repeats. It follows the conventions of
`../continue-folder/` (see the `flame-script-refactor` skill).

## Running things

- Tests: `.venv/bin/python -m pytest -q` (`python` is not on PATH).
- Lint: `ruff check .` (ruff is installed globally, not in `.venv`).
- `flame` and the bundled PySide6 only import inside Flame, so
  `copy_filepath_to_clipboard.py` cannot be imported or run here.
  `tests/test_copy_filepath_to_clipboard_model.py` covers the model and
  `tests/test_version.py` the version; say so when a change touches anything
  they don't cover.
- `TODO.md` lists open questions to test in Flame and possible bugs left as
  they were.

## Layout

- `copy_filepath_to_clipboard.py`: the header, constants, module-level
  functions (no class), the three actions and the Flame menu hooks. All
  three actions go through `_process_selection`, which is the only place
  repeated paths are removed.
- `copy_filepath_to_clipboard_model.py`: the image sequence extension check,
  the clip location format and `paths_unique`. No Flame or Qt import, fully
  tested.

It has no window of its own, so it copies nothing from pyflame-lib-knhn.

## Conventions

- Style is set in `pyproject.toml`: single quotes, Google docstrings, code
  lines ≤ 88, docstring lines ≤ 79.
- A segment gives one path, from `_segment_path`: the clip location
  (`/path/file.[0001-0100].ext`) for an image sequence, otherwise its file
  path. A single frame is not a sequence, so it gives its own path.
- The Media Panel copies each clip's video segments, then its audio
  segments.

## Leave as is

- The `copy_filepath_to_clipboard.py` module docstring is a fixed Flame
  script header and fails D205/D212/D415 (silenced with `noqa`). Don't
  reformat it. `Written by:` is spelled that way on purpose; the Logik Portal
  looks for the exact text.
- The version appears in that header, in `VERSION_INFO` and in
  `pyproject.toml`. Bump all three together, along with `Update Date`.
  `tests/test_version.py` checks they match.
- The `scope_selection_*` functions use a plain `all()`. See `TODO.md` before
  changing them.
- The scope for the Timeline allows `PyTransition` on purpose, so a range of
  segments can be selected with shift + click.
