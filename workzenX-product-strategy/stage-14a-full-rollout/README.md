# Stage 14A authoritative specification rollout

This directory is the Stage 14A functional specification package. It is not an implementation and it does not approve architecture or production work. The citation correction recorded after conditional acceptance is in `REQUIREMENT_CITATION_CORRECTION.md`.

Read `MASTER_INDEX.md` first. The authoritative source is `AUTHORITATIVE_FEATURE_RECORDS.json`. Derived catalogs are rendered by `tools/build_authoritative_rollout.py` and checked by `tools/validate_rollout.py`.

```bash
python3 tools/build_authoritative_rollout.py
python3 tools/validate_rollout.py
python3 tools/write_rollout_delivery.py
```

The scripts structure, render, and validate reviewed text. They do not invent feature behavior from feature titles.
