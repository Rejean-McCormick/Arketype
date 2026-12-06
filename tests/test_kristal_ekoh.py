from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

import arketype


class SkillsPortfolioTests(unittest.TestCase):
    def test_v11_workspace_has_contract_and_empty_canon(self):
        with TemporaryDirectory() as directory:
            workspace = arketype.create(
                'dossier-suivi', 'kristal-ekoh-test', 'Kristal EkoH',
                Path(directory), usage_profile='kristal-ekoh', authoring='v11',
            )
            schema_path = workspace / 'design' / 'kristal-ekoh.schema.json'
            self.assertEqual(
                arketype.read_json(schema_path),
                arketype.read_json(arketype.ROOT / 'contracts/kristal-ekoh/portfolio.schema.json'),
            )
            self.assertTrue((workspace / 'docs' / 'KRISTAL_EKOH.md').is_file())
            index = arketype.read_json(workspace / 'canon' / 'state.index.json')
            self.assertFalse(index.get('artifacts'))
            self.assertFalse(index.get('canonical_artifacts'))
            self.assertFalse((workspace / 'design' / 'fakeplant-karim.example.json').exists())
            self.assertFalse((workspace / '.kristal' / 'v11' / 'authoring.json').exists())
