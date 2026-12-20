# Evening Flight for Xcode

[Day](Evening%20Flight%20Day.xccolortheme) pairs cream text with indigo. [Night](Evening%20Flight%20Night.xccolortheme) shifts to ice blue on ink. Both are dark editor themes, with warm keywords and cursors, green strings and blue function calls. They also style the debug console, documentation and scrollbar markers. The editor uses 13 pt SF Mono, included with Xcode.

## Install

1. Quit Xcode. Download the raw `.xccolortheme` file for either variant, or use both files from this folder.
2. In Finder, press **⇧⌘G** and open `~/Library/Developer/Xcode/UserData/`. Create `FontAndColorThemes` there if needed, then copy the files into it. Keep a backup if you've customized a theme with the same name.
3. Reopen Xcode and choose **Xcode → Settings → Themes**. Select **Evening Flight Day** or **Evening Flight Night**.

Alternatively, with Xcode closed, install both from the repository root without overwriting existing files:

```sh
themes="$HOME/Library/Developer/Xcode/UserData/FontAndColorThemes"
mkdir -p "$themes" && cp -n macos/xcode/Evening\ Flight\ *.xccolortheme "$themes/"
```

To uninstall, select another theme, quit Xcode and move the Evening Flight files out of `FontAndColorThemes`.
