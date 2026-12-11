import hashlib, json, unittest
from pathlib import Path
import arketype
from use_cases import scope_guidance
ROOT=Path(__file__).resolve().parents[1]
class OperationsProfileTests(unittest.TestCase):
    def test_design_registry(self):
        p=arketype.use_case_profile('organisation-operations')
        self.assertEqual(p['id'],'PRF-25')
        self.assertEqual(p['primary_archetype'],'composition-hybride')
        self.assertEqual(p['profile_status'],'design_guidance_only')
        self.assertEqual(set(p['integration_targets']),{'Orgo','Konnaxion'})
        a=arketype.assembly(p['assemblage_reference'])
        self.assertEqual({x['archetype'] for x in a['components']},set(p['supporting_archetypes']))
        self.assertEqual(a['logical_contract'],'to_define')
        self.assertFalse(a['publication_authorization'])
        self.assertTrue(all(x['status']=='not_evaluated' for x in p['coverage_checks']))
    def test_structure_not_modified(self):
        f=ROOT/'contracts/structural-profiles.json'
        self.assertEqual(hashlib.sha256(f.read_bytes()).hexdigest(),'c597d696e840817a698573d6a97fd543416f98db76fc7cc6b47dd3f13ae88088')
        self.assertEqual(len(json.loads(f.read_bytes())['profiles']),19)
    def test_scope_no_authority(self):
        g=scope_guidance(arketype.use_case_profile('organisation-operations'))
        self.assertFalse(g['publication_authorized'])
        self.assertFalse(g['activation_authorized'])
        self.assertNotIn('proposed_state_scope',g)
    def test_existing_ekoh(self):
        self.assertEqual(arketype.use_case_profile('kristal-ekoh')['id'],'PRF-24')
    def test_diagram_and_html(self):
        d=json.loads((ROOT/'inventaires/diagrammes-situes.json').read_bytes())['diagrams']
        self.assertEqual(len(d),44)
        self.assertEqual(sum(x['slug']=='organisation-operations' and x['kind']=='profile' for x in d),1)
        self.assertIn('PRF-25',(ROOT/'catalogue/index.html').read_text(encoding='utf-8'))
