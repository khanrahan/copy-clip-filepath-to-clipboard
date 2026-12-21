"""
Script Name: Copy Filepath to Clipboard
Written by: Kieran Hanrahan

Script Version: 1.3.2
Flame Version: 2025

URL: http://github.com/khanrahan/copy-clip-filepath-to-clipboard

Creation Date: 04.07.25
Update Date: 12.19.26

Description:

    Copy the filepaths of the selected items.

Menus:

    Right-click selected items on the Desktop > Copy... > Filepath to Clipboard
    Right-click selected items in the MediaHub > Copy... >
    Filepath to Clipboard
    Right-click selected items in the Media Panel > Copy... >
    Filepath to Clipboard
    Right-click selected items in the Timeline > Copy... >
    Filepath to Clipboard

To Install:

    Copy all of the copy_filepath_to_clipboard*.py files together into the
    same folder.

    For all users, copy the files to:
    /opt/Autodesk/shared/python/

    For a specific user on Linux, copy the files to:
    /home/<user_name>/flame/python/

    For a specific user on Mac, copy the files to:
    /Users/<user_name>/Library/Preferences/Autodesk/flame/python/
"""  # noqa: D205, D212, D415

from __future__ import annotations

from typing import TYPE_CHECKING, Any

import flame
from PySide6 import QtWidgets

from copy_filepath_to_clipboard_model import (
    clip_location,
    is_image_sequence_file,
    paths_unique,
)

if TYPE_CHECKING:
    from collections.abc import Callable, Iterator, Sized

TITLE = 'Copy Filepath to Clipboard'
VERSION_INFO = (1, 3, 2)
VERSION = '.'.join(str(num) for num in VERSION_INFO)
TITLE_VERSION = f'{TITLE} v{VERSION}'
MESSAGE_PREFIX = '[PYTHON]'
MENU_NAME = 'Copy...'
ACTION_NAME = 'Filepath to Clipboard'

MEDIA_HUB_OBJECTS = (
    flame.PyMediaHubFilesEntry,
    flame.PyMediaHubFilesFolder,
)

MEDIA_PANEL_OBJECTS = (
    flame.PyClip,
)

TIMELINE_OBJECTS = (
    flame.PySegment,
    flame.PyTransition,
)


def _message(string: str) -> None:
    """Print message to shell window and append global MESSAGE_PREFIX."""
    print(' '.join([MESSAGE_PREFIX, string]))


def _warning(string: str) -> None:
    """Print a message to the shell window and show it in a warning dialog.

    Args:
        string: The message to print and show.
    """
    _message(string)
    flame.messages.show_in_dialog(
        title=TITLE, message=string, type='warning', buttons=['Ok'])


def copy_to_clipboard(text: str) -> None:
    """Put text on the system clipboard, replacing what was there."""
    QtWidgets.QApplication.clipboard().setText(text)


def plural_s(item: Sized) -> str:
    """Get an 's' if the item does not have exactly one element.

    Used to add a trailing s to a name in an fstring if it should be plural.
    Zero or multiple will return a trailing s.

    Args:
        item: Anything with a length.

    Returns:
        An empty string if the length is 1, otherwise 's'.
    """
    return '' if len(item) == 1 else 's'


def _segment_path(segment: Any) -> str:
    """Get the path to copy for a segment.

    Args:
        segment: A `PySegment`.

    Returns:
        The clip location, in the format
        '/path/path/path/file.[0001-0100].ext', if the segment is an image
        sequence, meaning the file has an image sequence extension and covers
        a range of frames.  Otherwise the segment's file path.
    """
    if (
        is_image_sequence_file(segment.file_path)
        and segment.source_in != segment.source_out
    ):
        return clip_location(
            segment.file_path, segment.start_frame, segment.source_duration.frame)
    return segment.file_path


def _segments_video(clip: Any) -> Iterator[Any]:
    """Get the segments of every video track of every version of a clip.

    Args:
        clip: A `PyClip`.

    Yields:
        Each `PySegment`.
    """
    for version in clip.versions:
        for track in version.tracks:
            yield from track.segments


def _segments_audio(clip: Any) -> Iterator[Any]:
    """Get the segments of every channel of every audio track of a clip.

    Args:
        clip: A `PyClip`.

    Yields:
        Each `PySegment`.
    """
    for audio_track in clip.audio_tracks:
        for channel in audio_track.channels:
            yield from channel.segments


def get_paths_media_hub(selection: list[Any]) -> list[str]:
    """Get the path of each selected Media Hub item.

    Args:
        selection: The selected `PyMediaHubFilesEntry` and
            `PyMediaHubFilesFolder` objects.

    Returns:
        The paths, in selection order.
    """
    return [item.path for item in selection]


def get_paths_media_panel(selection: list[Any]) -> list[str]:
    """Get the path of each video and audio segment in the selected clips.

    Args:
        selection: The selected `PyClip` objects.

    Returns:
        The paths, in selection order, with each clip's video segments before
        its audio segments.  An image sequence is given as a clip location.
        Segments without a path are skipped.
    """
    return [
        _segment_path(segment)
        for clip in selection
        for segment in (*_segments_video(clip), *_segments_audio(clip))
        if segment.file_path
    ]


def get_paths_timeline(selection: list[Any]) -> list[str]:
    """Get the path of each selected segment.

    Skip PyTransitions that might be included in the selection due to a range
    of segments selection performed using shift + click.

    Args:
        selection: The selected `PySegment` and `PyTransition` objects.

    Returns:
        The paths, in selection order.  An image sequence is given as a clip
        location.  Segments without a path are skipped.
    """
    return [
        _segment_path(item)
        for item in selection
        if not isinstance(item, flame.PyTransition) and item.file_path
    ]


def _process_selection(
        selection: list[Any], get_paths: Callable[[list[Any]], list[str]]) -> None:
    """Copy the paths of the selection to the system clipboard.

    Each path is copied once, even if it is in the selection more than once.
    If no paths are found, the clipboard is left as it was and a
    warning is shown.

    Args:
        selection: The selected objects.
        get_paths: Takes the selection and returns the paths to copy.
    """
    _message(TITLE_VERSION)
    _message(f'Script called from {__file__}')
    paths = paths_unique(get_paths(selection))
    if paths:
        copy_to_clipboard('\n'.join(paths))
        _message(f'Sent {len(paths)} filepath{plural_s(paths)} to the clipboard.')
    else:
        _warning('No filepaths found.  Clipboard left as it was.')
    _message('Done!')


def process_selection_media_hub(selection: list[Any]) -> None:
    """Copy the paths of the selected Media Hub items to the clipboard."""
    _process_selection(selection, get_paths_media_hub)


def process_selection_media_panel(selection: list[Any]) -> None:
    """Copy the paths of the selected Media Panel clips to the clipboard."""
    _process_selection(selection, get_paths_media_panel)


def process_selection_timeline(selection: list[Any]) -> None:
    """Copy the paths of the selected Timeline segments to the clipboard."""
    _process_selection(selection, get_paths_timeline)


def scope_selection_media_hub(selection: list[Any]) -> bool:
    """Determine if the selection only contains supported Media Hub objects.

    Right-clicking empty space in the Media Hub passes an empty selection, so
    check there is something selected first.
    """
    return bool(selection) and all(
        isinstance(item, MEDIA_HUB_OBJECTS) for item in selection)


def scope_selection_media_panel(selection: list[Any]) -> bool:
    """Determine if the selection only contains supported Media Panel clips."""
    return all(isinstance(item, MEDIA_PANEL_OBJECTS) for item in selection)


def scope_selection_timeline(selection: list[Any]) -> bool:
    """Determine if the selection only contains supported Timeline objects.

    PyTransitions are included to allow an artist to perform a selection of a
    range of segments using shift + click for convenience.  Otherwise, they
    would be forced to select multiple segments using ctrl + click which is
    less convenient.  At least one other object must be selected, because
    PyTransitions themselves are not copied.
    """
    return (
        all(isinstance(item, TIMELINE_OBJECTS) for item in selection)
        and not all(isinstance(item, flame.PyTransition) for item in selection)
    )


def get_mediahub_files_custom_ui_actions() -> list[dict[str, Any]]:
    """Add right click menu item to the Media Hub."""
    action = {
        'name': ACTION_NAME,
        'isVisible': scope_selection_media_hub,
        'execute': process_selection_media_hub,
        'minimumVersion': '2025.0.0.0'
    }
    menu = {'name': MENU_NAME, 'actions': [action]}
    return [menu]


def get_media_panel_custom_ui_actions() -> list[dict[str, Any]]:
    """Add right click menu item to the Media Panel or Desktop Reels."""
    action = {
        'name': ACTION_NAME,
        'isVisible': scope_selection_media_panel,
        'execute': process_selection_media_panel,
        'minimumVersion': '2025.0.0.0'
    }
    menu = {'name': MENU_NAME, 'actions': [action]}
    return [menu]


def get_timeline_custom_ui_actions() -> list[dict[str, Any]]:
    """Add right click menu item to the Timeline."""
    action = {
        'name': ACTION_NAME,
        'isVisible': scope_selection_timeline,
        'execute': process_selection_timeline,
        'minimumVersion': '2025.0.0.0'
    }
    menu = {'name': MENU_NAME, 'actions': [action]}
    return [menu]
