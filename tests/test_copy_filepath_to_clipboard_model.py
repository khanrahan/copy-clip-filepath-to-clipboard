"""Tests for the image sequence check and the clip location format."""

from copy_filepath_to_clipboard_model import (
    clip_location,
    is_image_sequence_file,
)


def test_clip_location() -> None:
    # The directory is joined with a dot instead of a slash.
    assert clip_location('/job/shot.plate.1001.exr', 1001, 10) == (
        '/job.shot.plate.[1001-1010].exr'
    )


def test_clip_location_underscore_separator() -> None:
    assert clip_location('/job/plate_1001.exr', 1001, 10) == (
        '/job.plate_[1001-1010].exr'
    )


def test_clip_location_padded_frames() -> None:
    # The padding is lost.
    assert clip_location('/job/plate.0001.exr', 1, 10) == (
        '/job.plate.[1-10].exr'
    )


def test_clip_location_no_frame_digits() -> None:
    # The file name is lost.
    assert clip_location('/job/plate.exr', 1001, 10) == '/job.[1001-1010].exr'


def test_is_image_sequence_file() -> None:
    for extension in ('dpx', 'exr', 'jpg', 'png', 'tif'):
        assert is_image_sequence_file(f'/job/plate.1001.{extension}')


def test_is_image_sequence_file_other_extensions() -> None:
    assert not is_image_sequence_file('/job/plate.mov')
    assert not is_image_sequence_file('/job/plate.wav')


def test_is_image_sequence_file_misses() -> None:
    # Possible bugs: these are image sequences but are not recognised.  See
    # TODO.md.
    assert not is_image_sequence_file('/job/plate.1001.EXR')
    assert not is_image_sequence_file('/job/plate.1001.tiff')
    assert not is_image_sequence_file('/job/plate.1001.jpeg')
