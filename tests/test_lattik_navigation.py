import json
from pathlib import Path
import tempfile
import unittest
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import arketype
from use_cases import recognize, inspect_local, scope_guidance

class LattiKNavigationTests(unittest.TestCase):
    def test_profile_recipe_and_taxonomy(self):
        p=arketype.use_case_profile('navigation-cristalline')
        self.assertEqual(p['id'],'PRF-23')
        r=arketype.assembly(p['assemblage_reference'])
        self.assertEqual(r['primary_archetype'],p['primary_archetype'])
        self.assertEqual({c['archetype'] for c in r['components']},set(p['supporting_archetypes']))
        self.assertTrue(all(c['status']=='unresolved' for c in r['components']))
        self.assertFalse(r['publication_authorization'])
        axes=arketype.read_json(arketype.ROOT/'inventaires/taxonomie-usages.json')['axes']
        self.assertIn(p['usage_family'],axes['usage_family']['values'])
        self.assertTrue(set(p['integration_targets'])<=set(axes['integrations']['values']))
        self.assertTrue(all(c['status']=='not_evaluated' for c in p['coverage_checks']))

    def test_scope_and_candidate_are_noncanonical(self):
        p=arketype.use_case_profile('navigation-cristalline')
        guide=scope_guidance(p)
        self.assertFalse(guide['activation_authorized'])
        self.assertFalse(guide['publication_authorized'])
        self.assertEqual(guide['dimensions']['data_access'],'not_granted')
        self.assertEqual(guide['status'],'draft_requires_review')
        self.assertNotIn('proposed_state_scope',guide)
        proposal=arketype.read_json(arketype.ROOT/'proposals/ark-20-reseau-cristallin.json')
        self.assertEqual(proposal['status'],'proposal_not_registered')
        self.assertNotIn('ARK-20',{a['id'] for a in arketype.catalogue()})
        self.assertFalse(proposal['semantic_identity_allocated'])

    def test_create_empty_instance_and_recognize(self):
        with tempfile.TemporaryDirectory() as t:
            dest=arketype.create('federation-topologie','lattik-test','LattiK test',t,usage_profile='navigation-cristalline')
            origin=arketype.read_json(dest/'arketype.instance.json')
            self.assertEqual(origin['use_case_profile'],'navigation-cristalline')
            self.assertFalse(origin['published'])
            workspace=arketype.read_json(dest/'kristal.workspace.json')
            self.assertNotEqual(workspace['state_ref'],arketype.read_json(arketype.ROOT/'modeles/federation-topologie/kristal.workspace.json')['state_ref'])
            self.assertNotIn('scope_guidance',workspace)
            canon=arketype.read_json(dest/'canon/state.index.json')
            self.assertFalse(canon.get('canonical_artifacts',[]))
            self.assertFalse(canon.get('artifacts',[]))
            self.assertEqual(arketype.read_json(dest/'design/composition-plan.json')['recipe'],'navigation-cristalline')
            report=recognize(inspect_local(dest),arketype.use_case_profiles())
            self.assertEqual(report['candidates'][0]['profile_slug'],'navigation-cristalline')

    def test_wrong_primary_rejected(self):
        with tempfile.TemporaryDirectory() as t:
            with self.assertRaises(ValueError):
                arketype.create('carte-jalons-preuves','lattik-wrong','Wrong',t,usage_profile='navigation-cristalline')
            self.assertFalse((Path(t)/'lattik-wrong').exists())

    def test_visual_diagram_and_generated_catalogue(self):
        ds=arketype.read_json(arketype.ROOT/'inventaires/diagrammes-situes.json')['diagrams']
        d=next(x for x in ds if x['slug']=='navigation-cristalline' and x['kind']=='profile')
        ids={n['id'] for n in d['nodes']}
        self.assertTrue(all(e['from'] in ids and e['to'] in ids for e in d['edges']))
        self.assertEqual(d['status'],'illustration_non_canonique')
        self.assertIn('LattiK', (arketype.ROOT/'catalogue/index.html').read_text())

    def test_json_schemas(self):
        try:
            import jsonschema
        except ImportError:
            self.skipTest("Optional jsonschema validator not installed")
        for obj,filename in [(arketype.use_case_profile('navigation-cristalline'),'use-case-profile.schema.json'),(arketype.assembly('navigation-cristalline'),'assembly-recipe.schema.json')]:
            jsonschema.validate(obj,arketype.read_json(arketype.ROOT/'schemas'/filename))
