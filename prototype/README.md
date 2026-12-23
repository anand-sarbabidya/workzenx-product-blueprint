# workzenX demonstration

This is an interactive simulated workzenX application. A reviewer can follow a guided journey or explore the same fictional records.

It is not a production system. It does not contact live identity, payment, channel, or payroll services. Open stakeholder decisions stay labeled.

The stakeholder OZ Workforce HTML is an explanatory reference only. This interface is original.

## Run the development server

```bash
cd prototype
npm install
npm run dev
```

The development server listens on `http://127.0.0.1:43127`.

## Regression tests

```bash
cd prototype
npm test
```

## Static export

The packaged review copy is a static export. Open `index.html` from the file system will not load the Next.js assets, because those assets use absolute `/_next/` paths.

```bash
cd prototype
npm install
npm run build:static
python3 -m http.server 43217 --bind 127.0.0.1 --directory out
```

Then open `http://127.0.0.1:43217/`.

Hosting requirements:

- Serve the export folder over HTTP or HTTPS.
- The host must serve `/_next/` assets from the export root.
- No application server, database, or secret is required.
- Browser storage keeps the fictional simulation in `localStorage` key `workzenx-prototype-v2`.

`npm run build:static` sets `NEXT_STATIC_EXPORT=1`, which enables `output: "export"` and `trailingSlash`. The development configuration keeps Cache Components on. Cache Components are not used for the static export.

## Suggested review

1. Use Guided demonstration and Continue to walk the seven stages.
2. Use Explore software and the quick-start scenarios for attendance, hotel, restaurant, software work, and two attendance businesses.
3. Open Evidence on an operational screen for the recorded source and open decisions.
4. Use exception checks only when testing a refusal.
