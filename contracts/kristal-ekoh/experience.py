"""Design-only validation and projections. No admission, registry allocation or access decision."""
from pathlib import Path
import json
from copy import deepcopy


def load_candidate(path):
    def unique(pairs):
        obj = {}
        for key, value in pairs:
            if key in obj:
                raise ValueError(f"Duplicate JSON key: {key}")
            obj[key] = value
        return obj
    return validate_candidate(json.loads(Path(path).read_text(encoding="utf-8"), object_pairs_hook=unique))


def validate_candidate(payload):
    """Structural + local invariants; requires jsonschema for this optional design tool."""
    from jsonschema import Draft202012Validator, FormatChecker
    schema = json.loads(Path(__file__).with_name('experience.schema.json').read_text(encoding='utf-8'))
    Draft202012Validator(schema, format_checker=FormatChecker()).validate(payload)
    for identity, entry in payload['experiences'].items():
        if entry['revision'] > 1 and entry['supersedes_revision'] >= entry['revision']:
            raise ValueError(f'{identity}: supersedes_revision must be older')
        ctx = entry['context']
        if 'start' in ctx and 'end' in ctx and ctx['start'] > ctx['end']:
            raise ValueError(f'{identity}: reversed context dates')
        if ctx.get('organization_ref') and ctx['organization_ref'] not in entry['provenance_refs']:
            raise ValueError(f'{identity}: organization source must be cited')
        refs = entry['semantic_refs']
        if set(refs['skill_refs']) & set(refs['knowledge_refs']):
            raise ValueError(f'{identity}: conflicting ESCO type annotations')
        if 'orgo_task' in entry and ctx.get('organization_ref') != entry['orgo_task']['organization_ref']:
            raise ValueError(f'{identity}: conflicting organization context')
        for v in entry['valuations']:
            if v['basis'] == 'self_assessed' and v['assessed_by'] != payload['subject_ref']:
                raise ValueError(f'{identity}: self assessment must identify subject')
            if v['dimension'] == 'ability_to_teach' and v['value_semantics'] != 'boolean':
                raise ValueError(f'{identity}: teaching indicator is independent of mastery')
            if v['dimension'] == 'mastery' and v.get('value') == 'can_teach':
                raise ValueError(f'{identity}: teaching is not a mastery level')
    return payload


def draft_v6(payload, *, created_at):
    """Render a v6 *draft* for structural review. No KA/KS/KQ/KP allocation."""
    payload = deepcopy(validate_candidate(payload))
    assertions = []
    source_refs = set()
    for identity, e in sorted(payload['experiences'].items()):
        source_refs.update(e['provenance_refs'])
        a = {
            'assertion_id': f'{identity}:revision:{e["revision"]}',
            'assertion_status': 'claimed',
            'record_role': 'structural_record',
            'statement': {'subject': {'kind': 'reference', 'id': payload['subject_ref']},
                          'predicate': 'experience-description',  # design label, not KP
                          'object': {'kind': 'literal', 'value': e['task']}},
            'applicability': {'environment': e['context']},
            'provenance_refs': e['provenance_refs'], 'evidence_refs': e['evidence_refs'],
            'validation_refs': e['validation_refs'], 'valuations': e['valuations'],
            'lineage': {'experience_ref': identity, 'revision': e['revision']},
            # v6 permits extensions, but this business-specific object is not a native semantic contract.
            'ekoh_candidate_context': {k: e[k] for k in ('asserted_by','asserted_on','contribution','performance_state','semantic_refs')},
        }
        for k in ('outcome','orgo_task'):
            if k in e:
                a['ekoh_candidate_context'][k] = e[k]
        if 'supersedes_revision' in e:
            a['supersedes'] = [f'{identity}:revision:{e["supersedes_revision"]}']
        assertions.append(a)
    return {'schema_version':'6.0','artifact_type':'kristal_state','artifact_status':'draft',
            'created_at':created_at,'source_refs':sorted(source_refs),'assertions':assertions,
            'provenance':[{'state_ref':payload['state_ref'],'revision':payload['revision'],'format':payload['format']}],
            'extensions':{'ekoh_candidate':{'esco_release':payload['esco_release'],'synthetic':payload['synthetic']}}}


def preview_excerpt(payload, selected_refs):
    """Minimal selection for consumer review, NOT a sharing grant or admission envelope."""
    payload = deepcopy(validate_candidate(payload))
    refs = list(selected_refs)
    if len(set(refs)) != len(refs) or any(r not in payload['experiences'] for r in refs):
        raise ValueError('Select unique existing experience references')
    return {'format':'arketype.kristal-ekoh.excerpt-preview/0.1',
            'state_ref':payload['state_ref'],'revision':payload['revision'],
            'subject_ref':payload['subject_ref'],'esco_release':payload['esco_release'],
            'synthetic':payload['synthetic'],
            'experiences':[{ 'experience_ref':r,'revision':payload['experiences'][r]['revision'],
                             'semantic_refs':payload['experiences'][r]['semantic_refs'],
                             'performance_state':payload['experiences'][r]['performance_state']} for r in refs]}
