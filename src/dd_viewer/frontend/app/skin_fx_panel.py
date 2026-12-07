"""P02 FX provider session selection from the existing A06 scan."""
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QWidget,QVBoxLayout,QLabel,QListWidget,QListWidgetItem,QPlainTextEdit,QPushButton
from dd_viewer.shared.models.skin_fx import discover_fx,FxSelection,set_fx_enabled

class SkinFxPanel(QWidget):
    def __init__(self):
        super().__init__()
        self.selection=None
        self.current=False
        self.notice=""
        layout=QVBoxLayout(self)
        self.status=QLabel()
        self.status.setTextFormat(Qt.TextFormat.PlainText)
        self.status.setWordWrap(True)
        layout.addWidget(self.status)
        self.providers=QListWidget()
        layout.addWidget(self.providers,1)
        self.details=QPlainTextEdit()
        self.details.setReadOnly(True)
        layout.addWidget(self.details,1)
        self.runtime=QPushButton("FX Runtime — A03 required")
        self.runtime.setEnabled(False)
        layout.addWidget(self.runtime)
        self.providers.currentItemChanged.connect(self.show_details)
        self.providers.itemChanged.connect(self.changed)
        self.present(None)

    def present(self,report):
        previous=bool(self.selection and self.selection.enabled_ids)
        self.selection=None
        self.providers.blockSignals(True)
        self.providers.clear()
        self.details.clear()
        self.notice="Previous FX requests cleared; reconfirm after scan" if previous else self.notice if report is not None else ""
        if report is not None:
            try:self.selection=FxSelection(discover_fx(report))
            except (ValueError,TypeError):self.notice="FX inventory mismatch; reload"
        if self.selection:
            for p in self.selection.catalog.providers:
                item=QListWidgetItem(f"{p.source.source_type.value} | {p.source.mod_id or p.source.source_id} | {p.hero_folder} | {len(p.files)} FX")
                item.setData(Qt.ItemDataRole.UserRole,p)
                usable=p.complete and p.inventory_status=="COMMITTED_INVENTORY" and not any(i in p.issues for i in ("AMBIGUOUS_FX_PATH","UNREADABLE_OR_UNHASHED"))
                if usable:
                    item.setFlags(item.flags()|Qt.ItemFlag.ItemIsUserCheckable)
                    item.setCheckState(Qt.CheckState.Unchecked)
                self.providers.addItem(item)
        self.providers.blockSignals(False)
        if self.providers.count():self.providers.setCurrentRow(0)
        self.update_status()
        self.set_current(self.current)

    def set_current(self,value):
        self.current=value
        self.providers.setEnabled(value and self.selection is not None)
        self.runtime.setEnabled(False)

    def update_status(self):
        if self.selection is None:
            self.status.setText(self.notice or "No current FX context")
            return
        s=self.selection
        self.status.setText(f"{s.catalog.hero_ref.data_id} | r{s.catalog.index_revision} | providers {len(s.catalog.providers)} | enabled requests {len(s.enabled_ids)} | {s.catalog.coverage} | effective / binding / required UNKNOWN | merge BLOCKED. {self.notice}")
        self.show_details(self.providers.currentItem())

    def changed(self,item):
        if not self.current or self.selection is None:return
        p=item.data(Qt.ItemDataRole.UserRole)
        try:self.selection=set_fx_enabled(self.selection,p,item.checkState()==Qt.CheckState.Checked)
        except (ValueError,TypeError):
            self.notice="FX request rejected; exact complete observations required"
            self.providers.blockSignals(True)
            item.setCheckState(Qt.CheckState.Checked if p.provider_id in self.selection.enabled_ids else Qt.CheckState.Unchecked)
            self.providers.blockSignals(False)
        else:self.notice="Session FX intent only; skin selection unchanged"
        self.update_status()

    def show_details(self,item,*_):
        self.details.clear()
        if self.selection is None:return
        lines=["Source coverage (absence of observation is not required-file absence)"]
        for row in self.selection.catalog.sources:
            lines.append(f"{row.source.source_type.value} | {row.source.source_id} | r{row.source.source_revision} | {row.status} | {row.inventory_status} | {row.provider_count} providers")
        p=item.data(Qt.ItemDataRole.UserRole) if item is not None else None
        if p is not None:
            lines.extend(("",f"Provider: {p.provider_id}",f"Source: {p.source.source_type.value} | {p.source.source_id} | r{p.source.source_revision} | {p.source.mod_id or 'ID unavailable'}",
                f"Hero folder: {p.hero_folder}",f"Origin: {p.origin}; default/custom behavior UNKNOWN",
                f"Enabled request: {p.provider_id in self.selection.enabled_ids}",
                f"Effective files: {p.effective_status} | Skill / Action: {p.binding_status} | Required: {p.required_status} | Runtime: {p.runtime_status}",
                " / ".join(p.issues),"Observed files (not an applied FX set)"))
            for o in p.files[:200]:
                r=o.resource.ref
                lines.append(f"{o.scope} | {o.resource.role} | {o.candidate_id or 'NO_SLOT_BINDING'} | {r.path} | SHA-256 {r.fingerprint.digest if r.fingerprint else 'UNKNOWN'}")
            if len(p.files)>200:lines.append(f"Showing first 200 of {len(p.files)} observations")
        self.details.setPlainText("\n".join(lines))
