"""T05-01 source-file candidate list through real read session, no fabricated class IDs."""
from dd_viewer.bootstrap import create_read_session
from dd_viewer.shared.contracts.read_session import ReadCommand,ReadOperation as R
from dd_viewer.shared.contracts.query import Query,PageRequest
from dd_viewer.shared.models.identity import SourceType
from dd_viewer.shared.contracts.result import ResultStatus

def test_hero_candidates_scope_paging_and_raw_evidence(tmp_path):
    s=create_read_session()
    try:
        def run(c): return s.execute(c,lambda:False)
        def register(name):
            root=tmp_path/name
            root.mkdir()
            heroes=root/"heroes"
            heroes.mkdir()
            for label in ("alpha","zeta"):
                folder=heroes/label
                folder.mkdir()
                (folder/(label+".info.darkest")).write_text("resistances: .stun 0% .poison 60%\nweapon: .name test_weapon_0 .dmg 1 2\n",encoding="utf-8")
            candidate=run(ReadCommand(R.PREVIEW,path=str(root),source_type=SourceType.LOCAL_MOD)).data
            ref=run(ReadCommand(R.REGISTER,token=candidate.token,confirmed=True)).data.refresh_ref
            assert run(ReadCommand(R.REFRESH,source_id=ref.source_id,source_revision=ref.source_revision,confirmed=True)).status is ResultStatus.OK
            return ref
        first,second=register("one"),register("two")
        def page(cursor=None,text="",sort="candidate_name",types=(SourceType.LOCAL_MOD,)):
            return run(ReadCommand(R.VIEW_LIST,query=Query("hero_candidates","english",text=text,
                sort=(sort,),page_request=PageRequest(1,cursor)),source_types=types))
        result=page()
        assert result.status is ResultStatus.PARTIAL and result.data.total==4
        row=result.data.items[0]
        assert row.candidate.candidate_name=="alpha" and row.identity_status=="UNVERIFIED_CLASS_ID"
        assert next(x for x in row.resistance_fields if x.name=="stun").fields[0].values[0].raw=="0%"
        other=page(result.data.next_cursor).data.items[0]
        assert other.candidate.candidate_name=="alpha"
        assert row.candidate.info_ref.source_id!=other.candidate.info_ref.source_id
        assert page(result.data.next_cursor,sort="-candidate_name").status is ResultStatus.ERROR
        assert page(sort="-candidate_name").data.items[0].candidate.candidate_name=="zeta"
        assert page(text="ZETA").data.total==2
        assert page(types=(SourceType.BASE_GAME,)).data.total==0
        assert run(ReadCommand(R.REFRESH,source_id=first.source_id,source_revision=first.source_revision,confirmed=True)).status is ResultStatus.OK
        assert page(result.data.next_cursor).status is ResultStatus.ERROR
    finally:
        s.close()
