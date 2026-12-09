import os
os.environ.setdefault("QT_QPA_PLATFORM","offscreen")
from PySide6.QtWidgets import QApplication
from dd_viewer.bootstrap import create_preferences
from dd_viewer.backend.services.common.navigation import RouteRegistry
from dd_viewer.frontend.app.shell import AppShell
from dd_viewer.frontend.ui_language import ui_text
from dd_viewer.shared.models.preferences import UI_LANGUAGE_OPTIONS

def test_alpha_qt_all_language_switches():
    app=QApplication.instance() or QApplication([])
    nav=RouteRegistry(enabled_routes=("settings","favorites","hero.list"))
    fav,settings=create_preferences(nav,ui_language="koreana")
    window=AppShell(nav,"test",favorites=fav,settings_service=settings)
    try:
        window.show()
        assert window.lang.count()==14
        assert window.preference_panel.controls["ui_language"].count()==14
        for value,_ in UI_LANGUAGE_OPTIONS:
            window.lang.setCurrentIndex(window.lang.findData(value))
            app.processEvents()
            assert window.language==value
            assert window.applied_settings.game_language=="koreana"
            assert window.preference_panel.controls["ui_language"].currentData()==value
            assert window.page_title.text()==ui_text(value,"menu.home")
            for group in window.groups:
                assert group.button.accessibleName()==ui_text(value,"menu."+group.group.group_id)
                for route,button in group.items:
                    assert button.text()==ui_text(value,"menu."+route.route_id)
            menu=window.build_group_menu(window.groups[2].group)
            assert menu.actions()[0].text()==ui_text(value,"menu.hero.list")
            menu.deleteLater()
        window.open_route("settings")
        control=window.preference_panel.controls["ui_language"]
        control.setCurrentIndex(control.findData("ja"))
        assert window.preference_panel.apply_draft()
        assert window.lang.currentData()=="ja"
        assert window.applied_settings.game_language=="koreana"
    finally:
        window.close()
