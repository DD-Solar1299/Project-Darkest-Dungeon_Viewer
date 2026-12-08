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

from dd_viewer.shared.contracts.context import ApprovalRef
from dd_viewer.shared.models.export_replacement import (
    OutputFileStamp, PriorOutputObservation, BackupObservation,
    review_replacement, inspect_replacement_approval, review_backup,
)


def replacement_fixture(scenario):
    store,index,pointer,req,ctx,service,f=scenario
    review=service.preview(req,ctx)
    context=replace(ctx,capability="export.replace",operation_id=uuid4())
    stamp=OutputFileStamp("old/body.png",Fingerprint("a"*64),100)
    prior=PriorOutputObservation(uuid4(),req.destination,"OBSERVED_MANAGED",(stamp,),
        uuid4(),pointer.ref.workspace_id)
    proposal=review_replacement(review,prior,context)
    approval=ApprovalRef("synthetic-not-a-token","export.replace",context.operation_id,
        prior.output_id,pointer.ref.revision,proposal.fingerprint,context,
        prior.destination.fingerprint,"EXACT_PRIOR_OUTPUT")
    return review,context,prior,proposal,approval,stamp


def test_replacement_distinguishes_absence_unknown_and_unrelated(scenario):
    review,context,prior,proposal,approval,stamp=replacement_fixture(scenario)
    assert proposal.status=="REPLACEMENT_REVIEW_REQUIRED" and not proposal.replacement_allowed
    for state,expected in (("UNKNOWN","REPLACEMENT_BLOCKED"),
            ("OBSERVED_ABSENT","NEW_OUTPUT_CANDIDATE_ONLY"),("OBSERVED_UNMANAGED","REPLACEMENT_BLOCKED")):
        p=PriorOutputObservation(uuid4(),prior.destination,state)
        result=review_replacement(review,p,context)
        assert result.status==expected and not result.replacement_allowed
        assert inspect_replacement_approval(result,current_review=review,current_prior=p,context=context)=="NOT_ELIGIBLE"
    assert review_replacement(review,replace(prior,workspace_id=uuid4()),context).status=="REPLACEMENT_BLOCKED"
    with pytest.raises(ValueError):
        review_replacement(review,replace(prior,destination=replace(prior.destination,revision=1)),context)
    with pytest.raises(ValueError):
        replace(prior,files=(stamp,replace(stamp,path="OLD/body.png")))


def test_replacement_approval_binds_exact_target_revision_and_context(scenario):
    review,context,prior,proposal,approval,stamp=replacement_fixture(scenario)
    def check(a=None,p=prior):
        return inspect_replacement_approval(proposal,current_review=review,current_prior=p,context=context,approval=a)
    assert check()=="APPROVAL_REQUIRED"
    assert check(approval)=="BINDING_MATCH_TOKEN_UNVERIFIED" and not proposal.replacement_allowed
    for a in (replace(approval,target_id=uuid4()),replace(approval,expected_revision=1),
            replace(approval,plan_fingerprint=Fingerprint("b"*64)),
            replace(approval,destination_fingerprint=Fingerprint("b"*64)),
            replace(approval,overwrite_scope="ALL")):
        assert check(a)=="APPROVAL_BINDING_MISMATCH"
    with pytest.raises(ValueError):
        check(approval,replace(prior,files=(replace(stamp,byte_count=101),)))
    with pytest.raises(ValueError):
        inspect_replacement_approval(proposal,current_review=review,current_prior=prior,
            context=replace(context,session_id=uuid4()),approval=approval)


def test_backup_review_compares_entire_observed_prior_not_new_selection(scenario):
    review,context,prior,proposal,approval,stamp=replacement_fixture(scenario)
    backup=BackupObservation(uuid4(),ExportDestinationCandidate(uuid4(),0,"Backup"),prior.fingerprint,(stamp,))
    def check(b):
        return review_backup(proposal,b,current_review=review,current_prior=prior,context=context,
            expected_backup_fingerprint=b.fingerprint if b else None)
    assert check(None).status=="UNAVAILABLE"
    match=check(backup)
    assert match.status=="OBSERVATIONS_MATCH_ONLY" and not match.backup_created and not match.replacement_allowed
    assert "BACKUP_DURABILITY_UNVERIFIED" in match.blockers
    assert check(replace(backup,files=())).missing==(stamp.path,)
    changed=replace(stamp,fingerprint=Fingerprint("b"*64))
    extra=OutputFileStamp("extra.png",None,None)
    result=check(replace(backup,files=(changed,extra)))
    assert result.mismatched==(stamp.path,) and result.unexpected==("extra.png",)
    assert check(replace(backup,files=(replace(stamp,fingerprint=None),))).unknown==(stamp.path,)
    assert check(replace(backup,files=(replace(stamp,byte_count=99),))).mismatched==(stamp.path,)
    assert check(replace(backup,files=(replace(stamp,path="OLD/body.png"),))).missing==(stamp.path,)


def test_backup_rejects_stale_evidence_and_self_backup(scenario):
    review,context,prior,proposal,approval,stamp=replacement_fixture(scenario)
    backup=BackupObservation(uuid4(),ExportDestinationCandidate(uuid4(),0,"Backup"),prior.fingerprint,(stamp,))
    def check(b,expected=None):
        return review_backup(proposal,b,current_review=review,current_prior=prior,context=context,
            expected_backup_fingerprint=expected or b.fingerprint)
    with pytest.raises(ValueError):
        check(replace(backup,prior_fingerprint=Fingerprint("b"*64)))
    with pytest.raises(ValueError):
        check(replace(backup,files=()),backup.fingerprint)
    with pytest.raises(ValueError):
        check(replace(backup,location=replace(prior.destination,folder=prior.destination.folder.upper())))
    with pytest.raises(ValueError):
        check(replace(backup,backup_id=prior.output_id))
