# TODO

## Possible bugs

Found during the refactor and left as they were. None of these has been tested in
Flame.

- **Extensions:** `.EXR`, `.tiff`, `.jpeg`, `.tga`, `.cin` and `.ari` are not
  recognised as image sequences, so they copy a single frame's path.
- **Text after the frame number:** the digits at the very end of the name are taken as
  the frame, so `plate.1001_v2.exr` gives `plate.1001_v[1001-1010].exr`.

## To decide

- The same image sequence used with different frame ranges stays on separate lines,
  since the clip locations are different paths.

## Rename Repo

- This no longer is just for clips.  Its everything.
