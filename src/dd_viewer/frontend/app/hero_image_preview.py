"""Local Qt PNG preview only. No path-based reads, cache or renderer."""
from PySide6.QtCore import QByteArray,QBuffer,QIODevice,QSize,Qt
from PySide6.QtGui import QImageReader,QPixmap,QIcon
from PySide6.QtWidgets import QLabel,QStyle

def preview(asset,width,height):
    if asset is None or asset.status!="PNG_READY" or asset.png is None or asset.dimensions is None:
        return None
    w,h=asset.dimensions
    if len(asset.png)>4*1024*1024 or min(w,h)<1 or max(w,h)>2048 or w*h>4*1024*1024:
        return None
    data=QByteArray(asset.png)
    device=QBuffer(data)
    if not device.open(QIODevice.OpenModeFlag.ReadOnly):
        return None
    reader=QImageReader(device,b"png")
    size=reader.size()
    if (size.width(),size.height())!=(w,h):
        return None
    reader.setScaledSize(size.scaled(QSize(width,height),Qt.AspectRatioMode.KeepAspectRatio))
    image=reader.read()
    return None if image.isNull() else QPixmap.fromImage(image)

def set_standing(button,asset,*,stale=False):
    pixmap=preview(asset,120,105) if not stale else None
    if pixmap is None:
        button.setIcon(button.style().standardIcon(QStyle.StandardPixmap.SP_FileIcon))
        button.setIconSize(QSize(48,48))
    else:
        button.setIcon(QIcon(pixmap))
        button.setIconSize(QSize(120,105))
    return pixmap is not None

def header_label(asset,default_text):
    label=QLabel()
    label.setAlignment(Qt.AlignmentFlag.AlignCenter)
    label.setTextFormat(Qt.TextFormat.PlainText)
    pixmap=preview(asset,600,180)
    if pixmap is None:
        label.setText(default_text)
        label.setMinimumHeight(42)
        label.setStyleSheet("background: palette(alternate-base);")
    else:
        label.setPixmap(pixmap)
    return label
