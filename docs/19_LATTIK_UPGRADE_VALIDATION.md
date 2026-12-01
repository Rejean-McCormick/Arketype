# LattiK extension — snapshot validation and installation

2026-11-30 · local source overlay against `znapshot_arketype_11301444.zip`.

The declared release remains 1.6.0; this extension is unreleased. The ZIP contains changed/new source files at repository root, not a replacement repository. Extract over the matching local checkout after committing/backing up local changes. Review the diff. No file deletion is required. Existing assets, model templates, generated receipts, and release inventory files are not overwritten by the overlay.

## Verification

- Baseline: 87 tests, 77 passed, 3 failures, 3 errors, 4 skipped.
- Updated: 93 tests, 83 passed, 3 failures, 3 errors, 4 skipped. All six new LattiK tests passed (including JSON Schema validation with the optional `jsonschema` package installed in the test environment).
- The same six historical test names fail/error in both suites: `test_new_build_receipts_match_their_models`, `test_19_historic_models_have_no_canon_mutation_and_valid_receipts`, `test_logo_exact_svg_from_user`, `test_integrity`, `test_all_kits_check_locally`, `test_logo_is_available_in_both_visual_interfaces`. The source snapshot omits the 19 generated v9 build receipts and logo assets. `validate` is therefore not green. This is not evidence that the full local checkout lacks them.
- New profile, recipe, taxonomy, diagram, recognition, neutral workspace creation and scope boundary tested. Existing ARK catalogue and model bytes are unchanged. No real LattiK navigation engine or HDFS/Spark runtime was built by this update. No GUI visual smoke test or native Windows test.
- The HTML catalogue is regenerated. Historical release manifests are intentionally not regenerated from the incomplete snapshot; do not treat them as current overlay integrity proofs.

## Recheck in the complete checkout

```sh
python arketype.py profile navigation-cristalline
python arketype.py create --profile navigation-cristalline --slug lattik-pilot --title "LattiK pilot" --parent . --dry-run
python -m unittest discover -s tests -v
python arketype.py validate --check-kit
python arketype.py build-html
```

If local receipts are missing, the existing CI workflow documents the per-model `python outils/kristal.py build-v9 <model>` command to generate derived candidates. Restore the original user-supplied logo from the full checkout rather than generating a substitute. Once the complete checkout is validated, regenerate the byte-level inventory with `python tools/build_release.py`, then `python tools/build_release.py --verify` before an authorized release. No global version or canonical identity is allocated by this overlay.
