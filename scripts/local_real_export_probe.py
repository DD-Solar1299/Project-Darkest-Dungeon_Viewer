"""Local-only real fixture probe. No network, no game writes, no native export authority.

Pass a separate explicit root containing only selected user-owned test copies.
Print only fingerprints/status, never game bytes or private filesystem paths.
Requires exact main 81e21c0 plus PR89 911d158 overlay. Not a product API.
"""
import argparse
from dataclasses import replace
from hashlib import sha256
from pathlib import Path
import json
from uuid import UUID, uuid4

from dd_viewer.bootstrap import create_frozen_validator
from dd_viewer.backend.index.store import IndexStore
from dd_viewer.backend.io_readonly import checked_path, read_checked
from dd_viewer.backend.workspace.transaction import MemoryTransactionStore
from dd_viewer.backend.workspace.draft import new_draft
from dd_viewer.backend.services.common.validation import RULESET_VERSION
from dd_viewer.backend.services.common.export import IsolatedExportReviewService
from dd_viewer.backend.services.common.export_staging import IsolatedExportStaging
from dd_viewer.backend.services.common.export_package import FIXTURE_PROFILE
from dd_viewer.backend.validation.policy import evaluate
from dd_viewer.shared.contracts.context import RequestContext, ApprovalRef
from dd_viewer.shared.errors import Severity
from dd_viewer.shared.models.workspace import WorkspaceFile, validated_files
from dd_viewer.shared.models.validation import RuleSpec, RuleObservation, RuleVerification, BlockingPolicy
from dd_viewer.shared.models.export import ExportReviewRequest
from dd_viewer.shared.models.export_replacement import review_replacement
from dd_viewer.shared.models.identity import SourceType, Fingerprint
from dd_viewer.shared.models.file_ref import FileRef
from dd_viewer.backend.localization.xml_entries import read_localization
from dd_viewer.backend.services.common.skin_discovery import role

def sha(data):
    return sha256(data).hexdigest()

def run(root, selected):
    root = checked_path(root, directory=True)
    assert selected and len(selected) <= 100 and len(set(selected)) == len(selected)
    before = {p: read_checked(root, p, max_bytes=8*1024*1024) for p in selected}
    assert sum(map(len, before.values())) <= 32*1024*1024
    files = validated_files(tuple(WorkspaceFile(UUID(int=i+1), p, before[p])
                                  for i,p in enumerate(sorted(selected))))
    # The fixture-only commit never writes to the supplied root.
    store = MemoryTransactionStore()
    index = IndexStore()
    draft = new_draft(uuid4(), files)
    def synthetic(snapshot, ctx):
        spec = RuleSpec("synthetic.safe", "1", "snapshot", ctx.scope, True, BlockingPolicy.SAVE_BLOCK)
        obs = RuleObservation(spec, RuleVerification.PASS, Severity.INFO, (snapshot.fingerprint,))
        return evaluate(ctx, (spec,), (obs,), catalog_complete=True)
    try:
        saved = store.commit(draft, RequestContext("test", "workspace.commit", str(draft.workspace_id),
                        uuid4(), uuid4()), index_revision=index.revision, ruleset_version=RULESET_VERSION,
                        authorize=lambda _: True, confirm=lambda *_: True, validate=synthetic,
                        observe_context=lambda: (index.revision, RULESET_VERSION), refresh=lambda _: True)
        pointer = saved.committed
        ctx = RequestContext("test", "export.preview", str(pointer.ref.workspace_id), uuid4(), uuid4())
        create = replace(ctx, capability="export.create", operation_id=uuid4())
        authorize = lambda c: c in (ctx, create)
        with IsolatedExportStaging(store=store, authorize=authorize,
                observe_context=lambda: (index.revision, RULESET_VERSION)) as staging:
            req = ExportReviewRequest(pointer.ref, pointer.manifest_fingerprint, index.revision,
                                      tuple(f.file_id for f in files), staging.destination)
            service = IsolatedExportReviewService(store=store, validator=create_frozen_validator(store,index),
                         ruleset_version=RULESET_VERSION, authorize=authorize)
            review = service.preview(req, ctx)
            proposal = review_replacement(review, staging.prior_observation(), create)
            approval = ApprovalRef("synthetic-not-a-token", "export.create", create.operation_id,
                      pointer.ref.workspace_id, pointer.ref.revision, proposal.fingerprint,
                      create, staging.destination.fingerprint, "OBSERVED_ABSENT_TARGET")
            stage = staging.stage_fixture(proposal, approval=approval, confirm=lambda *_: True)
            candidate = staging.preview_package_fixture(stage.observation,
                    required_paths=tuple(f.path for f in files),
                    project_xml=b"<project><Title>Local fixture only</Title></project>",
                    profile=FIXTURE_PROFILE)
            result = staging.materialize_package_fixture(candidate, confirm=lambda *_: True)
            assert staging.verify_package_fixture(result).matches
            folder = staging._root / result.location.folder
            observed = {p:read_checked(folder,p,max_bytes=8*1024*1024) for p in selected}
            assert before == observed
            assert not result.export_allowed and result.game_recognition == "NOT_RUN"
            assert not (staging._root / staging.destination.folder).exists()
            manifest = json.loads(candidate.manifest)
            assert sorted(manifest["payload"]) == sorted([[p,sha(b),len(b)] for p,b in before.items()])
            rows = [{"path":p,"bytes":len(b),"sha256":sha(b),"role":role(p)} for p,b in sorted(observed.items())]
            loc = []
            for p,b in sorted(observed.items()):
                if p.lower().endswith((".string_table.xml",".loc2")):
                    ref = FileRef(p,source=SourceType.USER_CUSTOM,exists=True,source_id=UUID(int=999),
                                  fingerprint=Fingerprint(sha(b)))
                    report = read_localization(ref,b)
                    loc.append({"path":p,"status":report.status.value,"entries":len(report.entries)})
            evidence = {"schema":1,"fixture_only":True,"payload":rows,
                         "metadata":manifest["metadata"],"metadata_profile":manifest["metadata_profile"],
                         "localization":loc,"output_status":result.output_status,
                         "game_recognition":result.game_recognition}
    finally:
        index.close()
    assert all(read_checked(root,p,max_bytes=8*1024*1024)==b for p,b in before.items())
    return evidence

if __name__ == "__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--root", required=True,type=Path)
    parser.add_argument("--file", action="append", required=True)
    args=parser.parse_args()
    print(json.dumps(run(args.root,args.file),ensure_ascii=False,sort_keys=True,separators=(",",":")))
