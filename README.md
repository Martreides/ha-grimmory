# Grimmory

An unofficial custom Home Assistant integration for [Grimmory](https://grimmory.org). The integration uses the Grimmory API.

## Requirements

Requires Home Assistant Core 2026.9 or newer. Grimmory uses child devices for tracked books, a feature introduced in [Home Assistant Core 2026.9](https://contributors.home-assistant.io/blog/2026/10/22/child-devices/).

## Features

| Entity | Description |
| --- | --- |
| Book count | Number of books in the selected library, or across all libraries. |
| Read book count | Number of books marked as read in Grimmory. |
| Reading book count | Number of books marked as currently being read in Grimmory. |
| Bookdrop files pending review | Number of files in Grimmory's bookdrop queue awaiting review. |
| Last read book | Title of the last read book. Authors, series, last-read time, and read progress are available as attributes. |
| Kobo Sync Enabled | Whether Kobo sync is enabled in Grimmory. |
| Refresh libraries | Button to let Grimmory refresh the selected library, or every library when **All libraries** is selected. |
| Rescan bookdrop folder | Button to ask Grimmory to rescan its bookdrop folder. |
| Grimmory version | Update entity showing the installed and latest Grimmory versions. |
| Book read status | A sensor for each tracked book, shown on a child device under Grimmory. |
| Book read progress | A sensor for each tracked book showing progress from the selected source: Grimmory, KOReader, or Kobo. |
| Book last read | Timestamp of when each tracked book was last read. |
| Book cover | Image entity showing the cover of each tracked book. |
| Last read book child device | Always-present child device showing the latest book's title, read status, progress, last-read time, and cover. |

## Setup

After installing the integration, add Grimmory from **Settings → Devices & services → Add integration**. Enter the base URL of your Grimmory server (don't forget http:// or https://) and your Grimmory username and password. Then choose a specific library or All libraries, and select the source to use for book reading progress.

Username/password is the standard authentication method; OIDC is experimental. To use OIDC, add Home Assistant's callback URL (`<Home Assistant URL>/oauth2-callback`) as an additional allowed redirect URI in Grimmory's existing OIDC provider. No additional changes should be required.

To change the library or reading progress source later, open the Grimmory config entry, choose **Configure**, then select **Change additional settings**. You can also use **Reconfigure** from the config entry menu.

## Track an individual book

Open the Grimmory configuration entry, choose **Configure**, then select **Add a book** and enter the book's ID. You can find the ID in the book's URL: for example, in `http://192.168.1.17:6060/book/169?tab=view`, the book ID is `169` (the number after `/book/`).

Each tracked book appears as a child device with its read status, read progress, last-read time, and cover image.

If you selected a specific library during setup, the book must belong to that library. With **All libraries** selected, books from any library can be added.

To stop tracking a book, open **Configure** and select **Remove a book**.

## Installation

The Home Assistant Marketplace (formerly HACS) is the recommended installation method. Grimmory is available there by default, so you do not need to add this repository manually.

[![Open Grimmory in the Home Assistant Marketplace](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=Martreides&repository=ha-grimmory&category=integration)

### Manual
Copy `custom_components/grimmory` to the `custom_components` directory in your Home Assistant configuration.

Restart Home Assistant and add Grimmory through **Settings → Devices & services**.

## Troubleshooting

- **Book is not in the selected library:** Add a book from the configured library, or reconfigure the integration to use All libraries.

If the issue persists, [open an issue](https://github.com/Martreides/ha-grimmory/issues).

## Note

Current version: **1.1.0**. Features may continue to evolve; report issues through the [issue tracker](https://github.com/Martreides/ha-grimmory/issues).

## License

This project is licensed under the GNU General Public License v3.0 only. See [LICENSE](LICENSE).
