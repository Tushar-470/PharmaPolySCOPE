## Summary

Describe what this pull request changes and why.

## Type of Change

- [ ] Bug fix (non-breaking issue fix)
- [ ] New scientific / CLI / UI feature
- [ ] Documentation / curated benchmark profile addition (with provenance DOI/source)
- [ ] CI / packaging / test cleanup

## Scientific & Repository Integrity Checklist

- [ ] No frozen files in `tests/v2/v15_golden_hashes.json` or `tests/v2/v15_shared_compatibility_manifest.json` were modified.
- [ ] `src/asd_mcda/v2/` remains isolated from legacy `v1.5` modules (`test_zero_v15_import_dependencies`).
- [ ] Existing and new `pytest` suites pass with a clean working tree (`git status`).
- [ ] UI changes verified via `cd frontend && npm run build`.
