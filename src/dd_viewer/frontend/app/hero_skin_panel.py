"""P02 read-only skin candidate list. Committed inventory only; no renderer or plan mutation."""
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (QWidget,QVBoxLayout,QHBoxLayout,QLabel,QLineEdit,QComboBox,
    QPushButton,QListWidget,QListWidgetItem,QPlainTextEdit,QSplitter)
from dd_viewer.shared.contracts.read_session import ReadCommand,ReadOperation as R,SOURCE_TYPES
from dd_viewer.shared.contracts.query import Query,PageRequest,Page
from dd_viewer.shared.contracts.result import ResultStatus
from dd_viewer.shared.models.hero_list import HeroCandidateItem
from dd_viewer.shared.models.hero_skins import SkinScanResult
from dd_viewer.shared.models.identity import RecordRef

class HeroSkinPanel(QWidget):
    def __init__(self,shell,bridge):
        super().__init__()
        self.shell,self.bridge=shell,bridge
        self.active=False
        self.task_id=None
        self.operation=None
        self.requested=None
        self.expected=None
        self.page=None
        self.picker_current=False
        self.hero_ref=None
        self.index_revision=None
        self.report=None
        self.source_catalog={}
        self.preferred=None
        self.message=""
        self.observed_language=self.language()
        layout=QVBoxLayout(self)
        self.heading=QLabel()
        self.heading.setTextFormat(Qt.TextFormat.PlainText)
        self.heading.setWordWrap(True)
        layout.addWidget(self.heading)
        picker=QHBoxLayout()
        self.search=QLineEdit()
        self.search.setMaxLength(256)
        self.hero_source=QComboBox()
        self.hero_source.addItem("All sources",None)
        for kind in SOURCE_TYPES:self.hero_source.addItem(kind.value,kind.value)
        self.load=QPushButton()
        self.next=QPushButton()
        self.heroes=QComboBox()
        self.select=QPushButton()
        for w in (self.search,self.hero_source,self.load,self.next,self.heroes,self.select):picker.addWidget(w)
        layout.addLayout(picker)
        self.hero_label=QLabel()
        self.hero_label.setTextFormat(Qt.TextFormat.PlainText)
        self.hero_label.setWordWrap(True)
        layout.addWidget(self.hero_label)
        row=QHBoxLayout()
        self.scan_scope=QComboBox()
        self.scan_scope.addItem("All registered sources",("all",None))
        for kind in SOURCE_TYPES:self.scan_scope.addItem(kind.value,("type",kind.value))
        self.scan=QPushButton()
        self.cancel=QPushButton()
        for w in (self.scan_scope,self.scan,self.cancel):row.addWidget(w)
        layout.addLayout(row)
        self.status=QLabel()
        self.status.setTextFormat(Qt.TextFormat.PlainText)
        self.status.setWordWrap(True)
        layout.addWidget(self.status)
        self.source_status=QPlainTextEdit()
        self.source_status.setReadOnly(True)
        self.source_status.setMaximumHeight(120)
        layout.addWidget(self.source_status)
        split=QSplitter(Qt.Orientation.Horizontal)
        self.candidates=QListWidget()
        split.addWidget(self.candidates)
        self.details=QPlainTextEdit()
        self.details.setReadOnly(True)
        split.addWidget(self.details)
        split.setSizes([360,480])
        layout.addWidget(split,1)
        self.merge=QPushButton()
        self.merge.setEnabled(False)
        layout.addWidget(self.merge)
        self.load.clicked.connect(lambda:self.load_choices(None))
        self.next.clicked.connect(lambda:self.load_choices(self.page.next_cursor if self.page else None))
        self.search.returnPressed.connect(lambda:self.load_choices(None))
        self.search.textChanged.connect(self.picker_changed)
        self.hero_source.currentIndexChanged.connect(self.picker_changed)
        self.heroes.currentIndexChanged.connect(self.update_buttons)
        self.select.clicked.connect(self.select_hero)
        self.scan_scope.currentIndexChanged.connect(self.scope_changed)
        self.scan.clicked.connect(self.scan_current)
        self.cancel.clicked.connect(lambda:self.bridge.cancel(self.task_id))
        self.candidates.currentItemChanged.connect(self.show_candidate)
        bridge.event.connect(self.update_buttons)
        bridge.completed.connect(self.completed)
        self.translate()
        self.hide()

    def language(self):
        return self.shell.applied_settings.game_language if self.shell.applied_settings else self.shell.language

    def t(self,ko,en):return self.shell.tr_pair(ko,en)

    def conditions(self):
        return self.search.text(),self.hero_source.currentData(),self.language()

    def scope(self):
        value=self.scan_scope.currentData()
        kind,choice=value if isinstance(value,(list,tuple)) and len(value)==2 else ("all",None)
        if kind=="source":
            source=self.source_catalog.get(str(choice))
            if source is None:raise ValueError("source selection unavailable")
            return (source.source_type,),source.source_id
        return (SOURCE_TYPES if kind=="all" else tuple(s for s in SOURCE_TYPES if s.value==choice)),None

    def translate(self):
        self.heading.setText(self.t("영웅 스킨 — READ ONLY · 등록/갱신된 인덱스의 후보만 조회. 원본 변경은 데이터 파일에서 출처 갱신 후 다시 조회.","Hero Skins — READ ONLY · committed inventory candidates only. Refresh changed sources in Data Files, then reload heroes."))
        self.search.setPlaceholderText(self.t("영웅 이름 / ID","Hero name / ID"))
        self.load.setText(self.t("영웅 조회","Load heroes"))
        self.next.setText(self.t("다음","Next"))
        self.select.setText(self.t("영웅 선택 및 탐색","Select hero and scan"))
        self.scan.setText(self.t("후보 다시 조회","Reload candidates"))
        self.cancel.setText(self.t("취소","Cancel"))
        self.merge.setText(self.t("병합 — 검증 전 비활성","Merge — gated"))
        if self.observed_language!=self.language():
            self.observed_language=self.language()
            self.invalidate("Language changed; reload hero")
        self.update_buttons()

    def show_route(self,route):
        self.active=route=="hero.skin"
        self.setVisible(self.active)
        if not self.active and self.task_id is not None:self.bridge.cancel(self.task_id)
        self.update_buttons()

    def picker_changed(self,*_):
        self.picker_current=False
        self.clear_context("Hero search changed; reload")
        self.update_buttons()

    def clear_report(self,message):
        self.report=None
        self.candidates.clear()
        self.details.clear()
        self.source_status.clear()
        self.status.setText(message)

    def reset_catalog(self):
        self.source_catalog={}
        self.scan_scope.blockSignals(True)
        while self.scan_scope.count()>1+len(SOURCE_TYPES):self.scan_scope.removeItem(self.scan_scope.count()-1)
        self.scan_scope.setCurrentIndex(0)
        self.scan_scope.blockSignals(False)

    def clear_context(self,message):
        self.hero_ref=None
        self.index_revision=None
        self.hero_label.clear()
        self.reset_catalog()
        self.clear_report(message)
        self.update_buttons()

    def invalidate(self,message):
        self.picker_current=False
        self.clear_context(message)

    def scope_changed(self,*_):
        self.clear_report("Source scope changed; reload candidates")
        self.update_buttons()

    def submit(self,command,operation,requested):
        if not self.active or self.task_id is not None or not self.bridge.accepting:return
        try:self.task_id=self.bridge.submit(command).operation_id
        except (ValueError,TypeError):
            self.invalidate("Request rejected")
            return
        self.operation=operation
        self.requested=requested
        self.status.setText("Loading committed inventory" if operation=="scan" else "Loading hero choices")
        self.update_buttons()

    def load_choices(self,cursor):
        if not self.load.isEnabled():return
        source=self.hero_source.currentData()
        types=SOURCE_TYPES if source is None else tuple(s for s in SOURCE_TYPES if s.value==source)
        self.picker_current=False
        self.clear_context("Loading heroes")
        self.submit(ReadCommand(R.VIEW_LIST,query=Query("hero_list",self.language(),text=self.search.text(),page_request=PageRequest(24,cursor)),
            source_types=types),"list",self.conditions())

    def select_hero(self):
        if self.select.isEnabled():self.open_exact(self.heroes.currentData(),self.page.index_revision)

    def open_exact(self,ref,revision):
        if not self.active or self.task_id is not None or not self.bridge.accepting or not isinstance(ref,RecordRef) or ref.entity_type!="hero_class" or ref.record_revision is None:return
        self.clear_context("Checking exact hero")
        self.hero_ref,self.index_revision=ref,revision
        self.hero_label.setText(f"{ref.data_id} | {ref.source.value} | {ref.source_id} | {ref.record_id} | r{ref.record_revision}")
        self.scan_current()

    def scan_current(self):
        if not self.active or self.task_id is not None or not self.bridge.accepting or self.hero_ref is None:return
        try:types,sid=self.scope()
        except ValueError:
            self.invalidate("Source scope unavailable")
            return
        item=self.candidates.currentItem()
        self.preferred=item.data(Qt.ItemDataRole.UserRole).candidate_id if item is not None else None
        self.clear_report("Loading")
        self.expected=(self.hero_ref,self.index_revision,types,sid)
        self.submit(ReadCommand(R.HERO_SKINS,record_ref=self.hero_ref,expected_index_revision=self.index_revision,source_types=types,skin_source_id=sid),
            "scan",(self.conditions(),types,sid))

    def completed(self,event,result):
        if event.task.operation_id!=self.task_id:
            # Conservative invalidation: unknown external work could change
            # source registration, index or game language; no stale display.
            if self.page is not None or self.hero_ref is not None:self.invalidate("Other task completed; reload heroes")
            return
        operation=self.operation
        self.task_id=None
        self.operation=None
        if not self.active or result.status not in (ResultStatus.OK,ResultStatus.PARTIAL):
            self.invalidate(result.errors[0].message_key if result.errors else "Cancelled / unavailable")
            return
        if operation=="list" and self.requested==self.conditions() and isinstance(result.data,Page) and all(isinstance(r,HeroCandidateItem) for r in result.data.items):
            self.page=result.data
            self.heroes.clear()
            self.heroes.addItem("Select exact hero",None)
            for row in self.page.items:
                if row.record_ref is not None and not row.candidate.stale:
                    ref=row.record_ref
                    self.heroes.addItem(f"{row.display_name or ref.data_id} | {ref.source.value} | {ref.source_id}",ref)
            self.picker_current=True
            self.status.setText("Select exact hero | "+("partial hero coverage" if self.page.total is None else f"{self.page.total} hero candidates"))
        elif operation=="scan" and self.expected is not None and isinstance(result.data,SkinScanResult):
            ref,revision,types,sid=self.expected
            valid=(self.requested==(self.conditions(),types,sid) and self.scope()==(types,sid)
                and result.revision is not None and result.revision.index_revision==revision
                and (result.data.hero_ref,result.data.index_revision)==(ref,revision)
                and all(row.source.source_type in types and (sid is None or row.source.source_id==sid)
                    and all(c.target_hero==ref and c.source==row.source for c in row.candidates) for row in result.data.sources))
            if not valid:self.invalidate("Unexpected or stale skin response")
            else:self.present(result.data,types,sid)
        else:self.invalidate("Unexpected response")
        self.update_buttons()

    def present(self,report,types,sid):
        self.report=report
        if types==SOURCE_TYPES and sid is None:
            self.reset_catalog()
            self.scan_scope.blockSignals(True)
            for row in report.sources:
                source=row.source
                self.source_catalog[str(source.source_id)]=source
                label=f"{source.source_type.value} | {source.mod_id or 'ID unavailable'} | {source.source_id}"
                self.scan_scope.addItem(label,("source",str(source.source_id)))
            self.scan_scope.blockSignals(False)
        self.status.setText(f"{len(report.candidates)} candidate(s) | {report.coverage} | observed default: {report.default_skin_id or 'UNKNOWN'} | {report.default_reason}")
        self.source_status.setPlainText("\n".join(
            f"{row.source.source_type.value} | {row.source.mod_id or 'ID unavailable'} | {row.source.source_id} | r{row.source.source_revision} | {row.inventory_status} | {len(row.candidates)} candidates\n"
            +" / ".join(row.diagnostics) for row in report.sources))
        self.candidates.clear()
        chosen=None
        for candidate in report.candidates:
            item=QListWidgetItem(f"{candidate.relative_folder.rsplit('/',1)[-1]} | {candidate.original_slot} | {candidate.source.source_type.value} | {candidate.source.mod_id or candidate.source.source_id} | {candidate.classification}")
            item.setData(Qt.ItemDataRole.UserRole,candidate)
            self.candidates.addItem(item)
            if candidate.candidate_id==self.preferred:chosen=item
        if chosen is not None:self.candidates.setCurrentItem(chosen)
        self.show_candidate(self.candidates.currentItem())

    def show_candidate(self,item,*_):
        self.details.clear()
        if item is None or self.report is None:return
        candidate=item.data(Qt.ItemDataRole.UserRole)
        if candidate not in self.report.candidates:return
        row=next(s for s in self.report.sources if s.source==candidate.source)
        lines=[f"Candidate: {candidate.candidate_id}",f"Hero: {candidate.target_hero.data_id} | {candidate.target_hero.record_id}",
            f"Source: {candidate.source.source_type.value} | {candidate.source.source_id} | {candidate.source.mod_id or 'ID unavailable'}",
            f"Folder: {candidate.relative_folder}",f"Original slot: {candidate.original_slot} | prefix: {candidate.prefix}",
            f"Association: {candidate.association}",f"Portrait: {candidate.portrait_status} (preview not loaded)",
            f"Observed Viewer default: {candidate.observed_default}",f"Classification: {candidate.classification}",
            f"Effective files: {candidate.effective_files_status}",f"Runtime: {candidate.runtime_status}",
            "Merge: BLOCKED — not selected for production","Candidate files (observations, not verified effective set)"]
        for resource in candidate.files:
            lines.append(f"{resource.role} | {resource.ref.path} | SHA-256 {resource.ref.fingerprint.digest}")
        lines.append("Shared source observations (not assigned to this candidate)")
        for resource in row.shared_resources:
            lines.append(f"{resource.role} | {resource.ref.path} | SHA-256 {resource.ref.fingerprint.digest}")
        self.details.setPlainText("\n".join(lines))

    def update_buttons(self,*_):
        ready=self.active and self.task_id is None and self.bridge.accepting
        for widget in (self.search,self.hero_source,self.heroes,self.load):widget.setEnabled(ready)
        self.next.setEnabled(ready and self.picker_current and self.page is not None and self.page.next_cursor is not None)
        self.select.setEnabled(ready and self.picker_current and self.heroes.currentData() is not None)
        self.scan_scope.setEnabled(ready and self.hero_ref is not None)
        self.scan.setEnabled(ready and self.hero_ref is not None)
        self.cancel.setEnabled(self.active and self.task_id is not None and self.bridge.cancellable)
        self.candidates.setEnabled(ready and self.report is not None)
        self.merge.setEnabled(False)
