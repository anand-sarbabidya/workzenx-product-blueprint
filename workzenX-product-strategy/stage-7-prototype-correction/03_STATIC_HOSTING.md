# Static hosting requirements

The review package contains a Next.js static export.

## Requirements

- Serve the `01_interactive_prototype` folder with any static HTTP server.
- Do not open `index.html` directly from the file system. Asset URLs begin with `/_next/`.
- The server must return the files under `/_next/` from the export root.
- No Node server, database, environment secret, or network integration is required at runtime.
- The simulation stores fictional state in the browser under `workzenx-prototype-v2`.

## Reproducible build

```bash
cd prototype
npm install
npm test
npm run build:static
python3 -m http.server 43217 --bind 127.0.0.1 --directory out
```

`build:static` sets `NEXT_STATIC_EXPORT=1`. That build uses `output: "export"` and `trailingSlash: true`, and it does not enable Cache Components.

## What this export is not

It is not a production deployment. It has no authentication, payment processor, or live tenant database.
