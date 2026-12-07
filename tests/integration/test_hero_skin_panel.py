"""Actual Qt worker skin menu, source scopes, exact candidate details, revision invalidation."""
from time import monotonic,sleep
from struct import pack
import zlib
from dd_viewer.bootstrap import create_read_session,create_preferences,READ_ROUTES
from dd_viewer.shared.contracts.read_session import ReadCommand,ReadOperation as R
from dd_viewer.shared.contracts.result import ResultStatus
from dd_viewer.shared.models.identity import SourceType

def test_skin_menu_actual_qt_worker(tmp_path,monkeypatch):
    monkeypatch.setenv("QT_QPA_PLATFORM","offscreen")
    from PySide6.QtWidgets import QApplication
    from dd_viewer.backend.services.common.navigation import RouteRegistry
    from dd_viewer.frontend.app.shell import AppShell
    from dd_viewer.frontend.app.task_bridge import TaskBridge
    def chunk(k,d):return pack(">I",len(d))+k+d+pack(">I",zlib.crc32(k+d)&0xffffffff)
    image=b"\x89PNG\r\n\x1a\n"+chunk(b"IHDR",pack(">IIBBBBB",1,1,8,2,0,0,0))+chunk(b"IDAT",zlib.compress(b"\x00\x01\x02\x03"))+chunk(b"IEND",b"")
    for name in ("hero","skin","pending"):
        folder=tmp_path/name/"heroes"/"alpha"
        skin=folder/"alpha_A"
        skin.mkdir(parents=True)
        if name!="skin":(folder/"alpha.info.darkest").write_text("id_index: .index 0",encoding="utf-8")
        (skin/"alpha_portrait_roster.png").write_bytes(image)
    def factory():
        session=create_read_session()
        def run(c):return session.execute(c,lambda:False)
        for name in ("hero","skin","pending"):
            p=run(ReadCommand(R.PREVIEW,path=str(tmp_path/name),source_type=SourceType.LOCAL_MOD)).data
            ref=run(ReadCommand(R.REGISTER,token=p.token,confirmed=True)).data.refresh_ref
            if name!="pending":assert run(ReadCommand(R.REFRESH,source_id=ref.source_id,source_revision=ref.source_revision,confirmed=True)).status is ResultStatus.OK
        return session
    app=QApplication.instance() or QApplication([])
    bridge=TaskBridge(factory)
    nav=RouteRegistry(enabled_routes=(*READ_ROUTES,"hero.skin","favorites"))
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
        assert shell.open_route("hero.skin").supported
        panel=shell.hero_skin_panel
        panel.search.setText("alpha")
        panel.load.click()
        drain()
        assert panel.heroes.count()==2
        panel.heroes.setCurrentIndex(1)
        panel.select.click()
        drain()
        report=panel.report
        assert report is not None and panel.candidates.count()==2
        assert "SOURCE_NOT_CURRENT" in panel.source_status.toPlainText()
        assert "PARTIAL_INVENTORY" in panel.status.text()
        panel.candidates.setCurrentRow(1)
        assert "SHA-256" in panel.details.toPlainText() and panel.details.isReadOnly()
        assert "Merge: BLOCKED" in panel.details.toPlainText() and not panel.merge.isEnabled()
        assert panel.scan_scope.count()==8
        other=next(c for c in report.candidates if c.association=="HERO_ID_PATH_CANDIDATE")
        idx=next(i for i in range(panel.scan_scope.count()) if str(other.source.source_id) in panel.scan_scope.itemText(i))
        panel.scan_scope.setCurrentIndex(idx)
        assert panel.report is None and panel.candidates.count()==0 and not panel.details.toPlainText()
        panel.scan.click()
        drain()
        assert panel.report.candidates==(other,)
        panel.scan_scope.setCurrentIndex(0)
        panel.scan.click()
        drain()
        assert panel.report==report and panel.candidates.count()==2
        panel.candidates.setCurrentRow(0)
        chosen=panel.candidates.currentItem().data(256).candidate_id
        panel.scan.click()
        drain()
        assert panel.candidates.currentItem().data(256).candidate_id==chosen
        # Other work invalidates current context, no stale candidate details remain.
        bridge.submit(ReadCommand(R.LIST))
        drain()
        assert panel.report is None and panel.hero_ref is None and not panel.scan.isEnabled()
        assert not panel.details.toPlainText()
        assert all((tmp_path/name/"heroes"/"alpha"/"alpha_A"/"alpha_portrait_roster.png").read_bytes()==image for name in ("hero","skin","pending"))
    finally:
        drain()
        shell.close()
        assert bridge.shutdown()
