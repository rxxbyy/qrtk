# QR Generator

Basic QR code generator desktop app (Tkinter).

## Run locally

```bash
uv sync
uv run python gui.py
```

Type text or a URL, click **Generate**, then **Save…** to write a PNG.

## Windows .exe

Every push to `main` builds `QRGenerator.exe` and uploads it as a workflow
artifact (Actions tab → run → Artifacts). Push a tag like `v1.0.0` to also
publish it to a GitHub Release.
