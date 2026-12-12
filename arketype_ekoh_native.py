"""PRF-24 compact native v9 blank authoring capsule; no admission or publication."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

from arketype_external_kit import preflight_external_v11_kit

ROOT = Path(__file__).resolve().parent
CONTRACT = {"id": "konnaxion.ekoh.native-dossier", "version": "1.0"}
FORMAT = "konnaxion.ekoh.native-dossier/1"
CANDIDATE = "arketype.kristal-ekoh.experience-candidate/0.2"
KIT_SHA = "e4ad7505cda3461711e2a9c933b367cd0814941ee99d9bbeb69b25404ca4b605"
FW_PIN_SHA = "cdb7df8e63ea609c3cda368de012e210f7a07e0d4d86c315ac0059ae996a030e"


def require(ok, message):
    if not ok:
        raise ValueError(message)


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n",
                    encoding="utf-8", newline="\n")


def digest(value):
    return hashlib.sha256(json.dumps(value, ensure_ascii=False, sort_keys=True,
        separators=(",", ":"), allow_nan=False).encode("utf-8")).hexdigest()


def run(command):
    p = subprocess.run([str(x) for x in command], capture_output=True,
                       text=True, encoding="utf-8", errors="replace", timeout=120)
    if p.returncode:
        raise ValueError("Native tool failed: " + p.stdout[-2000:] + p.stderr[-2000:])


def verify_capsule(folder, framework, node="node"):
    """Verify blank only, using the independent Framework verifier."""
    from jsonschema import Draft202012Validator, FormatChecker
    a_path, s_path = folder/"logical-artifact.json", folder/"state-snapshot.json"
    a, s = read(a_path), read(s_path)
    for schema, value in (
        ("kristal-logical-artifact.schema.json", a),
        ("kristal-state-snapshot.schema.json", s),
    ):
        Draft202012Validator(read(framework/"schemas/v9"/schema)).validate(value)
    require(set(a)=={"schema_version","artifact_type","artifact_id","logical_contract","payload","logical_commitment"}
            and set(s)=={"schema_version","artifact_type","state_ref","members","references","parents","logical_commitment"},
            "Unexpected native fields")
    payload = a["payload"]
    doc = payload["document"]
    Draft202012Validator(read(ROOT/"contracts/kristal-ekoh/experience.schema.json"),
                         format_checker=FormatChecker()).validate(doc)
    require(set(payload)=={"format","source_candidate_sha256","document"} and
            payload["format"]==FORMAT and a["logical_contract"]==CONTRACT,
            "Wrong native dossier contract")
    require(doc["experiences"]=={} and doc["revision"]==1 and doc["synthetic"] is False
            and doc["state_ref"].startswith("urn:kristal:state:")
            and doc["subject_ref"]=="urn:kristal:unbound:"+doc["state_ref"].removeprefix("urn:kristal:state:")
            and doc["esco_release"]=="1.2.1", "Not an unbound blank dossier")
    require(payload["source_candidate_sha256"]==digest(doc),
            "Candidate digest mismatch")
    require(s["state_ref"]==doc["state_ref"] and
            a["artifact_id"]==doc["state_ref"]+":experience-dossier" and
            s["members"]==[{k:a[k] for k in ("artifact_id","logical_contract","logical_commitment")}]
            and s["references"]==s["parents"]==[], "Incorrect native membership")
    cli=framework/"reference/js/bin/kristal-ref.mjs"
    run([node,cli,"verify-logical-artifact-v9",a_path])
    run([node,cli,"verify-state-v9",s_path])
    return a,s


def create_blank(slug, title, parent, *, kit, framework, node="node", dry_run=False):
    from arketype import VALID_SLUG, use_case_profile
    require(use_case_profile("kristal-ekoh")["id"]=="PRF-24","PRF-24 missing")
    require(isinstance(slug,str) and len(slug)<=80 and VALID_SLUG.fullmatch(slug),"Invalid slug")
    require(isinstance(title,str) and 0<len(title.strip())<=250,"Invalid title")
    parent=Path(parent).expanduser().resolve(strict=True)
    require(parent.is_dir(),"Parent must be a directory")
    dest=parent/slug
    if dest.exists() or dest.is_symlink():
        raise FileExistsError(f"Destination already exists: {dest}")
    framework=Path(framework).resolve(strict=True)
    pre=preflight_external_v11_kit(kit,framework)
    require(pre["kit_source_sha256"]==KIT_SHA and pre["pin_sha256"]==FW_PIN_SHA,
            "External Kit drift from the qualified snapshot")
    # Pin all source dependencies of the shared tools, not only their entry points.
    pins=read(ROOT/"contracts/kristal-ekoh/native-tool-pins.json")
    kit_root=Path(pre["script"]).parent.parent
    for base, files in ((kit_root,pins["kit"]),(framework,pins["framework"])):
        for relative, expected in files.items():
            require(hashlib.sha256((base/relative).read_bytes()).hexdigest()==expected,
                    "Tool source drift: "+relative)
    if not shutil.which(node):
        raise ValueError("Node.js executable not found")
    report={"format":"arketype.ekoh-native-blank/1","profile":"PRF-24",
            "title":title.strip(),"state_ref":"urn:kristal:state:"+slug,
            "subject_binding":"unbound","subject_ref":"urn:kristal:unbound:"+slug,
            "native_contract":CONTRACT,"authoring_kit":pre["kit_version"],
            "framework":pre["framework_version"],"esco_release":"1.2.1",
            "experiences":0,"admitted":False,"published":False,
            "consent_created":False,"v11_graph_enabled":False}
    if dry_run:
        return {**report,"destination":str(dest),"will_write":False}
    doc={"format":CANDIDATE,"state_ref":report["state_ref"],"revision":1,
         "subject_ref":report["subject_ref"],"esco_release":"1.2.1",
         "synthetic":False,"experiences":{}}
    payload={"format":FORMAT,"source_candidate_sha256":digest(doc),"document":doc}
    tool=pre["script"]
    # The normal Kit workspace is transient. Only compact logical objects survive.
    with tempfile.TemporaryDirectory(prefix=".ekoh-native-",dir=parent) as td:
        w=Path(td)/"workspace"
        run([sys.executable,tool,"init",w,"--slug",slug,"--title",title.strip(),"--profile","open"])
        ws=read(w/"kristal.workspace.json")
        ws["subject"]["id"]=doc["subject_ref"]
        ws["subject"]["label"]="Unbound EkoH holder"
        ws["native_model"].update(kind="dossier_suivi_casefile",
                                  description="Empty EkoH dossier, subject unbound")
        ws["semantic_ownership"]["owns"]=["personal experience declarations (empty)"]
        ws["semantic_ownership"]["does_not_own"]=["ESCO vocabulary","external evidence","authorizations"]
        write(w/"kristal.workspace.json",ws)
        write(w/"canon/domain/ekoh.json",payload)
        run([sys.executable,tool,"register-artifact",w,"--file","canon/domain/ekoh.json",
             "--artifact-id",doc["state_ref"]+":experience-dossier",
             "--contract-id",CONTRACT["id"],"--contract-version",CONTRACT["version"]])
        run([sys.executable,tool,"check",w])
        run([sys.executable,tool,"build-v9",w])
        paths=list((w/"build/v9/artifacts").glob("*.logical-artifact.json"))
        require(len(paths)==1,"Expected exactly one logical artifact")
        stage=Path(td)/"capsule";stage.mkdir()
        write(stage/"logical-artifact.json",read(paths[0]))
        write(stage/"state-snapshot.json",read(w/"build/v9/state-snapshot.json"))
        a,s=verify_capsule(stage,framework,node)
        require(a["payload"]==payload,"Blank source changed during construction")
        report.update({"logical_commitment":a["logical_commitment"],
                       "state_commitment":s["logical_commitment"],
                       "native_bytes":sum(p.stat().st_size for p in stage.glob("*.json")),
                       "framework_checks":2})
        write(stage/"arketype.native-instance.json",report)
        if dest.exists() or dest.is_symlink():
            raise FileExistsError(f"Destination appeared during construction: {dest}")
        stage.rename(dest)
    return dest
