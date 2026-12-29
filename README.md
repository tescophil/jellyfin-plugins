# Jellyfin plugins

One Jellyfin plugin repository with all of these:

- [BBC TV](https://github.com/tescophil/jellyfin-plugin-bbc-livetv)
- [Pluto TV](https://github.com/tescophil/jellyfin-plugin-plutotv)
- [Plex TV](https://github.com/tescophil/jellyfin-plugin-plextv)
- [Samsung TV](https://github.com/tescophil/jellyfin-plugin-samsungtv)
- [Now and Next](https://github.com/tescophil/jellyfin-plugin-nownext)
- [Stream Monitor](https://github.com/tescophil/jellyfin-plugin-streammonitor)
- [WhisperSubs](https://github.com/tescophil/whisper-subs) (fork)

## Install

1. In Jellyfin, open **Dashboard > Plugins > Repositories** (on 10.11: **Dashboard > Plugins > Manage Repositories**) and add:
   `https://raw.githubusercontent.com/tescophil/jellyfin-plugins/main/manifest.json`
2. Open **Catalog** and install the plugins you want.
3. Restart Jellyfin.

## How it works

`manifest.json` is made by `combine.py` from the plugins' own manifests, listed in `plugins.txt`. A GitHub Action runs it
every hour, so a new release shows up here within an hour or so. Don't edit `manifest.json` by hand.

To add a plugin, add its manifest address to `plugins.txt`.
