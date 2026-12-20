# Evening Flight for Raycast

[Raycast Pro](https://manual.raycast.com/themes) is required for custom themes. Both variants use Raycast’s **Dark** appearance. Day keeps the indigo sky and apricot loader; Night uses deep ink and shoreline gold.

## Import on macOS

Open the [Day import URL](Evening%20Flight%20Day.url.txt) or [Night import URL](Evening%20Flight%20Night.url.txt). Copy the entire `raycast://theme?…` line into Safari’s address bar, press Return and allow Safari to open Raycast. Confirm the import.

With a local copy, you can instead run either command from the repository root:

```sh
open "$(cat 'macos/raycast/Evening Flight Day.url.txt')"
```

```sh
open "$(cat 'macos/raycast/Evening Flight Night.url.txt')"
```

Run **Switch Theme** in Raycast to choose a variant. To remove one, switch away from it, open **Theme Studio**, right-click the theme and choose **Delete**.

The import URLs contain the full palette. They do not rely on a gallery listing. [Day JSON](Evening%20Flight%20Day.json) and [Night JSON](Evening%20Flight%20Night.json) are the corresponding Theme Studio data for inspection or conversion; use the URLs to install.
