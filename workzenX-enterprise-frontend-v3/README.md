# workzenX Enterprise Frontend V3

Interactive product demonstration. Not a production application. Stage 16 detailed engineering design and production implementation remain unauthorized.

React, TypeScript, and Ant Design are used for this prototype only. That choice does not approve the production stack. Records and services are simulated in the browser.

## Run

```bash
npm install
npm run dev
```

The development server listens on `http://127.0.0.1:43261`.

```bash
npm test
npm run build
```

`npm test` reruns the Stage 13 regression checks against the V3 simulation, the V3 interaction checks, and the audit correction checks. Also rerun the original Stage 13 suite with `npm run test:stage13`.

The deployable static export is written to `dist/` by the build and copied to `export/`.

## Use

The application opens on the fictional Northline Hotel. Use Scenario library to load another ready scenario, Start guided journey for the customer setup path, or Explore freely. Reset demonstration restores Northline Holdings.

The role selector is a demonstration control, not authentication. A role without membership cannot open another business.

## Records

- [Functional coverage matrix](04_FUNCTIONAL_COVERAGE_MATRIX.csv)
- [Demonstration scenario guide](05_DEMONSTRATION_SCENARIO_GUIDE.md)
- [QA and bug report](06_QA_AND_BUG_REPORT.md)
- Earlier examination and plan: `01_STAGE13_EXAMINATION.md`, `02_V3_DESIGN_AND_IMPLEMENTATION_PLAN.md`, `03_PRESERVATION_AND_BOUNDARIES.md`

The Stage 13 prototype in `../prototype/` is unchanged.
