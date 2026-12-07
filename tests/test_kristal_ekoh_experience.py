from copy import deepcopy
from pathlib import Path
from tempfile import TemporaryDirectory
import importlib.util
import json
import os
import unittest

import arketype

ROOT = arketype.ROOT / 'contracts/kristal-ekoh'
SPEC = importlib.util.spec_from_file_location('ekoh_experience', ROOT / 'experience.py')
experience = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(experience)


class ExperienceTests(unittest.TestCase):
    def setUp(self):
        try:
            import jsonschema
        except ImportError:
            self.skipTest('Optional jsonschema design validator not installed')
        self.js = jsonschema
        self.payload = experience.load_candidate(ROOT / 'fakeplant-experience.example.json')
        self.first = next(iter(self.payload['experiences']))
        self.entry = self.payload['experiences'][self.first]

    def reject(self):
        with self.assertRaises((ValueError, self.js.ValidationError)):
            experience.validate_candidate(self.payload)

    def test_distinct_experiences_and_real_esco_refs(self):
        receipt = arketype.read_json(ROOT / 'esco-example-verification.json')
        concepts = {r['uri']:r for r in receipt['concepts']}
        self.assertEqual(len(concepts), 6)
        self.assertEqual(len(self.payload['experiences']), 5)
        refs = []
        for e in self.payload['experiences'].values():
            for key, kind in [('occupation_refs','occupation'),('skill_refs','skill'),('knowledge_refs','knowledge')]:
                for uri in e['semantic_refs'][key]:
                    self.assertEqual(concepts[uri]['type'], kind)
                    self.assertEqual(concepts[uri]['status'], 'released')
            refs.extend(e['semantic_refs']['skill_refs'])
        self.assertLess(len(set(refs)),len(refs))
        self.assertIn('contribution_unknown',[e['performance_state'] for e in self.payload['experiences'].values()])

    def test_legacy_schema_and_example_unchanged_in_contract(self):
        old = arketype.read_json(ROOT / 'fakeplant-karim.example.json')
        self.js.Draft202012Validator(arketype.read_json(ROOT / 'portfolio.schema.json')).validate(old)
        with self.assertRaises(self.js.ValidationError):
            experience.validate_candidate(old)
        self.assertEqual(old['format'],'arketype.kristal-ekoh.candidate/0.1')

    def test_unknown_must_not_contain_zero(self):
        self.entry['valuations'][1]['value'] = 0
        self.reject()

    def test_scalar_requires_method_and_scale(self):
        self.entry['valuations'][0].update(value_semantics='scalar',value=0.8)
        experience.validate_candidate(self.payload)
        del self.entry['valuations'][0]['scale']
        self.reject()

    def test_teaching_independent(self):
        self.entry['valuations'][0]['value'] = 'can_teach'
        self.reject()

    def test_attestation_needs_evidence(self):
        self.entry['valuations'][0]['basis'] = 'attested'
        self.reject()

    def test_wrong_self_subject(self):
        self.entry['valuations'][0]['assessed_by']='urn:other:person'
        self.reject()

    def test_type_overlap_and_invalid_uri(self):
        other=deepcopy(self.payload)
        self.entry['semantic_refs']['knowledge_refs'].append(self.entry['semantic_refs']['skill_refs'][0])
        self.reject()
        self.payload=other
        self.payload['experiences'][self.first]['semantic_refs']['skill_refs']=['https://example.invalid/fake']
        self.reject()

    def test_lineage_and_source_scope(self):
        other=deepcopy(self.payload)
        self.entry.update(revision=2,supersedes_revision=2)
        self.reject()
        self.payload=other
        e=self.payload['experiences'][self.first]
        e['orgo_task']={'owner_ref':'urn:orgo:demo','world_ref':'urn:world:demo','organization_ref':'urn:wrong:org','task_ref':'urn:task:demo','revision':1}
        self.reject()

    def test_duplicate_json_keys_rejected(self):
        with TemporaryDirectory() as td:
            p=Path(td)/'duplicate.json';p.write_text('{"revision":1,"revision":2}')
            with self.assertRaisesRegex(ValueError,'Duplicate JSON key'):
                experience.load_candidate(p)

    def test_draft_matches_example_and_no_native_identifiers(self):
        draft=experience.draft_v6(self.payload,created_at='2026-12-07T00:00:00Z')
        self.assertEqual(draft,arketype.read_json(ROOT / 'fakeplant-v6-draft.example.json'))
        self.assertEqual(draft['artifact_status'],'draft')
        self.assertNotIn('state_id',draft)
        self.assertTrue(all(a['assertion_status']=='claimed' for a in draft['assertions']))
        fw=os.getenv('ARKETYPE_EKOH_FRAMEWORK')
        if fw:
            schema=arketype.read_json(Path(fw)/'schemas/v6/kristal-state.schema.json')
            self.js.Draft202012Validator(schema,format_checker=self.js.FormatChecker()).validate(draft)

    def test_excerpt_minimized_not_authorization(self):
        preview=experience.preview_excerpt(self.payload,[self.first])
        self.js.Draft202012Validator(arketype.read_json(ROOT / 'excerpt-preview.schema.json')).validate(preview)
        self.assertEqual(preview,arketype.read_json(ROOT / 'fakeplant-excerpt-preview.example.json'))
        for key in ['context','valuations','evidence_refs','provenance_refs','validation_refs','task','authorized']:
            self.assertNotIn(key,preview['experiences'][0])
        self.assertNotIn('authorized',preview)
        with self.assertRaises(ValueError): experience.preview_excerpt(self.payload,[self.first,self.first])
        with self.assertRaises(ValueError): experience.preview_excerpt(self.payload,['urn:missing'])

    def test_new_workspace_carries_both_schemas_but_no_demo_data(self):
        with TemporaryDirectory() as td:
            w=arketype.create('dossier-suivi','experience-test','Experience',td,usage_profile='kristal-ekoh',authoring='v11')
            for name,source in [('kristal-ekoh.schema.json','portfolio.schema.json'),('kristal-ekoh-experience.schema.json','experience.schema.json'),('kristal-ekoh-excerpt-preview.schema.json','excerpt-preview.schema.json')]:
                self.assertEqual((w/'design'/name).read_bytes(),(ROOT/source).read_bytes())
            self.assertTrue((w/'docs/EXPERIENCE.md').is_file())
            self.assertFalse(list(w.rglob('*fakeplant*')))
            self.assertFalse(arketype.read_json(w/'canon/state.index.json').get('artifacts'))
