from dd_viewer.frontend.ui_language import LANGUAGE_IDS,_catalog,ui_text
from dd_viewer.backend.services.common.navigation import RouteRegistry
def test_alpha_catalogs_and_route_keys():
    groups=RouteRegistry().groups()
    routes=[r.route_id for g in groups for r in g.routes]
    assert len(groups)==9 and len(routes)==51
    keys={"menu."+r for r in routes}|{"menu."+g.group_id for g in groups}|{"menu.home","menu.settings"}
    for language in LANGUAGE_IDS:
        assert len(_catalog(language))==1189
        assert set(_catalog(language))==set(_catalog("en"))
        assert keys<=set(_catalog(language))
        assert all(ui_text(language,k)!=k for k in keys)
    assert ui_text("english","menu.hero")==ui_text("en","menu.hero")
    assert ui_text("koreana","menu.hero")==ui_text("ko","menu.hero")
    assert ui_text("unknown","menu.hero")==ui_text("en","menu.hero")
    assert ui_text("unknown","missing.key")=="missing.key"


def test_alpha_delta_is_separate_complete_and_resolvable():
    from dd_viewer.frontend.ui_language import _delta
    keys=set(_delta("en"))
    assert len(keys)==132
    for language in LANGUAGE_IDS:
        assert set(_delta(language))==keys
        assert keys.isdisjoint(_catalog(language))
        assert len(_catalog(language))==1189
        for key in keys:
            assert ui_text(language,key)==_delta(language)[key]
            assert ui_text(language,key)!=key
    assert ui_text("unknown","alpha.skin.merge_gated")==_delta("en")["alpha.skin.merge_gated"]
    assert ui_text("ko-x-project","alpha.loc.not_approval")=="읽기 전용 · 번역 승인 아님"


def test_standard_catalog_placeholder_contract():
    import re
    from dd_viewer.frontend.ui_language import _delta
    tokens=lambda value: sorted(re.findall(r"\{([^{}]+)\}",value))
    for language in LANGUAGE_IDS:
        if language=="ko-x-project":
            continue
        for catalog,reference in ((_catalog(language),_catalog("en")),(_delta(language),_delta("en"))):
            assert set(catalog)==set(reference)
            for key,value in catalog.items():
                assert isinstance(value,str) and value.strip(),(language,key)
                assert tokens(value)==tokens(reference[key]),(language,key)
    assert ui_text("ko","action.request_cancel")!=ui_text("ko","state.taskstate.cancel_requested")
    assert ui_text("ko","action.reset_base")!=ui_text("ko","common.reset_to_default")
    assert ui_text("en","action.workspace_copy")!=ui_text("en","common.workspace_copy")
