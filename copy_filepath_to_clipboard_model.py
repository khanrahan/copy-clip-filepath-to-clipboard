"""Copy Filepath to Clipboard Model Module.

This module provides the image sequence check and the clip location format.
It has no Flame or Qt imports, so it can be tested outside of Flame.
"""

from __future__ import annotations

import os
import re

IMAGE_SEQUENCE_EXTENSIONS = (
    'dpx',
    'exr',
    'jpg',
    'png',
    'tif',
)


def is_image_sequence_file(file_path: str) -> bool:
    """Check if a file path ends with an image sequence extension.

    Args:
        file_path: The path of the file.

    Returns:
        True if the path ends with one of `IMAGE_SEQUENCE_EXTENSIONS`.
    """
    return file_path.endswith(IMAGE_SEQUENCE_EXTENSIONS)


def clip_location(file_path: str, frame_start: int, frame_duration: int) -> str:
    """Get what is considered the clip location for a segment.

    You can see what is metadata for clip location by opening a sequence and
    viewing the segments in the Conform tab.

    Args:
        file_path: The path of one frame of the image sequence.
        frame_start: The number of the first frame.
        frame_duration: The number of frames.

    Returns:
        A string in the format of '/path/path/path/file.[0001-0100].ext'.
    """
    path, file = os.path.split(file_path)
    file_and_frame, ext = os.path.splitext(file)
    frame = [part for part in re.split(r'(\d+)$', file_and_frame) if part][-1]
    file_and_sep = file_and_frame[0:(len(file_and_frame) - len(frame))]
    end_frame = frame_start + frame_duration - 1

    frames = f'[{frame_start}-{end_frame}]'
    return os.path.join(path, f'{file_and_sep}{frames}{ext}')
