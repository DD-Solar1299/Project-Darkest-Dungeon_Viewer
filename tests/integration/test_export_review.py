"""HS20-01–03 isolated A17 review with real A14 and synthetic I08 commit."""
from dataclasses import replace
from uuid import uuid4
import pytest
from dd_viewer.bootstrap import create_frozen_validator
from dd_viewer.backend.index.store import IndexStore
from dd_viewer.backend.workspace.transaction import MemoryTransactionStore
from dd_viewer.backend.workspace.draft import new_draft
from dd_viewer.backend.services.common.validation import RULESET_VERSION
from dd_viewer.backend.services.common.export import IsolatedExportReviewService
from dd_viewer.backend.validation.policy import evaluate
from dd_viewer.shared.contracts.context import RequestContext
from dd_viewer.shared.errors import Severity
from dd_viewer.shared.models.identity import Fingerprint
from dd_viewer.shared.models.workspace import WorkspaceFile, WorkspaceRef
from dd_viewer.shared.models.validation import RuleSpec, RuleObservation, RuleVerification, BlockingPolicy, ValidationScope
from dd_viewer.shared.models.export import ExportDestinationCandidate, ExportReviewRequest


def seed(store, index):
    # Only the memory store receives synthetic evidence, never production A14.
    f=WorkspaceFile(uuid4(),"heroes/alpha/body.png",b"synthetic")
    internal=WorkspaceFile(uuid4(),"internal-plan.json",b"{}")
    draft=new_draft(uuid4(),(f,internal))
    def synthetic(snapshot, ctx):
        spec=RuleSpec("synthetic.safe","1","snapshot",ctx.scope,True,BlockingPolicy.SAVE_BLOCK)
        obs=RuleObservation(spec,RuleVerification.PASS,Severity.INFO,(snapshot.fingerprint,))
        return evaluate(ctx,(spec,),(obs,),catalog_complete=True)
    result=store.commit(draft,RequestContext("test","workspace.commit",str(draft.workspace_id),uuid4(),uuid4()),
        index_revision=index.revision,ruleset_version=RULESET_VERSION,authorize=lambda _:True,
        confirm=lambda *_:True,validate=synthetic,observe_context=lambda:(index.revision,RULESET_VERSION),refresh=lambda _:True)
    assert result.saved
    return result.committed, f


@pytest.fixture
def scenario():
    store=MemoryTransactionStore()
    index=IndexStore()
    try:
        pointer, f=seed(store,index)
        dest=ExportDestinationCandidate(uuid4(),0,"Example pack")
        req=ExportReviewRequest(pointer.ref,pointer.manifest_fingerprint,index.revision,(f.file_id,),dest)
        ctx=RequestContext("test","export.preview",str(pointer.ref.workspace_id),uuid4(),uuid4())
        service=IsolatedExportReviewService(store=store,validator=create_frozen_validator(store,index),
            ruleset_version=RULESET_VERSION,authorize=lambda c:c==ctx)
        yield store, index, pointer, req, ctx, service, f
    finally:
        index.close()


def test_export_review_uses_committed_selection_and_real_final_a14(scenario):
    store,index,pointer,req,ctx,service,f=scenario
    result=service.preview(req,ctx)
    assert result.validation.context.scope is ValidationScope.FINAL
    assert result.validation.context.committed_ref==pointer.ref
    assert result.validation.context.draft_generation is None
    assert len(result.files)==1 and result.files[0].file_id==f.file_id
    assert result.files[0].fingerprint==f.fingerprint
    assert "candidate.physical.safety:UNKNOWN" in result.blockers
    assert "I09_EXECUTION_UNAVAILABLE" in result.blockers
    assert not result.export_allowed and not result.validation.export_allowed
    assert result.output_status==result.game_recognition==result.activation==result.actual_application=="NOT_RUN"
    assert store.current(pointer.ref.workspace_id)==pointer
    assert not store.maintenance_blocked(pointer.ref.workspace_id)


def test_export_review_rejects_untrusted_scope_and_stale_selection(scenario):
    store,index,pointer,req,ctx,service,f=scenario
    with pytest.raises(PermissionError):
        service.preview(req,replace(ctx,scope="other"))
    with pytest.raises(ValueError):
        service.preview(replace(req,snapshot_fingerprint=Fingerprint("a"*64)),ctx)
    with pytest.raises(ValueError):
        service.preview(replace(req,committed_ref=WorkspaceRef(pointer.ref.workspace_id,1)),ctx)
    with pytest.raises(ValueError):
        service.preview(replace(req,file_ids=(uuid4(),)),ctx)
    assert not store.maintenance_blocked(pointer.ref.workspace_id)


def test_export_review_candidate_destination_and_stale_index(scenario):
    store,index,pointer,req,ctx,service,f=scenario
    for path in ("../escape","a/b","C:drive","CON"):
        with pytest.raises(ValueError):
            ExportDestinationCandidate(uuid4(),0,path)
    with pytest.raises(ValueError):
        replace(req,file_ids=(f.file_id,f.file_id))
    other=replace(req.destination,revision=1)
    assert other.fingerprint!=req.destination.fingerprint
    result=service.preview(replace(req,index_revision=index.revision+1),ctx)
    assert "candidate.context.index:FAIL" in result.blockers
    assert not result.export_allowed
    assert not store.maintenance_blocked(pointer.ref.workspace_id)
