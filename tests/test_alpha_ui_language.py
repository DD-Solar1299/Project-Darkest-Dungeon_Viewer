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
