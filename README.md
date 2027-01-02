# VOD recovery

[![CI](https://github.com/hu553in/vod-recovery/actions/workflows/ci.yml/badge.svg)](https://github.com/hu553in/vod-recovery/actions/workflows/ci.yml)

Interactive CLI that finds recoverable hidden Twitch VOD playlists and downloads them with `ffmpeg`.
It also downloads or plays remote M3U8 URLs and local playlists.

## Requirements

- Python 3.15 or newer
- `uv`
- Network access to Twitch, VodVod (for recent streams), and playlist hosts
- Optional: `ffmpeg` and `ffprobe` in `PATH` (falls back to `static-ffmpeg` if missing)
- Optional: `ffplay`, `mpv`, VLC, or MPC-HC for playback

## Setup

Install as a `uv` tool:

```bash
uv tool install git+https://github.com/hu553in/vod-recovery.git
```

Or run without installing:

```bash
uvx --from git+https://github.com/hu553in/vod-recovery.git vod-recovery
```

## Configuration

Settings live in the platform-specific user config directory. The CLI loads and rewrites
`settings.toml` at startup, creating it with defaults on first run.

| Name                   | Default                  | Description                                                      |
| ---------------------- | ------------------------ | ---------------------------------------------------------------- |
| `check_segments`       | `false`                  | Try to validate segments for remote playlists before downloading |
| `always_best_quality`  | `false`                  | Select the best available quality automatically                  |
| `default_directory`    | user downloads directory | Download output directory                                        |
| `default_video_format` | `.mp4`                   | Output container format                                          |
| `playback_command`     | `""`                     | Playback command or path, blank means auto                       |

Supported output containers: `.mp4`, `.mkv`, `.mov`, `.avi`, `.ts`.

When `playback_command` is blank or unusable, the CLI tries `ffplay`, `mpv`, `vlc`, `mpc-hc64`, and
`mpc-hc` on `PATH` in that order, then searches installed player apps on macOS and Windows.

## Usage

```bash
vod-recovery
```

Run from a checkout:

```bash
uv run --locked --no-dev vod-recovery
```

## Runtime behavior

- The search queues the exact stream timestamp first and checks nearby candidates concurrently
- Warns when a stream is older than 60 days and stops M3U8 search after 60 seconds
- Writes generated playlists and downloads to `default_directory`, falling back to the system
  Downloads directory if it cannot be created; removes generated playlists after a successful
  download while leaving user-supplied local playlists in place

## Development

Requires Make, Bun, `lefthook`, `actionlint`, and `shellcheck`.

```bash
make install-deps
make check
```

Run `make check-static` to skip vulnerability, build, and test checks. Append `-fix` to either
target to apply fixes first. For optional Git hooks, install Cocogitto (`cog`) and run
`lefthook install`.

## License

[MIT](LICENSE)
