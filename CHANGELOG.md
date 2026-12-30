# Changelog

## 0.2.4 (2026-12-29)

### Fixed
- PDF and PNG sheet music works with Verovio 6.5, released 2026-12-20. It moved the music font out of `Leipzig.css`, so fresh installs of 0.2.3 failed with `FileNotFoundError`. Both the old and new layouts are supported.
- The hosted connector no longer serves `subscriptions/listen` (MCP 2026-07-28). Its tools never change, so there is nothing to send; it now answers "Method not found" at once instead of holding an idle, billed stream until the 60-second timeout.

## 0.2.3 (2026-12-17)

### Fixed
- Works on Windows. Sheet music (SVG, PDF, PNG) no longer fails to save under a non-UTF-8 locale, multi-page output is named correctly, and the hosted service's results hide its scratch folder on every platform (#11, reported by @maoji-y).

### Also
- Every change is now tested on Linux, Windows and macOS before it can merge or deploy.

## 0.2.2 (2026-12-17)

### Fixed
- The hosted connector no longer holds `GET /mcp` streams open. It never sends unprompted messages, so it now answers with 405, as the MCP spec allows, instead of keeping an idle, billed connection until the request timeout. Clients carry on over POST.
- `scoreproof --version`, the MCP server and the hosted `/health` page reported 0.1.0 whatever version was installed. They now report the real version.

### Also
- The hosted service logs each MCP call's method, tool and duration, so slow or stuck calls can be traced. It records only a link's host and the length of pasted content, never the music itself.
- `deploy/cloudrun.sh` sets a 60-second request timeout. Every normal request finishes in a few seconds.

## 0.2.1 (2026-12-10)

Thanks to our first community contributors, @maoji-y and @Beehtrix!

### New
- MIDI played on a keyboard or in a DAW now keeps its drum tracks. Each drum track is written on a percussion staff, with x noteheads for hi-hats and cymbals, and drum fills get their own triplet or 16th grid (#9, @maoji-y).

### Fixed
- Chords tied across a barline are no longer reported as changed after a round trip through ABC. The ABC file kept the tie; the note-by-note check was misreading it (#8, @Beehtrix).

## 0.2.0 (2026-11-05)

### New: run Scoreproof as a web service
- `scoreproof serve` starts a remote MCP connector at `/mcp`, plus a drop page at `/` where people can convert files in the browser. Install it with `pip install "scoreproof[hosted]"`.
- It works from claude.ai, the Claude desktop and mobile apps, and ChatGPT. The tools take a link to a file, or the music as text (such as ABC), and return download links.
- Built for public hosting: per-address rate limits, a 10 MB file limit, and downloads only from public https addresses. Files are kept in Cloud Storage or a local folder and deleted after 24 hours.
- Includes a Dockerfile and `deploy/cloudrun.sh`, a one-command, re-runnable Cloud Run deploy.
- A free public instance runs at https://scoreproof-fkkuctjokq-uc.a.run.app. Add `/mcp` to that address to use it as a connector.

### Fixed
- Sheet music made from ABC files no longer comes out without clefs. Each part now gets the clef that suits its range, treble or bass.

### Also
- A Claude Code plugin: `/plugin install scoreproof --marketplace asampat3090/scoreproof`.
- The MCP registry listing now includes the hosted connector as well as the local `uvx` server.

## 0.1.0

First release.
