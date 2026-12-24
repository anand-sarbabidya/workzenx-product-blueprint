# workzenX Stage 13 prototype

This is the interactive workzenX demonstration. The previously tested prototype is preserved in `prototype-historical/`.

It is not a production system. Records are fictional. Open stakeholder decisions stay labeled.

## Run

```bash
npm install
npm run dev
```

The development server listens on `http://127.0.0.1:43127`.

## Test

```bash
npm test
```

## Static export

```bash
npm run build:static
python3 -m http.server 43217 --bind 127.0.0.1 --directory out
```

The demonstration guide is `workzenX-product-strategy/stage-13/02_DEMONSTRATION_GUIDE.md`.
