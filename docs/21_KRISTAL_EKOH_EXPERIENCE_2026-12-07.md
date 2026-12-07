# PRF-24 — expérience contextualisée (2026-12-07)

Status: design candidate, not admission or release qualification. See [contract](../contracts/kristal-ekoh/EXPERIENCE.md) and [schema](../contracts/kristal-ekoh/experience.schema.json). Source: SmartDump 20261206_195125 (Arketype) and 20261206_195208 (reference Framework and Kit). The historical candidate 0.1 and examples, 19 historical templates, published release baseline and Kit pins are preserved.

## Evidence from the preparation environment

| Check | Result |
| --- | --- |
| Targeted PRF-24 tests | 14/14 passed (1 historical, 13 new), Python 3.13 with jsonschema |
| Framework v6 schema validation | Passed for the derived draft example; no native admission or semantic certification |
| Six example ESCO URIs | Verified against the selected subjects of the official 1.2.1 Turtle archive: exact occupation/skill/knowledge types and released status; see receipt |
| CLI profiles | PRF-24 still maps to dossier-suivi |
| Blank workspace Kit check | legacy 3.2.4, bundled 4.0.0-draft.3 and explicitly pinned external 4.0.0-draft.4 all return 0; draft.3/.4 warn about stale derived discovery metadata, no canon seeded |
| Full test suite before / after | 94 tests (84 pass, 4 skip, 3 errors, 3 failures) → 107 (97 pass, 4 skip, same 3 errors and 3 failures). All six nonpassing tests existed before this change. Missing original SVG and historical build receipts in the snapshot; not a release qualification. |
| HTML catalogue | Regenerated from JSON; existing active profiles unchanged except PRF-24 |

The printable PDF cannot be regenerated from this snapshot because `assets/logo-k.svg` is absent. Preserve the exact approved logo; rebuild locally with the existing `catalogue/creer_pdf.py` process and its dependencies when available. No assets or historical build receipts have been fabricated, no full release or Wiki publication performed. Windows PS7 and actual native admission remain unqualified.

## Handoff and limits

- Arketype proposes the experience candidate and bounded excerpt preview; this is not the final authenticated Konnaxion admission format. The scope, subject binding, grants, exact revision replay, revocation and evidence qualification must be implemented by the consuming owner. Orgo references are logical URNs requiring owner agreement.
- The native v6 artifact is a structural draft, generated from the same candidate fixture. Konnaxion remains pinned to Kristal 7.0.0-draft.3.1; the supplied Framework 11.0.0-draft.4 is not that runtime. No native v7 mapping or v11 activation proved. Do not mint identities or infer the meaning of permissive schema extensions.
- The old 0.1 format remains readable. No automatic conversion of acquisitions into fictitious tasks. No expertise or certification scores inferred; CertifiKation is deferred.

## Windows operator qualification — initial run (2026-12-07)

The operator applied GA successfully under PS7 7.6.10 and Python 3.11.9. Targeted tests: 14/14; three blank Kit checks returned zero (draft.3/.4 still warn about stale derived discovery metadata). Full suite: 107 tests, 102 passed, four skipped and one error in the pre-existing `catalogue/renderer.py` (same-quote f-string syntax requiring Python 3.12). The historical asset/receipt checks passed on the operator checkout. Fix01 extracts the three SVG color expressions to local variables, preserving rendered output and Python 3.10+ syntax. Repeat the full Windows qualification before GitSink; no new admission, release or publication claim.
