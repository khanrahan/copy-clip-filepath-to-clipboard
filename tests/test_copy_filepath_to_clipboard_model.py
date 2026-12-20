"""Tests for the image sequence check and the clip location format."""

from copy_filepath_to_clipboard_model import (
    clip_location,
    is_image_sequence_file,
    paths_unique,
)


def test_clip_location() -> None:
    assert clip_location('/job/shot/plate.1001.exr', 1001, 10) == (
        '/job/shot/plate.[1001-1010].exr'
    )


def test_clip_location_underscore_separator() -> None:
    assert clip_location('/job/plate_1001.exr', 1001, 10) == (
        '/job/plate_[1001-1010].exr'
    )


def test_clip_location_padded_frames() -> None:
    assert clip_location('/job/plate.0001.exr', 1, 10) == (
        '/job/plate.[0001-0010].exr'
    )


def test_clip_location_no_frame_digits() -> None:
    assert clip_location('/job/plate.exr', 1001, 10) == (
        '/job/plate[1001-1010].exr'
    )


def test_clip_location_frames_wider_than_padding() -> None:
    assert clip_location('/job/plate.999.exr', 999, 7) == (
        '/job/plate.[999-1005].exr'
    )
    assert clip_location('/job/plate.0998.exr', 998, 5) == (
        '/job/plate.[0998-1002].exr'
    )


def test_is_image_sequence_file() -> None:
    for extension in (
        'ari', 'cin', 'dpx', 'exr', 'jpeg', 'jpg', 'png', 'tga', 'tif', 'tiff'
    ):
        assert is_image_sequence_file(f'/job/plate.1001.{extension}')


def test_is_image_sequence_file_any_case() -> None:
    assert is_image_sequence_file('/job/plate.1001.EXR')
    assert is_image_sequence_file('/job/plate.1001.Tiff')


def test_is_image_sequence_file_other_extensions() -> None:
    assert not is_image_sequence_file('/job/plate.mov')
    assert not is_image_sequence_file('/job/plate.wav')


def test_is_image_sequence_file_whole_extension() -> None:
    assert not is_image_sequence_file('/job/plate.myexr')
    assert not is_image_sequence_file('/job/plate_exr')


def test_paths_unique_keeps_first_seen_order() -> None:
    assert paths_unique(['/b.mov', '/a.mov', '/b.mov', '/c.mov', '/a.mov']) == [
        '/b.mov',
        '/a.mov',
        '/c.mov',
    ]


def test_paths_unique_empty() -> None:
    assert paths_unique([]) == []
