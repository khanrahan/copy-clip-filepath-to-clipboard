# Copy Filepath to Clipboard

Plugin for [Autodesk Flame software](http://www.autodesk.com/products/flame).

Copy the source filepaths of the selected items.  Each filepath is copied once, even if it is selected more than once.  In the Media Panel, the audio filepaths of the selected clips are copied too.

## Example
The format will match what is listed in the **Clip Location** column in the Conform tab.  For example:

`/path/path/path/file.[0001-0100].ext`

## Compatibility
|Release Version|Flame Version|
|---|---|
|v1.X.X|Flame 2025 and up|

## Installation

### Flame 2025 and newer
Download the latest release from [Github](https://github.com/khanrahan/copy-clip-filepath-to-clipboard/releases).

Extract the zip and copy the `copy-clip-filepath-to-clipboard-#.#.#/` folder as follows:

To make available to all users on the workstation, copy the folder to `/opt/Autodesk/shared/python/`

For specific users, copy the folder to the appropriate path below...
|Platform|Path|
|---|---|
|Linux|`/home/<user_name>/flame/python/`|
|Mac|`/Users/<user_name>/Library/Preferences/Autodesk/flame/python/`|

**Upgrading from an earlier release?** Delete the old single `copy_filepath_to_clipboard.py` from your python folder first.  Otherwise Flame loads both copies, which could show the menu items twice.

### Last Step
Finally, inside of Flame, go to Flame (fish) menu `>` Python `>` Rescan Python Hooks

## Menus
- Right-click selected items on the Desktop `>` Copy... `>` Filepath to Clipboard
- Right-click selected items on the MediaHub `>` Copy... `>` Filepath to Clipboard
- Right-click selected items in the Media Panel `>` Copy... `>` Filepath to Clipboard
- Right-click selected items in the Timeline `>` Copy... `>` Filepath to Clipboard

## Acknowledgements
Many thanks to [pyflame.com](http://www.pyflame.com)
