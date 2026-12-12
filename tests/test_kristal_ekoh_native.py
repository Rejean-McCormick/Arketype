from pathlib import Path
import json
import os
from tempfile import TemporaryDirectory
import unittest

from arketype_ekoh_native import create_blank, read, verify_capsule, write


@unittest.skipUnless(os.environ.get("EKOH_EXTERNAL_KIT") and os.environ.get("EKOH_FRAMEWORK"),
                     "Explicit external Kit and Framework required")
class NativeBlankTests(unittest.TestCase):
    def setUp(self):
        self.kit=Path(os.environ["EKOH_EXTERNAL_KIT"])
        self.framework=Path(os.environ["EKOH_FRAMEWORK"])
        self.kw={"kit":self.kit,"framework":self.framework}

    def test_blank_native_compact_unique_and_reproducible(self):
        with TemporaryDirectory() as one, TemporaryDirectory() as two:
            preview=create_blank("ekoh-test","Blank",one,**self.kw,dry_run=True)
            self.assertEqual(preview["subject_binding"],"unbound")
            self.assertEqual(list(Path(one).iterdir()),[])
            p=create_blank("ekoh-test","Blank",one,**self.kw)
            q=create_blank("ekoh-test","Blank",two,**self.kw)
            other=create_blank("ekoh-another","Blank",two,**self.kw)
            a,s=verify_capsule(p,self.framework)
            self.assertEqual(a["payload"]["document"]["experiences"],{})
            self.assertEqual(a["payload"]["document"]["subject_ref"],"urn:kristal:unbound:ekoh-test")
            self.assertEqual(set(x.name for x in p.iterdir()),
                             {"logical-artifact.json","state-snapshot.json","arketype.native-instance.json"})
            self.assertEqual((p/"logical-artifact.json").read_bytes(),(q/"logical-artifact.json").read_bytes())
            self.assertEqual((p/"state-snapshot.json").read_bytes(),(q/"state-snapshot.json").read_bytes())
            self.assertNotEqual(s["state_ref"],read(other/"state-snapshot.json")["state_ref"])
            self.assertLess(sum(x.stat().st_size for x in p.iterdir()),4096)
            self.assertFalse(read(p/"arketype.native-instance.json")["admitted"])
            with self.assertRaises(FileExistsError):
                create_blank("ekoh-test","Blank",one,**self.kw)

    def test_tampered_state_rejected(self):
        with TemporaryDirectory() as td:
            p=create_blank("ekoh-test","Blank",td,**self.kw)
            s=read(p/"state-snapshot.json")
            s["logical_commitment"]["digest"]="sha256:"+"0"*64
            write(p/"state-snapshot.json",s)
            with self.assertRaises(ValueError):
                verify_capsule(p,self.framework)

    def test_tampered_artifact_rejected(self):
        with TemporaryDirectory() as td:
            p=create_blank("ekoh-test","Blank",td,**self.kw)
            a=read(p/"logical-artifact.json")
            a["logical_commitment"]["digest"]="sha256:"+"0"*64
            write(p/"logical-artifact.json",a)
            with self.assertRaises(ValueError):
                verify_capsule(p,self.framework)

    def test_invalid_slug_no_write(self):
        with TemporaryDirectory() as td:
            with self.assertRaises(ValueError):
                create_blank("../escape","Blank",td,**self.kw)
            self.assertEqual(list(Path(td).iterdir()),[])
