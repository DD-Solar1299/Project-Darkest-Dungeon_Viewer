"""HS-18 synthetic document, Workspace projections and restore review."""
from dataclasses import replace
from uuid import uuid4
import pytest
from dd_viewer.shared.models.identity import SourceRef,SourceType,SourceStatus,RecordRef,Fingerprint
from dd_viewer.shared.models.file_ref import FileRef
from dd_viewer.shared.models.hero_skins import SkinCandidate,SkinResourceCandidate,SkinSourceObservation,SkinScanResult
from dd_viewer.shared.models.skin_palette import project_palette,SlotPolicy
from dd_viewer.shared.models.skin_slot_edit import start_manual
from dd_viewer.shared.models.skin_slot_allocation import SlotIntent
from dd_viewer.shared.models.skin_merge_review import request_exclusion
from dd_viewer.shared.models.skin_fx import FxSelection,discover_fx,set_fx_enabled
from dd_viewer.shared.models.skin_fx_priority import FxPriority
from dd_viewer.shared.models.skin_merge_plan import HeroPlanInput,project_hero_merge,project_skin_pack

def fixture(data_id="alpha",revision=9,source=None):
    src=source or SourceRef(uuid4(),SourceType.BASE_GAME,uuid4(),1,SourceStatus.VALID)
    hero=RecordRef("hero_class",uuid4(),data_id,src.source_type,src.source_id,record_revision=1)
    root="heroes/"+data_id
    def resource(path,role):
        return SkinResourceCandidate(FileRef(root+"/"+path,source=src.source_type,source_id=src.source_id,exists=True,fingerprint=Fingerprint("a"*64)),role)
    c=SkinCandidate(uuid4(),hero,src,root,root+"/"+data_id+"_A","A",data_id+"_","EXACT_HERO_CONTEXT",
        (resource(data_id+"_A/body.png","PNG"),resource(data_id+"_A/fx/hit.png","FX_PNG")))
    report=SkinScanResult(hero,revision,(SkinSourceObservation(src,"COMMITTED_INVENTORY",True,(c,),
        (resource("anim/body.skel","SHARED_SKEL"),resource("fx/hit.png","SHARED_FX_PNG"))),),None,"UNKNOWN","COMMITTED_PATH_CANDIDATES_ONLY")
    state=FxSelection(discover_fx(report))
    state=set_fx_enabled(state,state.catalog.providers[0],True)
    return HeroPlanInput(report,(c,),start_manual(project_palette(report,(c,))),(),state,FxPriority(state.catalog))


import json
from dd_viewer.shared.models.workspace import WorkspaceDraft,WorkspaceRef,WorkspaceSnapshot
from dd_viewer.shared.models.skin_fx_priority import set_priority
from dd_viewer.shared.models.skin_config import (capture_skin_config,encode_config,decode_config,prepare_config_file,
    read_committed_config,config_dirty,inspect_restore,prepare_load,accept_load)

def saved_fixture():
    inp=fixture()
    c=inp.selected[0]
    policy=SlotPolicy(inp.report.hero_ref,9,("A","B"),(),(),"alpha_",("A","B"),("synthetic only",),"VERIFIED")
    manual=start_manual(project_palette(inp.report,inp.selected,policy=policy),(SlotIntent(c,9,"B",True),),full_scope=True)
    inp=replace(inp,manual=manual,intents=(request_exclusion(inp.report,inp.selected,c),),
        fx_priority=set_priority(inp.fx_selection,inp.fx_priority,inp.fx_selection.enabled[0],7))
    doc=capture_skin_config(uuid4(),uuid4(),None,0,"My draft",(inp,))
    return inp,doc

def test_document_roundtrip_preserves_incomplete_intents_and_version():
    inp,doc=saved_fixture()
    data=encode_config(doc)
    decoded=decode_config(data)
    assert decoded.status=="PARSED_RECHECK_REQUIRED" and decoded.config==doc
    h=doc.heroes[0]
    assert h.candidates[0].selected and h.candidates[0].locked and h.candidates[0].requested_slot=="B"
    assert h.candidates[0].review=="EXCLUDE" and h.fx[0].enabled and h.fx[0].priority==7
    assert not doc.staging_allowed and not doc.export_allowed
    obj=json.loads(data)
    obj["schema_version"]=0
    assert decode_config(json.dumps(obj).encode()).status=="UNSUPPORTED_SCHEMA"
    obj["schema_version"]=1
    obj["extra"]="ignored?"
    assert decode_config(json.dumps(obj).encode()).status=="INVALID_DOCUMENT"
    assert decode_config(b'{"schema_version":1,"schema_version":1}').status=="INVALID_DOCUMENT"
    assert decode_config(b"not json").status=="INVALID_DOCUMENT"

def test_workspace_file_proposal_and_committed_projection_no_mutation():
    inp,doc=saved_fixture()
    draft=WorkspaceDraft(doc.workspace_id,None,None,0,())
    file_id=uuid4()
    proposed=prepare_config_file(draft,doc,file_id)
    assert not draft.files and proposed.origin is None
    snapshot=WorkspaceSnapshot(WorkspaceRef(doc.workspace_id,0),None,uuid4(),(proposed,))
    assert read_committed_config(snapshot,doc.plan_id).config==doc
    assert read_committed_config(snapshot,uuid4()).status=="NOT_FOUND"
    foreign=WorkspaceSnapshot(WorkspaceRef(uuid4(),0),None,uuid4(),(proposed,))
    assert read_committed_config(foreign,doc.plan_id).status=="WORKSPACE_CONTEXT_MISMATCH"
    with pytest.raises(ValueError):prepare_config_file(replace(draft,workspace_id=uuid4()),doc,file_id)
    with pytest.raises(ValueError):prepare_config_file(replace(draft,generation=1),doc,file_id)
    existing=replace(draft,files=(proposed,))
    edited=replace(doc,pack_name="Changed")
    with pytest.raises(ValueError):prepare_config_file(existing,edited,file_id)
    updated=prepare_config_file(existing,edited,file_id,expected_existing=proposed.fingerprint)
    assert decode_config(updated.content).config==edited and existing.files==(proposed,)
    assert read_committed_config(snapshot,doc.plan_id).config==doc

def test_restore_exact_changed_missing_and_no_automatic_replacement():
    inp,doc=saved_fixture()
    check=inspect_restore(doc,doc.workspace_id,(inp.report,))
    assert any(f.kind=="CANDIDATE" and f.status=="EXACT_OBSERVATION_MATCH_RECHECK" for f in check.findings)
    assert any(f.status=="LOCK_RECHECK_REQUIRED" for f in check.findings)
    assert not check.export_allowed
    c=inp.selected[0]
    row=inp.report.sources[0]
    changed=replace(c,files=(replace(c.files[0],ref=replace(c.files[0].ref,fingerprint=Fingerprint("b"*64))),)+c.files[1:])
    report=replace(inp.report,sources=(replace(row,candidates=(changed,)),))
    check=inspect_restore(doc,doc.workspace_id,(report,))
    assert any(f.kind=="CANDIDATE" and f.status=="OBSERVATION_CHANGED" for f in check.findings)
    missing=replace(inp.report,sources=(replace(row,candidates=()),))
    check=inspect_restore(doc,doc.workspace_id,(missing,))
    assert any(f.kind=="CANDIDATE" and f.status=="NOT_OBSERVED_IN_COMPLETE_SCAN" for f in check.findings)
    partial=replace(missing,sources=(replace(missing.sources[0],complete=False),))
    assert any(f.kind=="CANDIDATE" and f.status=="SOURCE_PARTIAL" for f in inspect_restore(doc,doc.workspace_id,(partial,)).findings)
    same_name=replace(inp.report,hero_ref=replace(inp.report.hero_ref,record_id=uuid4()))
    assert any(f.status=="HERO_NOT_IN_SCAN" for f in inspect_restore(doc,doc.workspace_id,(same_name,)).findings)
    with pytest.raises(ValueError):inspect_restore(doc,uuid4(),(inp.report,))

def test_dirty_load_confirmation_and_stale_proposal():
    inp,doc=saved_fixture()
    assert not config_dirty(replace(doc,base_revision=1,draft_generation=3),doc)
    edited=replace(doc,pack_name="Unsaved")
    assert config_dirty(edited,doc)
    proposal=prepare_load(edited,doc,doc,(inp.report,))
    assert proposal.confirmation_required
    with pytest.raises(ValueError):accept_load(proposal,edited,doc,(inp.report,))
    with pytest.raises(ValueError):accept_load(proposal,replace(edited,pack_name="Newer"),doc,(inp.report,),confirmed=True)
    with pytest.raises(ValueError):accept_load(proposal,edited,doc,(replace(inp.report,index_revision=10),),confirmed=True)
    result=accept_load(proposal,edited,doc,(inp.report,),confirmed=True)
    assert result.config==doc and not result.staging_allowed
    assert edited.pack_name=="Unsaved"

def test_force_consent_not_restored_and_slot_conflicts_retained():
    from dd_viewer.shared.models.skin_merge_review import request_force,slot_request_files
    inp,doc=saved_fixture()
    c=inp.selected[0]
    inp=replace(inp,intents=(request_force(inp.report,inp.selected,c,slot_request_files(c),confirmed=True),))
    doc=capture_skin_config(doc.workspace_id,doc.plan_id,None,0,doc.pack_name,(inp,))
    assert doc.heroes[0].candidates[0].review=="FORCE_REQUEST"
    assert doc.heroes[0].candidates[0].force_paths
    assert b"risk_confirmed" not in encode_config(doc)
    assert any(f.status=="FORCE_RECONFIRM_REQUIRED" for f in inspect_restore(doc,doc.workspace_id,(inp.report,)).findings)
    h=doc.heroes[0]
    other=replace(h.candidates[0],candidate_id=uuid4(),review="AUTO",force_paths=())
    collision=replace(doc,heroes=(replace(h,candidates=h.candidates+(other,)),))
    result=inspect_restore(collision,doc.workspace_id,(inp.report,))
    assert sum(f.status=="SAVED_SLOT_CONFLICT" for f in result.findings)==2
    assert not result.export_allowed
