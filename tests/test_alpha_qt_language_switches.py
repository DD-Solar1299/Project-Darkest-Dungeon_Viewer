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


def test_alpha_specialist_delta_controls_and_stable_choices_all_languages():
    from dd_viewer.bootstrap import create_read_session,create_diagnostics,READ_ROUTES
    from dd_viewer.frontend.app.task_bridge import TaskBridge
    app=QApplication.instance() or QApplication([])
    nav=RouteRegistry(enabled_routes=(*READ_ROUTES,"favorites","hero.list","hero.viewer","hero.build","hero.codex","hero.skin","hero.settings"))
    fav,settings=create_preferences(nav,ui_language="koreana")
    bridge=TaskBridge(create_read_session,diagnostics=create_diagnostics())
    window=AppShell(nav,"test",bridge,favorites=fav,settings_service=settings)
    try:
        skin=window.hero_skin_panel
        read=window.read_panel
        build=window.hero_build_panel
        codex=window.hero_codex_panel
        assert skin is not None and build is not None and codex is not None
        skin.direction.setCurrentIndex(skin.direction.findData(True))
        selected=skin.direction.currentData()
        for value,_ in UI_LANGUAGE_OPTIONS:
            window.lang.setCurrentIndex(window.lang.findData(value))
            app.processEvents()
            assert window.language==value
            for widget,key in ((skin.heading,"alpha.skin.inventory_notice"),(skin.select,"alpha.skin.select_and_scan"),
                               (skin.scan,"alpha.skin.reload_candidates"),(skin.merge,"alpha.skin.merge_gated"),
                               (skin.preview_load,"alpha.skin.inspect_assets"),(skin.reset_filters,"alpha.skin.reset_filters"),
                               (skin.select_visible,"alpha.skin.select_results"),(skin.deselect_visible,"alpha.skin.deselect_results"),
                               (skin.clear_selection,"alpha.skin.clear_selection"),(read.loc_load,"alpha.loc.diagnostics_files"),
                               (read.loc_run,"alpha.loc.read_only_check")):
                assert widget.text()==ui_text(value,key)
            assert skin.candidate_search.placeholderText()==ui_text(value,"alpha.skin.search_ids")
            assert read.loc_source.placeholderText()==ui_text(value,"alpha.loc.source_language_id")
            assert read.loc_target.placeholderText()==ui_text(value,"alpha.loc.target_language_id")
            assert read.loc_files.accessibleName()==ui_text(value,"alpha.loc.file")
            assert read.loc_result.accessibleName()==ui_text(value,"alpha.loc.diagnostic_result")
            assert skin.direction.currentData()==selected
            assert skin.direction.currentText()==ui_text(value,"alpha.skin.descending")
            assert skin.preview_tabs.tabText(0)==ui_text(value,"alpha.skin.tab_details")
            assert skin.preview_tabs.tabText(8)==ui_text(value,"alpha.skin.tab_pack_preparation")
            assert skin.filter_source.itemText(0)==ui_text(value,"alpha.skin.all_scanned_sources")
            assert build.mode.itemText(build.mode.findData("BASE"))==ui_text(value,"field.base")
            assert build.mode.itemText(build.mode.findData("SAVE"))==ui_text(value,"field.save_blocked_a06")
            assert not build.mode.model().item(build.mode.findData("SAVE")).isEnabled()
            assert build.mod_search.placeholderText()==ui_text(value,"hint.data_id_search_all_registered_source_types")
            assert codex.tabs.tabText(0)==ui_text(value,"tab.hero_background")
            assert not skin.merge.isEnabled()
            assert not skin.build_pack.isEnabled()
            assert skin.build_pack.text()==ui_text(value,"alpha.skin.build_pack_gated")
            assert skin.force_ack.text()==ui_text(value,"alpha.skin.slot_only_ack")
            assert skin.counts.text()==ui_text(value,"alpha.skin.selection_counts").format(total=0,results=0,selected=0,visible=0)
            assert window.applied_settings.game_language=="koreana"
    finally:
        window.close()
        assert bridge.shutdown()


def test_alpha_dynamic_context_and_child_widgets_all_languages():
    from uuid import uuid4
    from dd_viewer.bootstrap import create_read_session,create_diagnostics,READ_ROUTES
    from dd_viewer.frontend.app.task_bridge import TaskBridge
    from dd_viewer.shared.contracts.read_session import CandidateView
    from dd_viewer.shared.models.identity import SourceType,SourceStatus
    app=QApplication.instance() or QApplication([])
    nav=RouteRegistry(enabled_routes=(*READ_ROUTES,"favorites","hero.list","hero.viewer","hero.build","hero.codex","hero.skin","hero.settings"))
    fav,settings=create_preferences(nav,ui_language="koreana")
    bridge=TaskBridge(create_read_session,diagnostics=create_diagnostics())
    window=AppShell(nav,"test",bridge,favorites=fav,settings_service=settings)
    try:
        window.resize(1440,900)
        window.show()
        skin=window.hero_skin_panel
        build=window.hero_build_panel
        read=window.read_panel
        comic=window.hero_comic_settings_panel
        assert window.open_route("hero.skin").supported
        skin.direction.setCurrentIndex(skin.direction.findData(True))
        candidate=CandidateView(uuid4(),SourceType.BASE_GAME,"fixture",SourceStatus.CANDIDATE,
            ("structure:heroes,effects,shared","binary_candidate:_windows/Darkest.exe","Title missing or ambiguous","project.xml"))
        read.candidate=candidate
        read.render_candidate()
        skin.set_message(skin.status,"alpha.skin.hero_candidates",count=7)
        build.message=("label.modifier_page_value_value",{"mod_page_items_count":4,"mod_page_total":12})
        build.update_buttons()  # Render the fixture before the first (possibly unchanged) language selection.
        comic.set_status("action.index_revision_changed_reload_exact_hero")
        for value,_ in UI_LANGUAGE_OPTIONS:
            window.lang.setCurrentIndex(window.lang.findData(value))
            app.processEvents()
            assert window.applied_settings.game_language=="koreana"
            assert skin.direction.currentData() is True
            assert skin.status.text()==ui_text(value,"alpha.skin.hero_candidates").format(count=7)
            assert ui_text(value,"label.modifier_page_value_value").format(mod_page_items_count=4,mod_page_total=12) in build.note.text()
            assert comic.status.text()==ui_text(value,"action.index_revision_changed_reload_exact_hero")
            assert read.candidate is candidate
            assert ui_text(value,"alpha.source.candidate") in read.preview_note.text()
            assert ui_text(value,"alpha.source.structure").format(value="heroes,effects,shared") in read.preview_note.text()
            assert "_windows/Darkest.exe" in read.preview_note.text() and "project.xml" in read.preview_note.text()
            assert skin.palette.table.horizontalHeaderItem(5).text()==ui_text(value,"alpha.palette.protection")
            assert skin.palette.assign.text()==ui_text(value,"alpha.palette.assign")
            assert skin.fx.runtime.text()==ui_text(value,"alpha.fx.runtime_gated")
            assert not skin.palette.assign.isEnabled() and not skin.fx.runtime.isEnabled() and not skin.merge.isEnabled()
            assert build.library.save_meta.text()==ui_text(value,"action.save_user_roles_tags_session")
            assert comic.relation_editor.save.text()==ui_text(value,"action.save_relation")
            assert window.hero_codex_panel.special_panel.inspect.text()==ui_text(value,"action.inspect_exact_related_record")
            # Real Qt paint via the offscreen platform; does not prove a native
            # Windows monitor, font fallback, wrapping or user visual acceptance.
            assert skin.isVisible()
            image=window.grab()
            assert not image.isNull() and image.width()>0 and image.height()>0
    finally:
        window.close()
        assert bridge.shutdown()
