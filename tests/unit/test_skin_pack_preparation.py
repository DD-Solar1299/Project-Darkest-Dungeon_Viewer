"""HS-19 synthetic pack preparation only; no actual build."""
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


from dd_viewer.shared.models.skin_pack_preparation import inspect_pack_name,prepare_pack,HeroBuildEvidence
from dd_viewer.shared.models.skin_config import capture_skin_config
from dd_viewer.shared.models.workspace import WorkspaceDraft
from dd_viewer.shared.models.skin_integrity import make_integrity_request,ResourceProbe
from dd_viewer.shared.models.skin_merge_destinations import DestinationRule,ExplicitDestination

def test_pack_name_and_blocked_preparation():
    for name in ("","   ","../escape","A/B","CON","a.","a\\b"," a","x"*257,"x\x00"):
        assert inspect_pack_name(name).status=="INVALID"
    assert inspect_pack_name("나의 스킨 팩").status=="LOCAL_NAME_CHECK_ONLY"
    inp=fixture()
    pack=prepare_pack("My pack",(inp,))
    assert len(pack.heroes)==1 and pack.heroes[0].draft.review.selected==inp.selected
    assert pack.claims and all(c.observation.path is None for c in pack.claims)
    assert pack.sources and pack.sources[0].dependency_status=="BASE_GAME_SOURCE_ONLY"
    assert pack.reference_formats==("project.xml","modfiles.txt","manifest.json","build_log.txt")
    assert "WORKSPACE_CONFIGURATION_UNBOUND" in pack.blockers
    assert not pack.staging_allowed and not pack.export_allowed
    assert prepare_pack("",(inp,)).name.status=="INVALID"

def test_workspace_binding_and_nonbase_provenance_not_dependency():
    src=SourceRef(uuid4(),SourceType.LOCAL_MOD,uuid4(),1,SourceStatus.VALID,"mod")
    inp=fixture(source=src)
    workspace=WorkspaceDraft(uuid4(),None,None,0,())
    config=capture_skin_config(workspace.workspace_id,uuid4(),None,0,"Pack",(inp,))
    pack=prepare_pack("Pack",(inp,),config=config,workspace=workspace)
    assert pack.config==config and pack.workspace==workspace
    assert pack.sources[0].source==src and pack.sources[0].dependency_status=="REQUIRED_DEPENDENCY_UNVERIFIED"
    assert "REQUIRED_MOD_DEPENDENCIES_UNVERIFIED" in pack.blockers and not pack.staging_allowed
    with pytest.raises(ValueError):prepare_pack("Changed",(inp,),config=config,workspace=workspace)
    with pytest.raises(ValueError):prepare_pack("Pack",(inp,),config=config,workspace=replace(workspace,generation=1))
    with pytest.raises(ValueError):prepare_pack("Pack",(inp,),config=config)

def test_cross_hero_hypothetical_overlap_and_stale_evidence():
    def setup(name):
        inp=fixture(name)
        c=inp.selected[0]
        policy=SlotPolicy(inp.report.hero_ref,9,("A","B"),(),(),"pack_",("A","B"),("synthetic",),"VERIFIED")
        manual=start_manual(project_palette(inp.report,inp.selected,policy=policy),(SlotIntent(c,9,"B"),),full_scope=True)
        inp=replace(inp,manual=manual)
        draft=project_hero_merge(inp)
        rule=DestinationRule(draft,"heroes/output","pack_",("synthetic",),True)
        shared=next(o for o in draft.observations if o.scope=="SHARED_OBSERVATION")
        fx=next(o for o in draft.observations if o.scope=="SHARED_FX_OBSERVATION")
        maps=(ExplicitDestination(shared.source,shared.resource,"heroes/output/anim/body.skel"),
            ExplicitDestination(fx.source,fx.resource,"heroes/output/fx/hit.png"))
        return inp,HeroBuildEvidence(make_integrity_request(draft,rule=rule,mappings=maps))
    a,ae=setup("alpha")
    b,be=setup("beta")
    pack=prepare_pack("Pack",(a,b),evidence=(ae,be))
    assert pack==prepare_pack("Pack",(b,a),evidence=(be,ae))
    assert any(c.path=="heroes/output/pack_b/body.png" for c in pack.cross_hero_conflicts)
    assert "CROSS_HERO_DESTINATION_OVERLAP" in pack.blockers and not pack.staging_allowed
    with pytest.raises(ValueError):prepare_pack("Pack",(a,),evidence=(ae,be))
    with pytest.raises(ValueError):prepare_pack("Pack",(a,),evidence=(ae,ae))

def test_integrity_error_keeps_build_blocked_and_exclusion_not_copy():
    inp=fixture()
    draft=project_hero_merge(inp)
    request=make_integrity_request(draft)
    target=next(t for t in request.targets if t.file.path.endswith("/body.png"))
    probe=ResourceProbe(request,target,"READ_CHECKED",Fingerprint("b"*64))
    result=prepare_pack("Pack",(inp,),evidence=(HeroBuildEvidence(request,(probe,)),))
    assert result.heroes[0].integrity.baseline_invalidated
    assert any("ORIGINAL_DIGEST_CHANGED" in b for b in result.blockers)
    assert not result.staging_allowed
    excluded=replace(inp,intents=(request_exclusion(inp.report,inp.selected,inp.selected[0]),))
    result=prepare_pack("Pack",(excluded,))
    assert result.heroes[0].draft.review.considered==()
    assert all(c.observation.scope=="FX" for c in result.claims)
    assert not result.export_allowed
