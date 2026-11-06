# TODO

## To test in Flame

None of this has been tested in Flame.

- **Media Panel audio:** does a plain `PyClip` (not a `PySequence`) give segments
  through `audio_tracks` -> `channels` -> `segments`? Autodesk's `otio_writer.py` and
  `remove-audio-gaps` only do this on a `PySequence`.
- **`source_in != source_out`:** does Flame's `PyTime` compare by value? If not, single
  frames would count as sequences.

## Menu check

- `scope_selection_media_hub` and `scope_selection_media_panel` use `all()`, which is
  true for an empty selection, so the menu item may appear with nothing selected, and
  would then do nothing. Test it here in Flame. If it happens, change the checks to
  `bool(selection) and all(...)`.

## Possible bugs

Found during the refactor and left as they were. None of these has been tested in
Flame.

- **Extensions:** `.EXR`, `.tiff`, `.jpeg`, `.tga`, `.cin` and `.ari` are not
  recognised as image sequences, so they copy a single frame's path.
- **Infinite segments:** Autodesk's `otio_writer.py` says `source_duration` can be the
  string `"infinite"`. `.frame` would then raise, so nothing is copied.
- **Text after the frame number:** the digits at the very end of the name are taken as
  the frame, so `plate.1001_v2.exr` gives `plate.1001_v[1001-1010].exr`.

## To decide

- The same image sequence used with different frame ranges stays on separate lines,
  since the clip locations are different paths.

## Rename Repo

- This no longer is just for clips.  Its everything.
