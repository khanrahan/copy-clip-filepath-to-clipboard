"""Copy Filepath to Clipboard Model Module.

This module provides the image sequence check and the clip location format.
It has no Flame or Qt imports, so it can be tested outside of Flame.
"""

from __future__ import annotations

import os
import string
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from collections.abc import Iterable

IMAGE_SEQUENCE_EXTENSIONS = (
    'ari',
    'cin',
    'dpx',
    'exr',
    'jpeg',
    'jpg',
    'png',
    'tga',
    'tif',
    'tiff',
)


def is_image_sequence_file(file_path: str) -> bool:
    """Check if a file path has an image sequence extension.

    Args:
        file_path: The path of the file.

    Returns:
        True if the path's extension, in any case, is one of
        `IMAGE_SEQUENCE_EXTENSIONS`.
    """
    extension = os.path.splitext(file_path)[1]
    return extension[1:].lower() in IMAGE_SEQUENCE_EXTENSIONS


def clip_location(file_path: str, frame_start: int, frame_duration: int) -> str:
    """Get what is considered the clip location for a segment.

    You can see what is metadata for clip location by opening a sequence and
    viewing the segments in the Conform tab.

    Args:
        file_path: The path of one frame of the image sequence.
        frame_start: The number of the first frame.
        frame_duration: The number of frames.

    Returns:
        A string in the format of '/path/path/path/file.[0001-0100].ext'.  The
        frame numbers have as many digits as the file name's frame number.  If
        the file name has no frame number, they are not padded.
    """
    directory, file_name = os.path.split(file_path)
    stem, extension = os.path.splitext(file_name)
    prefix = stem.rstrip(string.digits)
    width = len(stem) - len(prefix)
    frame_end = frame_start + frame_duration - 1
    frames = f'{frame_start:0{width}}-{frame_end:0{width}}'
    return os.path.join(directory, f'{prefix}[{frames}]{extension}')


def paths_unique(paths: Iterable[str]) -> list[str]:
    """Remove repeated paths.

    Args:
        paths: The paths, possibly with repeats.

    Returns:
        Each path once, in the order it was first seen.
    """
    return list(dict.fromkeys(paths))
