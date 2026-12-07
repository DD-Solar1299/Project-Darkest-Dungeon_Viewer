"""Real Qt worker relation registration, exact read-only destination and return."""
from time import monotonic,sleep
from dd_viewer.bootstrap import create_read_session,create_preferences,READ_ROUTES
from dd_viewer.shared.contracts.read_session import ReadCommand,ReadOperation as R
from dd_viewer.shared.models.identity import SourceType
from dd_viewer.shared.models.registered_hero_relations import RegisteredRelationKind
from dd_viewer.shared.contracts.result import ResultStatus

def test_registered_relation_qt_worker(tmp_path,monkeypatch):
    monkeypatch.setenv("QT_QPA_PLATFORM","offscreen")
    from PySide6.QtWidgets import QApplication
    from dd_viewer.backend.services.common.navigation import RouteRegistry
    from dd_viewer.frontend.app.shell import AppShell
    from dd_viewer.frontend.app.task_bridge import TaskBridge
    from dd_viewer.frontend.app import registered_relation_editor as editor
    root=tmp_path/"mod"
    for i,hero in enumerate(("alpha","beta")):
        folder=root/"heroes"/hero
        folder.mkdir(parents=True)
        (folder/(hero+".info.darkest")).write_text(f"id_index: .index {i}\nresistances: .stun 0% .poison 60%\nweapon: .name {hero}_weapon_0 .dmg 1 2\n",encoding="utf-8")
    def factory():
        session=create_read_session()
        def run(c):return session.execute(c,lambda:False)
        p=run(ReadCommand(R.PREVIEW,path=str(root),source_type=SourceType.LOCAL_MOD)).data
        ref=run(ReadCommand(R.REGISTER,token=p.token,confirmed=True)).data.refresh_ref
        assert run(ReadCommand(R.REFRESH,source_id=ref.source_id,source_revision=ref.source_revision,confirmed=True)).status is ResultStatus.OK
        return session
    app=QApplication.instance() or QApplication([])
    bridge=TaskBridge(factory)
    nav=RouteRegistry(enabled_routes=(*READ_ROUTES,"hero.list","hero.viewer","hero.build","hero.codex","hero.settings","favorites"))
    favorites,settings=create_preferences(nav)
    shell=AppShell(nav,"test",bridge,favorites=favorites,settings_service=settings)
    shell.show()
    def drain():
        until=monotonic()+10
        while monotonic()<until:
            app.processEvents()
            if bridge.accepting and not bridge.busy:break
            sleep(.005)
        assert bridge.accepting and not bridge.busy
    try:
        drain()
        assert shell.open_route("hero.codex").supported
        codex=shell.hero_codex_panel
        codex.search.setText("alpha")
        codex.load.click()
        drain()
        assert codex.choices.count()==2
        codex.choices.setCurrentIndex(1)
        codex.select.click()
        drain()
        assert codex.snapshot is not None
        alpha=codex.snapshot.hero_ref
        tab=codex.tabs.indexOf(codex.registered_page)
        assert not codex.tabs.isTabVisible(tab)
        codex.registered_manage.click()
        drain()
        panel=shell.hero_comic_settings_panel
        rel=panel.relation_editor
        assert shell.state.active_route=="hero.settings" and panel.hero_ref==alpha
        assert panel.sections.currentWidget() is rel
        rel.target_search.setText("beta")
        rel.target_load.click()
        drain()
        assert rel.targets.count()==2
        rel.targets.setCurrentIndex(1)
        rel.target_check.click()
        drain()
        beta=rel.target_ref
        assert beta is not None and beta.data_id=="beta" and rel.save.isEnabled()
        rel.kind.setCurrentIndex(rel.kind.findData(RegisteredRelationKind.USER))
        rel.name.setText("Test relation")
        rel.description.setPlainText("User description")
        rel.evidence.setPlainText("Synthetic evidence")
        monkeypatch.setattr(editor,"confirm",lambda *args:True)
        rel.save.click()
        assert len(rel.lookup.items)==1
        rid=rel.lookup.items[0].record.relation_id
        assert settings.relation_lookup(beta).data.items[0].record.relation_id==rid
        # Edit requires rechecking exact endpoint.
        assert not rel.save.isEnabled()
        rel.target_load.click()
        drain()
        rel.targets.setCurrentIndex(1)
        rel.target_check.click()
        drain()
        rel.description.setPlainText("Updated description")
        rel.save.click()
        assert rel.lookup.items[0].record.revision==1
        shell.go_back()
        drain()
        assert shell.state.active_route=="hero.codex" and codex.snapshot.hero_ref==alpha
        assert codex.tabs.isTabVisible(tab) and codex.registered_list.count()==1
        codex.tabs.setCurrentIndex(tab)
        codex.registered_list.setCurrentRow(0)
        assert "USER_REGISTERED_UNVERIFIED" in codex.registered_evidence.toPlainText()
        assert "Updated description" in codex.registered_evidence.toPlainText()
        codex.registered_open.click()
        drain()
        assert "beta.info.darkest" in codex.registered_detail.toPlainText()
        assert codex.snapshot.hero_ref==alpha
        codex.registered_close.click()
        assert codex.registered_detail.isHidden() and codex.registered_list.currentRow()==0
        codex.registered_manage.click()
        drain()
        rel.records.setCurrentIndex(1)
        rel.delete.click()
        assert rel.lookup.status=="NOT_REGISTERED"
        shell.go_back()
        drain()
        assert codex.snapshot.hero_ref==alpha and not codex.tabs.isTabVisible(tab)
        assert settings.relation_lookup(beta).data.status=="NOT_REGISTERED"
    finally:
        drain()
        shell.close()
        assert bridge.shutdown()
