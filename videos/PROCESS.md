# Neo Shorts Video Process

## Quick Steps

1. **Script** — Write in Google Doc
2. **Setup** — Better Display to mirror monitor to teleprompter
3. **Record** — Screen Studio, 4:3 ratio (3236×2304), multiple takes if needed
4. **Edit** — Screen Studio: cut, zoom, add talking head
5. **Export** — Duplicate project, resize, export:
   - 9:16 vertical for Shorts
   - 16:9 wide for YouTube
6. **Subtitles** — Descript: add captions, export final

---

## Details

### Recording Setup

- **Format:** 4:3 (3236×2304) — allows cropping to both 9:16 and 16:9
- **Captures:** Screen + mic + webcam simultaneously
- **Teleprompter:** Use Better Display to mirror script to TV

### Screen Studio Export

Duplicate the project for each aspect ratio:

| Version | Aspect | Resolution | Use |
|---------|--------|------------|-----|
| Short | 9:16 | 1080×1920 | YouTube Shorts |
| Wide | 16:9 | 3840×2160 | Regular YouTube |

### Descript

- Import Screen Studio export
- Add captions
- Final export

---

## File Structure

```text
Google Drive: My Drive/Projects/videos/neo shorts/[video-name]/
├── Script | [Video Name].gdoc
├── 001.mp4                    # Take 1
├── 002.screenstudio/          # Take 2 (best)
├── 002-short.screenstudio/    # Copy for 9:16 export
├── 002-wide.screenstudio/     # Copy for 16:9 export
└── final-descript.mp4         # Final with captions
```

## Reference

See `reference-finding-aws-policy-violations/` for a completed example with transcript and GIFs.
