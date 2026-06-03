import sys
import sqlite3
import math
import os
import platform
from datetime import datetime

from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout,
                             QHBoxLayout, QTableWidget, QTableWidgetItem,
                             QPushButton, QLineEdit, QComboBox, QTextEdit,
                             QMessageBox, QHeaderView, QAbstractItemView, QFrame,
                             QLabel, QStackedWidget, QDialog, QCheckBox,
                             QFileDialog, QStatusBar, QGraphicsDropShadowEffect,
                             QScrollArea, QSizePolicy, QSpacerItem)
from PyQt5.QtGui import (QFont, QDesktopServices, QColor, QPalette, QPainter,
                          QLinearGradient, QRadialGradient, QBrush, QPen,
                          QFontDatabase, QPixmap, QIcon, QConicalGradient,
                          QPolygon)
from PyQt5.QtCore import (Qt, QUrl, QPropertyAnimation, QEasingCurve, QTimer,
                           QRect, QPoint, QSize, pyqtSignal, QObject,
                           QParallelAnimationGroup, QSequentialAnimationGroup,
                           QVariantAnimation)

# ═══════════════════════════════════════════════════════════════════
#   RENK SİSTEMİ  —  "Obsidian Gold" tema
# ═══════════════════════════════════════════════════════════════════
C = {
    # Arka planlar
    "bg_void":    "#02020A",
    "bg_deep":    "#05050F",
    "bg_panel":   "#080816",
    "bg_surface": "#0D0D1E",
    "bg_card":    "#111128",
    "bg_input":   "#161630",
    "bg_hover":   "#1A1A35",
    "bg_active":  "#1E1E3C",

    # Altın ton
    "gold_bright": "#F0C060",
    "gold_mid":    "#C9A030",
    "gold_dim":    "#7A5E18",
    "gold_ghost":  "#2A1E06",

    # Vurgu
    "teal":       "#00C8C8",
    "teal_dim":   "#005858",
    "rose":       "#FF4466",
    "rose_dim":   "#660022",
    "purple":     "#9966FF",
    "purple_dim": "#2A0066",

    # Metin
    "text_hi":    "#EEEEFF",
    "text_mid":   "#7878AA",
    "text_lo":    "#2E2E55",
    "text_gold":  "#C9A030",

    # Çizgi
    "border":     "#14142A",
    "border_lit": "#202040",
    "border_gld": "#3A2C0C",

    # Durum
    "success":    "#00E0A0",
    "danger":     "#FF3355",
    "warn":       "#FFB020",
}

# ─── Gradyan renk tanımları ────────────────────────────────────────
GRAD_GOLD = f"qlineargradient(x1:0,y1:0,x2:1,y2:0, stop:0 {C['gold_mid']}, stop:1 {C['gold_bright']})"
GRAD_TEAL = f"qlineargradient(x1:0,y1:0,x2:1,y2:0, stop:0 {C['teal_dim']}, stop:1 {C['teal']})"


# ═══════════════════════════════════════════════════════════════════
#   MASTER STİL
# ═══════════════════════════════════════════════════════════════════
MASTER_STYLE = f"""
/* ── Temel ─────────────────────────────────────────── */
QMainWindow, QWidget {{
    background-color: {C['bg_deep']};
    color: {C['text_hi']};
    font-family: 'Segoe UI', 'Arial', sans-serif;
    font-size: 23px;
}}

/* ── Sol Panel ──────────────────────────────────────── */
QFrame#solPanel {{
    background-color: {C['bg_panel']};
    border-right: 1px solid {C['border_lit']};
}}

/* ── Logo ────────────────────────────────────────────── */
QLabel#logoGlyph {{
    color: {C['gold_bright']};
    font-size: 46px;
    font-weight: 900;
}}
QLabel#logoTitle {{
    color: {C['text_hi']};
    font-size: 32px;
    font-weight: 700;
    letter-spacing: 3px;
}}
QLabel#logoSub {{
    color: {C['text_mid']};
    font-size: 23px;
    letter-spacing: 6px;
    font-weight: 500;
}}
QLabel#versionBadge {{
    color: {C['gold_mid']};
    background-color: {C['gold_ghost']};
    border: 1px solid {C['border_gld']};
    border-radius: 4px;
    font-size: 23px;
    font-weight: 700;
    letter-spacing: 2px;
    padding: 2px 7px;
}}

/* ── Dividers ────────────────────────────────────────── */
QFrame#divider {{
    background-color: {C['border_lit']};
    max-height: 1px;
    min-height: 1px;
    margin: 0 16px;
}}
QLabel#navHeader {{
    color: {C['text_lo']};
    font-size: 23px;
    letter-spacing: 4px;
    font-weight: 700;
    padding: 0px 22px;
}}

/* ── Menü Butonları ──────────────────────────────────── */
QPushButton#menuBtn {{
    background-color: transparent;
    color: {C['text_mid']};
    border: none;
    border-left: 3px solid transparent;
    text-align: left;
    padding: 20px 26px 20px 32px;
    font-size: 23px;
    font-weight: 500;
    border-radius: 0px;
}}
QPushButton#menuBtn:hover {{
    color: {C['text_hi']};
    background-color: {C['bg_hover']};
    border-left: 3px solid {C['gold_dim']};
}}
QPushButton#menuBtnActive {{
    background-color: {C['bg_active']};
    color: {C['gold_bright']};
    border: none;
    border-left: 3px solid {C['gold_bright']};
    text-align: left;
    padding: 20px 26px 20px 32px;
    font-size: 23px;
    font-weight: 700;
    border-radius: 0px;
}}
QPushButton#menuBtnActive:hover {{
    background-color: {C['bg_active']};
}}

/* ── Sağ Panel ───────────────────────────────────────── */
QStackedWidget#sagPanel {{
    background-color: {C['bg_deep']};
}}

/* ── Sayfa Başlığı ───────────────────────────────────── */
QFrame#pageHeader {{
    background-color: {C['bg_panel']};
    border-bottom: 1px solid {C['border_lit']};
}}
QLabel#pageTitle {{
    color: {C['text_hi']};
    font-size: 46px;
    font-weight: 700;
    letter-spacing: 0.5px;
}}
QLabel#pageSubtitle {{
    color: {C['text_mid']};
    font-size: 23px;
    font-weight: 500;
    letter-spacing: 3px;
}}

/* ── Kart ────────────────────────────────────────────── */
QFrame#card {{
    background-color: {C['bg_card']};
    border: 1px solid {C['border_lit']};
    border-radius: 14px;
}}
QFrame#cardGold {{
    background-color: {C['bg_card']};
    border: 1px solid {C['border_gld']};
    border-radius: 14px;
}}
QLabel#cardTitle {{
    color: {C['gold_bright']};
    font-size: 23px;
    letter-spacing: 4px;
    font-weight: 700;
}}
QLabel#fieldLabel {{
    color: {C['text_mid']};
    font-size: 23px;
    font-weight: 700;
    letter-spacing: 2px;
}}

/* ── Girdiler ────────────────────────────────────────── */
QLineEdit, QComboBox, QTextEdit {{
    background-color: {C['bg_input']};
    border: 1px solid {C['border_lit']};
    padding: 18px 22px;
    border-radius: 8px;
    color: {C['text_hi']};
    font-size: 23px;
    selection-background-color: {C['gold_mid']};
    selection-color: {C['bg_void']};
}}
QTextEdit {{
    font-family: 'Cascadia Code', 'Consolas', 'Courier New', monospace;
    font-size: 23px;
    line-height: 1.6;
}}
QLineEdit:focus, QComboBox:focus, QTextEdit:focus {{
    border: 1px solid {C['gold_mid']};
    background-color: {C['bg_hover']};
    outline: none;
}}
QLineEdit::placeholder {{
    color: {C['text_lo']};
}}
QComboBox::drop-down {{
    border: none;
    width: 30px;
    padding-right: 10px;
}}
QComboBox::down-arrow {{
    image: none;
    border-left: 5px solid transparent;
    border-right: 5px solid transparent;
    border-top: 6px solid {C['text_mid']};
    margin-right: 10px;
}}
QComboBox QAbstractItemView {{
    background-color: {C['bg_surface']};
    color: {C['text_hi']};
    border: 1px solid {C['border_lit']};
    border-radius: 8px;
    selection-background-color: {C['gold_ghost']};
    selection-color: {C['gold_bright']};
    padding: 4px;
    outline: none;
}}
QComboBox QAbstractItemView::item {{
    padding: 10px 14px;
    border-radius: 4px;
}}

/* ── Tablolar ────────────────────────────────────────── */
QTableWidget {{
    background-color: {C['bg_card']};
    border: 1px solid {C['border_lit']};
    border-radius: 12px;
    outline: none;
    color: {C['text_hi']};
    font-size: 23px;
    gridline-color: transparent;
    alternate-background-color: {C['bg_surface']};
}}
QTableWidget::item {{
    padding: 10px 18px;
    border-bottom: 1px solid {C['border']};
}}
QTableWidget::item:selected {{
    background-color: {C['gold_ghost']};
    color: {C['gold_bright']};
}}
QHeaderView::section {{
    background-color: {C['bg_panel']};
    color: {C['text_lo']};
    padding: 18px 22px;
    border: none;
    border-bottom: 1px solid {C['border_lit']};
    font-weight: 700;
    font-size: 23px;
    letter-spacing: 2px;
    text-transform: uppercase;
}}
QHeaderView {{
    background-color: transparent;
}}
QTableWidget QScrollBar:vertical {{
    background: {C['bg_surface']};
    width: 6px;
    border-radius: 3px;
}}
QTableWidget QScrollBar::handle:vertical {{
    background: {C['border_lit']};
    border-radius: 3px;
    min-height: 30px;
}}
QTableWidget QScrollBar::handle:vertical:hover {{
    background: {C['gold_dim']};
}}
QTableWidget QScrollBar::add-line:vertical,
QTableWidget QScrollBar::sub-line:vertical {{
    height: 0px;
}}

/* ── Butonlar ────────────────────────────────────────── */
QPushButton#btnPrimary {{
    background: {GRAD_GOLD};
    color: {C['bg_void']};
    border: none;
    padding: 18px 28px;
    border-radius: 8px;
    font-weight: 700;
    font-size: 23px;
    letter-spacing: 1.5px;
}}
QPushButton#btnPrimary:hover {{
    background: qlineargradient(x1:0,y1:0,x2:1,y2:0,
        stop:0 {C['gold_bright']}, stop:1 #FFD080);
}}
QPushButton#btnPrimary:pressed {{
    background: {C['gold_mid']};
}}

QPushButton#btnSecondary {{
    background-color: transparent;
    color: {C['teal']};
    border: 1px solid {C['teal_dim']};
    padding: 18px 28px;
    border-radius: 8px;
    font-weight: 600;
    font-size: 23px;
    letter-spacing: 1px;
}}
QPushButton#btnSecondary:hover {{
    background-color: {C['teal_dim']};
    border: 1px solid {C['teal']};
    color: {C['text_hi']};
}}

QPushButton#btnDanger {{
    background-color: transparent;
    color: {C['danger']};
    border: 1px solid {C['rose_dim']};
    padding: 18px 28px;
    border-radius: 8px;
    font-weight: 600;
    font-size: 23px;
}}
QPushButton#btnDanger:hover {{
    background-color: {C['rose_dim']};
    border: 1px solid {C['danger']};
    color: {C['text_hi']};
}}

QPushButton#btnGhost {{
    background-color: {C['bg_input']};
    color: {C['text_mid']};
    border: 1px solid {C['border_lit']};
    padding: 17px 20px;
    border-radius: 8px;
    font-weight: 500;
    font-size: 23px;
}}
QPushButton#btnGhost:hover {{
    color: {C['text_hi']};
    border: 1px solid {C['gold_dim']};
    background-color: {C['bg_hover']};
}}

QPushButton#btnToggle {{
    background-color: {C['bg_input']};
    color: {C['text_mid']};
    border: 1px solid {C['border_lit']};
    border-radius: 8px;
    font-size: 23px;
    font-weight: bold;
    padding: 0px;
}}
QPushButton#btnToggle:hover {{
    background-color: {C['gold_ghost']};
    color: {C['gold_bright']};
    border: 1px solid {C['border_gld']};
}}

QPushButton#btnExit {{
    background-color: transparent;
    color: {C['text_lo']};
    border: none;
    text-align: left;
    padding: 20px 26px 20px 32px;
    font-size: 23px;
    font-weight: 400;
    border-left: 3px solid transparent;
    border-radius: 0px;
}}
QPushButton#btnExit:hover {{
    color: {C['danger']};
    background-color: {C['rose_dim']};
    border-left: 3px solid {C['danger']};
}}

/* ── Checkbox ────────────────────────────────────────── */
QCheckBox {{
    color: {C['text_mid']};
    font-size: 23px;
    font-weight: 500;
    spacing: 10px;
}}
QCheckBox:hover {{
    color: {C['text_hi']};
}}
QCheckBox::indicator {{
    width: 20px;
    height: 20px;
    border-radius: 6px;
    border: 1px solid {C['border_lit']};
    background-color: {C['bg_input']};
}}
QCheckBox::indicator:hover {{
    border: 1px solid {C['gold_dim']};
}}
QCheckBox::indicator:checked {{
    background-color: {C['gold_mid']};
    border: 1px solid {C['gold_bright']};
    image: none;
}}

/* ── Status Bar ──────────────────────────────────────── */
QStatusBar {{
    background-color: {C['bg_panel']};
    color: {C['text_lo']};
    font-size: 23px;
    border-top: 1px solid {C['border_lit']};
    padding: 0px 16px;
    letter-spacing: 1px;
}}

/* ── QMessageBox / Dialog ────────────────────────────── */
QMessageBox {{
    background-color: {C['bg_surface']};
    color: {C['text_hi']};
}}
QMessageBox QPushButton {{
    background-color: {C['bg_card']};
    color: {C['text_hi']};
    border: 1px solid {C['border_lit']};
    padding: 8px 22px;
    border-radius: 6px;
    font-size: 23px;
}}
QMessageBox QPushButton:hover {{
    background-color: {C['bg_hover']};
    border: 1px solid {C['gold_dim']};
    color: {C['gold_bright']};
}}

/* ── ScrollArea ──────────────────────────────────────── */
QScrollArea {{
    background-color: transparent;
    border: none;
}}
QScrollBar:vertical {{
    background: {C['bg_surface']};
    width: 6px;
    border-radius: 3px;
}}
QScrollBar::handle:vertical {{
    background: {C['border_lit']};
    border-radius: 3px;
    min-height: 20px;
}}
QScrollBar::handle:vertical:hover {{
    background: {C['gold_dim']};
}}
QScrollBar::add-line:vertical,
QScrollBar::sub-line:vertical {{
    height: 0px;
}}
"""

LOGIN_STYLE = f"""
QDialog {{
    background-color: {C['bg_void']};
}}
QFrame#loginLeft {{
    background-color: {C['bg_panel']};
    border-right: 1px solid {C['border_gld']};
}}
QLabel#loginBrand {{
    color: {C['gold_bright']};
    font-size: 52px;
    font-weight: 900;
    letter-spacing: 2px;
}}
QLabel#loginBrandSub {{
    color: {C['text_mid']};
    font-size: 15px;
    letter-spacing: 10px;
    font-weight: 400;
}}
QLabel#loginTagline {{
    color: {C['text_lo']};
    font-size: 14px;
    letter-spacing: 2px;
}}
QFrame#loginRight {{
    background-color: {C['bg_void']};
}}
QLabel#loginTop {{
    color: {C['gold_mid']};
    font-size: 12px;
    letter-spacing: 8px;
    font-weight: 700;
}}
QLabel#loginTitle {{
    color: {C['text_hi']};
    font-size: 44px;
    font-weight: 700;
}}
QLabel#loginDesc {{
    color: {C['text_mid']};
    font-size: 17px;
}}
QLabel#fieldLabel {{
    color: {C['text_mid']};
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 4px;
}}
QLabel#errorLabel {{
    color: {C['danger']};
    font-size: 14px;
    background-color: {C['rose_dim']};
    border: 1px solid rgba(255,68,102,0.3);
    border-radius: 8px;
    padding: 10px 16px;
}}
QLineEdit {{
    background-color: {C['bg_input']};
    border: 1px solid {C['border_lit']};
    padding: 18px 22px;
    border-radius: 10px;
    color: {C['text_hi']};
    font-size: 18px;
}}
QLineEdit:focus {{
    border: 1px solid {C['gold_mid']};
    background-color: {C['bg_hover']};
}}
QPushButton#btnLogin {{
    background: qlineargradient(x1:0,y1:0,x2:1,y2:0,
        stop:0 {C['gold_mid']}, stop:1 {C['gold_bright']});
    color: {C['bg_void']};
    border: none;
    padding: 20px;
    border-radius: 10px;
    font-weight: 700;
    font-size: 17px;
    letter-spacing: 4px;
}}
QPushButton#btnLogin:hover {{
    background: qlineargradient(x1:0,y1:0,x2:1,y2:0,
        stop:0 {C['gold_bright']}, stop:1 #FFD888);
}}
QPushButton#btnLogin:pressed {{
    background: {C['gold_mid']};
}}
"""


# ═══════════════════════════════════════════════════════════════════
#   ÖZEL WİDGET — Dekoratif çizgi / ayraç
# ═══════════════════════════════════════════════════════════════════
class GoldDivider(QFrame):
    """Sola altın nokta + soluk çizgi şeklinde ayraç"""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setFixedHeight(14)
        self.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)

    def paintEvent(self, event):
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        dot_x = 16
        cy = self.height() // 2
        # Nokta
        p.setPen(Qt.NoPen)
        p.setBrush(QColor(C['gold_mid']))
        p.drawEllipse(dot_x - 3, cy - 3, 6, 6)
        # Çizgi (gradient fade)
        g = QLinearGradient(dot_x + 8, cy, self.width() - 16, cy)
        g.setColorAt(0, QColor(C['border_gld']))
        g.setColorAt(1, QColor(0, 0, 0, 0))
        p.setPen(QPen(QBrush(g), 1))
        p.drawLine(dot_x + 8, cy, self.width() - 16, cy)
        p.end()


# ═══════════════════════════════════════════════════════════════════
#   ÖZEL WİDGET — İlerleme çubuğu (mini stat)
# ═══════════════════════════════════════════════════════════════════
class MiniProgress(QWidget):
    """Gitar/Vokal/Mix aşamaları için görsel stat kartı"""
    def __init__(self, label, color="#C9A030", parent=None):
        super().__init__(parent)
        self._label = label
        self._color = QColor(color)
        self._active = False
        self.setFixedSize(175, 92)
        self.setCursor(Qt.PointingHandCursor)

    def setActive(self, val: bool):
        self._active = val
        self.update()

    def isActive(self):
        return self._active

    def mousePressEvent(self, ev):
        self._active = not self._active
        self.update()

    def paintEvent(self, ev):
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        r = self.rect().adjusted(1, 1, -1, -1)

        # Arka plan
        bg = QColor(C['bg_input']) if not self._active else QColor(C['gold_ghost'])
        p.setBrush(QBrush(bg))
        border_c = self._color if self._active else QColor(C['border_lit'])
        p.setPen(QPen(border_c, 1))
        p.drawRoundedRect(r, 10, 10)

        # İkon (checkmark veya boş daire)
        icon_x, icon_y, icon_r = r.right() - 28, r.top() + 12, 9
        p.setPen(Qt.NoPen)
        if self._active:
            p.setBrush(self._color)
            p.drawEllipse(icon_x - icon_r, icon_y - icon_r, icon_r * 2, icon_r * 2)
            # ✓ çiz
            p.setPen(QPen(QColor(C['bg_void']), 2, Qt.SolidLine, Qt.RoundCap, Qt.RoundJoin))
            p.drawLine(icon_x - 5, icon_y, icon_x - 1, icon_y + 4)
            p.drawLine(icon_x - 1, icon_y + 4, icon_x + 5, icon_y - 4)
        else:
            p.setBrush(Qt.NoBrush)
            p.setPen(QPen(QColor(C['border_lit']), 1))
            p.drawEllipse(icon_x - icon_r, icon_y - icon_r, icon_r * 2, icon_r * 2)

        # Label
        text_c = self._color if self._active else QColor(C['text_mid'])
        p.setPen(text_c)
        fnt = QFont("Segoe UI", 14, QFont.Bold if self._active else QFont.Normal)
        p.setFont(fnt)
        p.drawText(QRect(r.left() + 12, r.bottom() - 28, r.width() - 24, 22),
                   Qt.AlignLeft | Qt.AlignVCenter, self._label)

        # Alt ince çizgi (aktifse)
        if self._active:
            p.setPen(Qt.NoPen)
            p.setBrush(self._color)
            p.drawRoundedRect(r.left() + 12, r.bottom() - 6, r.width() - 24, 3, 2, 2)
        p.end()


# ═══════════════════════════════════════════════════════════════════
#   ÖZEL WİDGET — Sol panel dekoratif arka plan çizgiler
# ═══════════════════════════════════════════════════════════════════
class LoginLeftPanel(QFrame):
    """Animasyonlu dekoratif sol panel"""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("loginLeft")
        self._tick = 0
        self._timer = QTimer(self)
        self._timer.timeout.connect(self._animate)
        self._timer.start(40)

    def _animate(self):
        self._tick = (self._tick + 1) % 360
        self.update()

    def paintEvent(self, ev):
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        w, h = self.width(), self.height()

        # Derin arka plan
        p.fillRect(self.rect(), QColor(C['bg_panel']))

        # Yavaş dönen radyal ışık
        cx, cy = w // 2, h // 2
        rg = QRadialGradient(cx + math.cos(math.radians(self._tick)) * 60,
                              cy + math.sin(math.radians(self._tick * 0.7)) * 80,
                              max(w, h) * 0.75)
        rg.setColorAt(0,   QColor(C['gold_ghost']))
        rg.setColorAt(0.4, QColor(8, 8, 22, 180))
        rg.setColorAt(1,   QColor(C['bg_panel']))
        p.setBrush(QBrush(rg))
        p.setPen(Qt.NoPen)
        p.drawRect(self.rect())

        # Yatay ince çizgiler (grid doku)
        lc = QColor(C['border_gld'])
        lc.setAlpha(18)
        p.setPen(QPen(lc, 1))
        for y in range(0, h, 32):
            p.drawLine(0, y, w, y)
        lc2 = QColor(C['border_lit'])
        lc2.setAlpha(12)
        p.setPen(QPen(lc2, 1))
        for x in range(0, w, 32):
            p.drawLine(x, 0, x, h)

        # Merkez büyük altın daire (soluk)
        t = self._tick
        r1 = int(w * 0.55 + math.sin(math.radians(t * 0.4)) * 20)
        ring_c = QColor(C['gold_dim'])
        ring_c.setAlpha(25)
        p.setPen(QPen(ring_c, 1))
        p.setBrush(Qt.NoBrush)
        p.drawEllipse(cx - r1//2, cy - r1//2, r1, r1)

        r2 = int(w * 0.35 + math.cos(math.radians(t * 0.3)) * 15)
        ring_c2 = QColor(C['gold_mid'])
        ring_c2.setAlpha(15)
        p.setPen(QPen(ring_c2, 1))
        p.drawEllipse(cx - r2//2, cy - r2//2, r2, r2)

        # Nokta saçılması (küçük altın noktalar)
        import random
        rng = random.Random(42)
        p.setPen(Qt.NoPen)
        for _ in range(18):
            dx = rng.randint(20, w - 20)
            dy = rng.randint(20, h - 20)
            phase = rng.random() * 360
            alpha = int(30 + 25 * math.sin(math.radians(t * 2 + phase)))
            dot_c = QColor(C['gold_mid'])
            dot_c.setAlpha(alpha)
            p.setBrush(dot_c)
            p.drawEllipse(dx - 2, dy - 2, 4, 4)

        p.end()


# ═══════════════════════════════════════════════════════════════════
#   GİRİŞ EKRANI — Tam ekran, sol dekoratif / sağ form
# ═══════════════════════════════════════════════════════════════════
class LoginEkran(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Stüdyo Asistanı — Giriş")
        self.setWindowState(Qt.WindowMaximized)
        self.setMinimumSize(1100, 700)
        self.setStyleSheet(LOGIN_STYLE)
        self._build_ui()

    def _shadow(self, w, r=24, y=8, a=100):
        sh = QGraphicsDropShadowEffect(self)
        sh.setBlurRadius(r)
        sh.setColor(QColor(0, 0, 0, a))
        sh.setOffset(0, y)
        w.setGraphicsEffect(sh)

    def _build_ui(self):
        root = QHBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(0)

        # ── SOL DEKORATIF PANEL ─────────────────────────────
        self.left_panel = LoginLeftPanel()
        self.left_panel.setMinimumWidth(400)

        # Sol içerik (üzerine bindirilmiş)
        left_overlay = QVBoxLayout(self.left_panel)
        left_overlay.setContentsMargins(70, 80, 60, 80)
        left_overlay.setSpacing(0)

        left_overlay.addStretch(1)

        glyph = QLabel("♩")
        glyph.setStyleSheet(f"color: {C['gold_bright']}; font-size: 56px; font-weight: 900; background: transparent;")
        glyph.setAlignment(Qt.AlignLeft)
        left_overlay.addWidget(glyph)
        left_overlay.addSpacing(8)

        brand_title = QLabel("STÜDYO")
        brand_title.setStyleSheet(f"color: {C['text_hi']}; font-size: 52px; font-weight: 800; letter-spacing: 6px; background: transparent;")
        brand_title.setAlignment(Qt.AlignLeft)
        left_overlay.addWidget(brand_title)

        brand_sub = QLabel("ASİSTANI")
        brand_sub.setStyleSheet(f"color: {C['gold_mid']}; font-size: 18px; letter-spacing: 14px; font-weight: 500; background: transparent;")
        brand_sub.setAlignment(Qt.AlignLeft)
        left_overlay.addWidget(brand_sub)
        left_overlay.addSpacing(48)

        # İnce ayraç çizgisi
        sep = QFrame()
        sep.setFixedHeight(1)
        sep.setStyleSheet(f"background-color: {C['border_gld']}; margin-right: 80px;")
        left_overlay.addWidget(sep)
        left_overlay.addSpacing(36)

        # Özellikler listesi
        features = [
            ("♩", "Repertuar & Şarkı Takibi"),
            ("≡", "Söz ve Akor Editörü"),
            ("●", "Kayıt Seans Günlüğü"),
            ("◈", "Fikir Havuzu"),
            ("⚙", "Plugin & Ekipman Kütüphanesi"),
            ("⬇", "PDF Dışa Aktarma"),
        ]
        for icon, text in features:
            row_w = QWidget()
            row_w.setStyleSheet("background: transparent;")
            row_l = QHBoxLayout(row_w)
            row_l.setContentsMargins(0, 0, 0, 0)
            row_l.setSpacing(16)
            ico_lbl = QLabel(icon)
            ico_lbl.setStyleSheet(f"color: {C['gold_mid']}; font-size: 17px; background: transparent; min-width: 22px;")
            ico_lbl.setAlignment(Qt.AlignCenter)
            txt_lbl = QLabel(text)
            txt_lbl.setStyleSheet(f"color: {C['text_hi']}; font-size: 17px; font-weight: 500; background: transparent;")
            row_l.addWidget(ico_lbl)
            row_l.addWidget(txt_lbl)
            row_l.addStretch()
            left_overlay.addWidget(row_w)
            left_overlay.addSpacing(12)

        left_overlay.addStretch(2)

        copy_lbl = QLabel("© Stüdyo Asistanı")
        copy_lbl.setStyleSheet(f"color: {C['text_lo']}; font-size: 13px; background: transparent;")
        copy_lbl.setAlignment(Qt.AlignLeft)
        left_overlay.addWidget(copy_lbl)

        # ── SAĞ FORM PANEL ──────────────────────────────────
        right = QFrame()
        right.setObjectName("loginRight")
        right_l = QVBoxLayout(right)
        right_l.setContentsMargins(0, 0, 0, 0)
        right_l.setAlignment(Qt.AlignCenter)

        # Form container (sabit genişlik, dikeyde ortalı)
        form_w = QWidget()
        form_w.setFixedWidth(520)
        form_l = QVBoxLayout(form_w)
        form_l.setContentsMargins(0, 0, 0, 0)
        form_l.setSpacing(0)

        top_lbl = QLabel("HOŞ GELDİNİZ")
        top_lbl.setObjectName("loginTop")
        top_lbl.setAlignment(Qt.AlignLeft)
        form_l.addWidget(top_lbl)
        form_l.addSpacing(16)

        title_lbl = QLabel("Giriş Yapın")
        title_lbl.setObjectName("loginTitle")
        title_lbl.setAlignment(Qt.AlignLeft)
        form_l.addWidget(title_lbl)
        form_l.addSpacing(10)

        desc_lbl = QLabel("Devam etmek için bilgilerinizi girin")
        desc_lbl.setObjectName("loginDesc")
        form_l.addWidget(desc_lbl)
        form_l.addSpacing(52)

        # Hata mesajı
        self.lbl_hata = QLabel("")
        self.lbl_hata.setObjectName("errorLabel")
        self.lbl_hata.hide()
        form_l.addWidget(self.lbl_hata)
        form_l.addSpacing(4)

        # Kullanıcı adı
        lk = QLabel("KULLANICI ADI")
        lk.setObjectName("fieldLabel")
        form_l.addWidget(lk)
        form_l.addSpacing(10)
        self.input_k = QLineEdit()
        self.input_k.setPlaceholderText("Kullanıcı adınızı girin")
        form_l.addWidget(self.input_k)
        form_l.addSpacing(28)

        # Şifre
        ls = QLabel("ŞİFRE")
        ls.setObjectName("fieldLabel")
        form_l.addWidget(ls)
        form_l.addSpacing(10)
        self.input_s = QLineEdit()
        self.input_s.setPlaceholderText("Şifrenizi girin")
        self.input_s.setEchoMode(QLineEdit.Password)
        self.input_s.returnPressed.connect(self._giris)
        form_l.addWidget(self.input_s)
        form_l.addSpacing(44)

        btn = QPushButton("GİRİŞ YAP  →")
        btn.setObjectName("btnLogin")
        btn.clicked.connect(self._giris)
        form_l.addWidget(btn)

        right_l.addWidget(form_w, 0, Qt.AlignCenter)

        root.addWidget(self.left_panel, 55)
        root.addWidget(right, 45)

    def _giris(self):
        if self.input_k.text() == "admin" and self.input_s.text() == "1234":
            self.accept()
        else:
            self.lbl_hata.setText("  ✕  Kullanıcı adı veya şifre hatalı.")
            self.lbl_hata.show()
            self._shake(self.input_s)

    def _shake(self, widget):
        anim = QPropertyAnimation(widget, b"pos")
        anim.setDuration(320)
        orig = widget.pos()
        dx = 10
        anim.setKeyValueAt(0,    orig)
        anim.setKeyValueAt(0.15, QPoint(orig.x() + dx, orig.y()))
        anim.setKeyValueAt(0.35, QPoint(orig.x() - dx, orig.y()))
        anim.setKeyValueAt(0.55, QPoint(orig.x() + dx // 2, orig.y()))
        anim.setKeyValueAt(0.75, QPoint(orig.x() - dx // 2, orig.y()))
        anim.setKeyValueAt(1,    orig)
        anim.setEasingCurve(QEasingCurve.OutElastic)
        anim.start()
        self._shake_anim = anim


# ═══════════════════════════════════════════════════════════════════
#   ANA UYGULAMA
# ═══════════════════════════════════════════════════════════════════
class RepertuarApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Stüdyo & Repertuar Asistanı")
        self.resize(1480, 920)
        self.setMinimumSize(1200, 780)
        self.secilen_ses_dosyasi = ""
        self._menu_btns = []
        self._sidebar_expanded = True
        self._EXPANDED_W = 350
        self._COLLAPSED_W = 86

        self.veritabani_olustur()
        self.arayuz_olustur()
        self.setStyleSheet(MASTER_STYLE)
        self.verileri_yukle()
        self._set_active_btn(0)

    # ── Gölge yardımcı ──────────────────────────────────────────
    def _shadow(self, w, r=20, y=6, a=70):
        sh = QGraphicsDropShadowEffect(self)
        sh.setBlurRadius(r)
        sh.setColor(QColor(0, 0, 0, a))
        sh.setOffset(0, y)
        w.setGraphicsEffect(sh)

    # ── Veritabanı ───────────────────────────────────────────────
    def veritabani_olustur(self):
        self.conn = sqlite3.connect("repertuar.db")
        self.cursor = self.conn.cursor()
        self.cursor.execute('''CREATE TABLE IF NOT EXISTS sarkilar (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            sarki_adi TEXT, sanatci TEXT, durum TEXT)''')
        self.conn.commit()
        for col in ["soz_ve_akor TEXT",
                    "gitar_kayit INTEGER DEFAULT 0",
                    "vokal_kayit INTEGER DEFAULT 0",
                    "mix_master INTEGER DEFAULT 0",
                    "kayit_notlari TEXT"]:
            try:
                self.cursor.execute(f"ALTER TABLE sarkilar ADD COLUMN {col}")
                self.conn.commit()
            except sqlite3.OperationalError:
                pass
        self.cursor.execute('''CREATE TABLE IF NOT EXISTS fikirler (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            baslik TEXT, detay TEXT, dosya_yolu TEXT)''')
        self.cursor.execute('''CREATE TABLE IF NOT EXISTS ekipmanlar (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            cihaz_plugin TEXT, parametreler TEXT)''')
        self.conn.commit()

    # ── Arayüz ──────────────────────────────────────────────────
    def arayuz_olustur(self):
        merkez = QWidget()
        self.setCentralWidget(merkez)
        root = QHBoxLayout(merkez)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(0)

        # ══ SOL PANEL ════════════════════════════════════════════
        self.sol = QFrame()
        self.sol.setObjectName("solPanel")
        self.sol.setFixedWidth(self._EXPANDED_W)
        sol_l = QVBoxLayout(self.sol)
        sol_l.setContentsMargins(0, 0, 0, 0)
        sol_l.setSpacing(0)

        # Logo bölgesi
        logo_w = QWidget()
        logo_w.setFixedHeight(108)
        logo_l = QHBoxLayout(logo_w)
        logo_l.setContentsMargins(20, 0, 14, 0)
        logo_l.setSpacing(12)

        glyph = QLabel("♩")
        glyph.setObjectName("logoGlyph")
        glyph.setFixedWidth(36)

        logo_text_col = QVBoxLayout()
        logo_text_col.setSpacing(1)
        self.lbl_logo_title = QLabel("STÜDYO")
        self.lbl_logo_title.setObjectName("logoTitle")
        self.lbl_logo_sub = QLabel("ASİSTANI")
        self.lbl_logo_sub.setObjectName("logoSub")
        logo_text_col.addWidget(self.lbl_logo_title)
        logo_text_col.addWidget(self.lbl_logo_sub)

        self.btn_toggle = QPushButton("◀")
        self.btn_toggle.setObjectName("btnToggle")
        self.btn_toggle.setFixedSize(36, 36)
        self.btn_toggle.clicked.connect(self.toggle_sidebar)

        logo_l.addWidget(glyph)
        logo_l.addLayout(logo_text_col)
        logo_l.addStretch()
        logo_l.addWidget(self.btn_toggle)
        sol_l.addWidget(logo_w)

        sol_l.addSpacing(6)

        sol_l.addWidget(GoldDivider())
        sol_l.addSpacing(16)

        self.nav_hdr = QLabel("NAVİGASYON")
        self.nav_hdr.setObjectName("navHeader")
        sol_l.addWidget(self.nav_hdr)
        sol_l.addSpacing(6)

        self._nav_items = [
            ("♩", "  ♩    Ana Repertuar",    0),
            ("≡", "  ≡    Söz ve Akorlar",   1),
            ("●", "  ●    Kayıt Günlüğü",    2),
            ("◈", "  ◈    Fikir Havuzu",      3),
            ("⚙", "  ⚙    Plugin & Ekipman", 4),
        ]
        self._menu_btns = []
        for icon_text, lbl, idx in self._nav_items:
            btn = QPushButton(lbl)
            btn.setObjectName("menuBtn")
            btn.clicked.connect(lambda chk, i=idx: self._goto(i))
            sol_l.addWidget(btn)
            self._menu_btns.append(btn)

        sol_l.addStretch()
        sol_l.addWidget(GoldDivider())

        self.btn_cikis = QPushButton("  ⏻    Çıkış")
        self.btn_cikis.setObjectName("btnExit")
        self.btn_cikis.clicked.connect(self.close)
        sol_l.addWidget(self.btn_cikis)
        sol_l.addSpacing(10)

        # ══ SAĞ PANEL ════════════════════════════════════════════
        self.sayfalar = QStackedWidget()
        self.sayfalar.setObjectName("sagPanel")
        self.sayfalar.addWidget(self._sayfa_repertuar())
        self.sayfalar.addWidget(self._sayfa_akor())
        self.sayfalar.addWidget(self._sayfa_kayit())
        self.sayfalar.addWidget(self._sayfa_fikir())
        self.sayfalar.addWidget(self._sayfa_ekipman())

        root.addWidget(self.sol)
        root.addWidget(self.sayfalar, 1)

        # Status Bar
        self.status_bar = QStatusBar()
        self.setStatusBar(self.status_bar)
        self.status_bar.showMessage("  Hazır    ·    repertuar.db")

        # Sidebar animasyon
        self._anim = QPropertyAnimation(self.sol, b"minimumWidth")
        self._anim.setDuration(240)
        self._anim.setEasingCurve(QEasingCurve.InOutCubic)
        self._anim2 = QPropertyAnimation(self.sol, b"maximumWidth")
        self._anim2.setDuration(240)
        self._anim2.setEasingCurve(QEasingCurve.InOutCubic)

    # ── Sidebar toggle ───────────────────────────────────────────
    def toggle_sidebar(self):
        if self._sidebar_expanded:
            start, end = self._EXPANDED_W, self._COLLAPSED_W
            self._sidebar_expanded = False
            self.btn_toggle.setText("▶")
            self.nav_hdr.hide()
            self.lbl_logo_title.hide()
            self.lbl_logo_sub.hide()
            pass  # badge removed
            for i, btn in enumerate(self._menu_btns):
                btn.setText(f"  {self._nav_items[i][0]} ")
                btn.setToolTip(self._nav_items[i][1].strip())
            self.btn_cikis.setText("  ⏻ ")
            self.btn_cikis.setToolTip("Çıkış")
        else:
            start, end = self._COLLAPSED_W, self._EXPANDED_W
            self._sidebar_expanded = True
            self.btn_toggle.setText("◀")
            self.nav_hdr.show()
            self.lbl_logo_title.show()
            self.lbl_logo_sub.show()
            pass  # badge removed
            for i, btn in enumerate(self._menu_btns):
                btn.setText(self._nav_items[i][1])
                btn.setToolTip("")
            self.btn_cikis.setText("  ⏻    Çıkış")
            self.btn_cikis.setToolTip("")

        self._anim.setStartValue(start);  self._anim.setEndValue(end)
        self._anim2.setStartValue(start); self._anim2.setEndValue(end)
        self._anim.start(); self._anim2.start()

    def _goto(self, idx):
        self.sayfalar.setCurrentIndex(idx)
        self._set_active_btn(idx)

    def _set_active_btn(self, active_idx):
        for i, btn in enumerate(self._menu_btns):
            obj = "menuBtnActive" if i == active_idx else "menuBtn"
            btn.setObjectName(obj)
            self.style().unpolish(btn)
            self.style().polish(btn)

    # ── Sayfa başlığı yardımcısı ─────────────────────────────────
    def _page_header(self, title, subtitle=""):
        w = QFrame()
        w.setObjectName("pageHeader")
        w.setFixedHeight(100)
        l = QHBoxLayout(w)
        l.setContentsMargins(32, 0, 32, 0)
        inner = QVBoxLayout()
        inner.setSpacing(3)
        t = QLabel(title)
        t.setObjectName("pageTitle")
        inner.addWidget(t)
        if subtitle:
            s = QLabel(subtitle)
            s.setObjectName("pageSubtitle")
            inner.addWidget(s)
        l.addLayout(inner)
        l.addStretch()
        return w

    def _card_lbl(self, txt):
        l = QLabel(txt.upper())
        l.setObjectName("cardTitle")
        return l

    def _field_lbl(self, txt):
        l = QLabel(txt.upper())
        l.setObjectName("fieldLabel")
        return l

    # ── Ortak tablo ayarı ────────────────────────────────────────
    def _setup_table(self, tbl):
        tbl.verticalHeader().setVisible(False)
        tbl.setShowGrid(False)
        tbl.setAlternatingRowColors(True)
        tbl.setSelectionBehavior(QAbstractItemView.SelectRows)
        tbl.setEditTriggers(QAbstractItemView.NoEditTriggers)
        tbl.setFocusPolicy(Qt.NoFocus)
        tbl.verticalHeader().setDefaultSectionSize(70)
        tbl.setFrameShape(QFrame.NoFrame)
        self._shadow(tbl, r=16, a=50)

    # ════════════════════════════════════════════════════════════
    #   SAYFA 1 — ANA REPERTUAR
    # ════════════════════════════════════════════════════════════
    def _sayfa_repertuar(self):
        page = QWidget()
        vl = QVBoxLayout(page)
        vl.setContentsMargins(0, 0, 0, 0)
        vl.setSpacing(0)
        vl.addWidget(self._page_header("Ana Repertuar", "TÜM ŞARKILAR"))

        body = QWidget()
        hl = QHBoxLayout(body)
        hl.setContentsMargins(28, 24, 28, 24)
        hl.setSpacing(22)

        # ─── Form kartı ───────────────────────────────────────
        card = QFrame()
        card.setObjectName("cardGold")
        self._shadow(card, r=28, a=80)
        card.setFixedWidth(410)
        cl = QVBoxLayout(card)
        cl.setContentsMargins(26, 26, 26, 26)
        cl.setSpacing(12)
        cl.addWidget(self._card_lbl("Yeni Şarkı Ekle"))
        cl.addWidget(GoldDivider())
        cl.addSpacing(4)

        cl.addWidget(self._field_lbl("Şarkı Adı"))
        self.input_sarki = QLineEdit()
        self.input_sarki.setPlaceholderText("Şarkı adını girin...")
        cl.addWidget(self.input_sarki)

        cl.addWidget(self._field_lbl("Sanatçı"))
        self.input_sanatci = QLineEdit()
        self.input_sanatci.setPlaceholderText("Sanatçı adı...")
        cl.addWidget(self.input_sanatci)

        cl.addWidget(self._field_lbl("Durum"))
        self.combo_durum = QComboBox()
        self.combo_durum.addItems([
            "KAYITA HAZIR", "SÖZLER YAZILDI",
            "VOKAL KAYDI YAPILDI", "GİTAR KAYDI YAPILDI"
        ])
        cl.addWidget(self.combo_durum)

        cl.addSpacing(6)
        btn_ekle = QPushButton("+ Şarkı Ekle")
        btn_ekle.setObjectName("btnPrimary")
        btn_ekle.clicked.connect(self.sarki_ekle)
        cl.addWidget(btn_ekle)

        cl.addStretch()

        btn_sil = QPushButton("Seçili Şarkıyı Sil")
        btn_sil.setObjectName("btnDanger")
        btn_sil.clicked.connect(self.sarki_sil)
        cl.addWidget(btn_sil)

        # ─── Tablo ────────────────────────────────────────────
        self.tablo = QTableWidget()
        self.tablo.setColumnCount(4)
        self.tablo.setHorizontalHeaderLabels(["ID", "Şarkı Adı", "Sanatçı", "Durum"])
        self.tablo.horizontalHeader().setSectionResizeMode(1, QHeaderView.Stretch)
        self.tablo.horizontalHeader().setSectionResizeMode(2, QHeaderView.Stretch)
        self.tablo.horizontalHeader().setSectionResizeMode(3, QHeaderView.ResizeToContents)
        self.tablo.hideColumn(0)
        self._setup_table(self.tablo)
        self.tablo.cellDoubleClicked.connect(self.tablodan_sozlere_git)

        hl.addWidget(card)
        hl.addWidget(self.tablo, 1)
        vl.addWidget(body, 1)
        return page

    # ════════════════════════════════════════════════════════════
    #   SAYFA 2 — SÖZ VE AKORLAR
    # ════════════════════════════════════════════════════════════
    def _sayfa_akor(self):
        page = QWidget()
        vl = QVBoxLayout(page)
        vl.setContentsMargins(0, 0, 0, 0)
        vl.setSpacing(0)
        vl.addWidget(self._page_header("Söz ve Akorlar", "NOTASYON EDİTÖRÜ"))

        body = QWidget()
        bl = QVBoxLayout(body)
        bl.setContentsMargins(28, 24, 28, 24)
        bl.setSpacing(14)

        sel_row = QHBoxLayout()
        sel_row.setSpacing(12)
        sel_row.addWidget(self._field_lbl("Şarkı"))
        self.combo_akor_secim = QComboBox()
        self.combo_akor_secim.setMinimumWidth(360)
        self.combo_akor_secim.currentIndexChanged.connect(self.secili_akor_getir)
        sel_row.addWidget(self.combo_akor_secim)
        sel_row.addStretch()

        btn_k = QPushButton("  ✓  Kaydet")
        btn_k.setObjectName("btnSecondary")
        btn_k.clicked.connect(self.akor_kaydet)
        sel_row.addWidget(btn_k)

        btn_pdf_soz = QPushButton("  ⬇  PDF Aktar")
        btn_pdf_soz.setObjectName("btnGhost")
        btn_pdf_soz.clicked.connect(self.pdf_sozler_aktar)
        sel_row.addWidget(btn_pdf_soz)
        bl.addLayout(sel_row)

        self.text_akor = QTextEdit()
        self.text_akor.setPlaceholderText(
            "Am       G        F        E\n"
            "Akorları ve sözleri buraya yazın...\n\n"
            "Verse 1:\n..."
        )
        self._shadow(self.text_akor, r=14, a=40)
        bl.addWidget(self.text_akor, 1)
        vl.addWidget(body, 1)
        return page

    # ════════════════════════════════════════════════════════════
    #   SAYFA 3 — KAYIT GÜNLÜĞÜ
    # ════════════════════════════════════════════════════════════
    def _sayfa_kayit(self):
        page = QWidget()
        vl = QVBoxLayout(page)
        vl.setContentsMargins(0, 0, 0, 0)
        vl.setSpacing(0)
        vl.addWidget(self._page_header("Kayıt Günlüğü", "STÜDYO SEANS TAKİBİ"))

        body = QWidget()
        bl = QVBoxLayout(body)
        bl.setContentsMargins(28, 24, 28, 24)
        bl.setSpacing(16)

        sel_row = QHBoxLayout()
        sel_row.setSpacing(12)
        sel_row.addWidget(self._field_lbl("Şarkı"))
        self.combo_kayit_secim = QComboBox()
        self.combo_kayit_secim.setMinimumWidth(360)
        self.combo_kayit_secim.currentIndexChanged.connect(self.secili_kayit_getir)
        sel_row.addWidget(self.combo_kayit_secim)
        sel_row.addStretch()
        bl.addLayout(sel_row)

        # Aşama kartı — MiniProgress ile
        asama_card = QFrame()
        asama_card.setObjectName("card")
        self._shadow(asama_card, r=18, a=60)
        asama_l = QVBoxLayout(asama_card)
        asama_l.setContentsMargins(24, 18, 24, 18)
        asama_l.setSpacing(12)
        asama_l.addWidget(self._card_lbl("Kayıt Aşamaları"))
        asama_l.addWidget(GoldDivider())

        chk_row = QHBoxLayout()
        chk_row.setSpacing(12)
        self.mini_gitar = MiniProgress("Gitar Kaydı",  C['gold_bright'])
        self.mini_vokal = MiniProgress("Vokal Kaydı",  C['teal'])
        self.mini_mix   = MiniProgress("Mix & Master", C['purple'])
        for m in [self.mini_gitar, self.mini_vokal, self.mini_mix]:
            chk_row.addWidget(m)
        chk_row.addStretch()
        asama_l.addLayout(chk_row)
        bl.addWidget(asama_card)

        bl.addWidget(self._field_lbl("Stüdyo Notları"))
        self.text_kayit_notlari = QTextEdit()
        self.text_kayit_notlari.setPlaceholderText(
            "Seans notları, teknik detaylar, geri bildirimler..."
        )
        self._shadow(self.text_kayit_notlari, r=14, a=40)
        bl.addWidget(self.text_kayit_notlari, 1)

        btn_row = QHBoxLayout()
        btn_row.addStretch()
        btn_pdf_kayit = QPushButton("  ⬇  PDF Aktar")
        btn_pdf_kayit.setObjectName("btnGhost")
        btn_pdf_kayit.clicked.connect(self.pdf_kayit_aktar)
        btn_row.addWidget(btn_pdf_kayit)

        btn_g = QPushButton("  ✓  Günlüğü Güncelle")
        btn_g.setObjectName("btnSecondary")
        btn_g.clicked.connect(self.kayit_kaydet)
        btn_row.addWidget(btn_g)
        bl.addLayout(btn_row)

        vl.addWidget(body, 1)
        return page

    # ════════════════════════════════════════════════════════════
    #   SAYFA 4 — FİKİR HAVUZU
    # ════════════════════════════════════════════════════════════
    def _sayfa_fikir(self):
        page = QWidget()
        vl = QVBoxLayout(page)
        vl.setContentsMargins(0, 0, 0, 0)
        vl.setSpacing(0)
        vl.addWidget(self._page_header("Fikir Havuzu", "MÜZİKAL NOTLAR VE DEMO REFERANSLAR"))

        body = QWidget()
        hl = QHBoxLayout(body)
        hl.setContentsMargins(28, 24, 28, 24)
        hl.setSpacing(22)

        # Form kartı
        card = QFrame()
        card.setObjectName("cardGold")
        self._shadow(card, r=28, a=80)
        card.setFixedWidth(410)
        cl = QVBoxLayout(card)
        cl.setContentsMargins(26, 26, 26, 26)
        cl.setSpacing(12)
        cl.addWidget(self._card_lbl("Yeni Fikir"))
        cl.addWidget(GoldDivider())
        cl.addSpacing(4)

        cl.addWidget(self._field_lbl("Başlık"))
        self.input_fikir_baslik = QLineEdit()
        self.input_fikir_baslik.setPlaceholderText("Örn: Nakarat melodisi...")
        cl.addWidget(self.input_fikir_baslik)

        cl.addWidget(self._field_lbl("Notlar"))
        self.input_fikir_detay = QTextEdit()
        self.input_fikir_detay.setFixedHeight(150)
        self.input_fikir_detay.setPlaceholderText("Akor geçişleri, sözler, notlar...")
        cl.addWidget(self.input_fikir_detay)

        cl.addWidget(self._field_lbl("Referans Ses Dosyası"))
        dosya_row = QHBoxLayout()
        dosya_row.setSpacing(10)
        btn_d = QPushButton("Seç")
        btn_d.setObjectName("btnGhost")
        btn_d.setFixedWidth(80)
        btn_d.clicked.connect(self.ses_dosyasi_sec)
        self.lbl_dosya = QLabel("Dosya seçilmedi")
        self.lbl_dosya.setStyleSheet(f"color: {C['text_lo']}; font-size: 23px;")
        self.lbl_dosya.setWordWrap(True)
        dosya_row.addWidget(btn_d)
        dosya_row.addWidget(self.lbl_dosya, 1)
        cl.addLayout(dosya_row)

        cl.addSpacing(6)
        btn_at = QPushButton("+ Havuza Ekle")
        btn_at.setObjectName("btnPrimary")
        btn_at.clicked.connect(self.fikir_ekle)
        cl.addWidget(btn_at)
        cl.addStretch()

        btn_fsil = QPushButton("Seçili Fikri Sil")
        btn_fsil.setObjectName("btnDanger")
        btn_fsil.clicked.connect(self.fikir_sil)
        cl.addWidget(btn_fsil)

        # Tablo + oynat
        sag = QVBoxLayout()
        sag.setSpacing(10)
        self.tablo_fikir = QTableWidget()
        self.tablo_fikir.setColumnCount(4)
        self.tablo_fikir.setHorizontalHeaderLabels(["ID", "Başlık", "Detay / Notlar", "Dosya"])
        self.tablo_fikir.horizontalHeader().setSectionResizeMode(1, QHeaderView.ResizeToContents)
        self.tablo_fikir.horizontalHeader().setSectionResizeMode(2, QHeaderView.Stretch)
        self.tablo_fikir.hideColumn(0)
        self.tablo_fikir.hideColumn(3)
        self._setup_table(self.tablo_fikir)

        btn_oynat = QPushButton("▶   Seçili Fikrin Ses Dosyasını Oynat")
        btn_oynat.setObjectName("btnSecondary")
        btn_oynat.clicked.connect(self.ses_dosyasi_oynat)

        sag.addWidget(self.tablo_fikir, 1)
        sag.addWidget(btn_oynat)

        hl.addWidget(card)
        hl.addLayout(sag, 1)
        vl.addWidget(body, 1)
        return page

    # ════════════════════════════════════════════════════════════
    #   SAYFA 5 — EKİPMAN & PLUGİN
    # ════════════════════════════════════════════════════════════
    def _sayfa_ekipman(self):
        page = QWidget()
        vl = QVBoxLayout(page)
        vl.setContentsMargins(0, 0, 0, 0)
        vl.setSpacing(0)
        vl.addWidget(self._page_header("Plugin & Ekipman", "AYAR KÜTÜPHANESİ"))

        body = QWidget()
        hl = QHBoxLayout(body)
        hl.setContentsMargins(28, 24, 28, 24)
        hl.setSpacing(22)

        card = QFrame()
        card.setObjectName("cardGold")
        self._shadow(card, r=28, a=80)
        card.setFixedWidth(410)
        cl = QVBoxLayout(card)
        cl.setContentsMargins(26, 26, 26, 26)
        cl.setSpacing(12)
        cl.addWidget(self._card_lbl("Yeni Ayar Ekle"))
        cl.addWidget(GoldDivider())
        cl.addSpacing(4)

        cl.addWidget(self._field_lbl("Cihaz / Plugin Adı"))
        self.input_ekipman_ad = QLineEdit()
        self.input_ekipman_ad.setPlaceholderText("Örn: Relab Reverb, Scarlett 2i2")
        cl.addWidget(self.input_ekipman_ad)

        cl.addWidget(self._field_lbl("Parametreler / Notlar"))
        self.input_ekipman_param = QTextEdit()
        self.input_ekipman_param.setFixedHeight(160)
        self.input_ekipman_param.setPlaceholderText(
            "Örn:\nMix: %15   Decay: 2.4s\nPre-delay: 20ms\nInput gain: saat 11"
        )
        cl.addWidget(self.input_ekipman_param)

        cl.addSpacing(6)
        btn_e = QPushButton("+ Ayarı Kaydet")
        btn_e.setObjectName("btnPrimary")
        btn_e.clicked.connect(self.ekipman_ekle)
        cl.addWidget(btn_e)
        cl.addStretch()

        btn_es = QPushButton("Seçili Ayarı Sil")
        btn_es.setObjectName("btnDanger")
        btn_es.clicked.connect(self.ekipman_sil)
        cl.addWidget(btn_es)

        self.tablo_ekipman = QTableWidget()
        self.tablo_ekipman.setColumnCount(3)
        self.tablo_ekipman.setHorizontalHeaderLabels(["ID", "Cihaz / Plugin", "Ayarlar & Notlar"])
        self.tablo_ekipman.horizontalHeader().setSectionResizeMode(1, QHeaderView.ResizeToContents)
        self.tablo_ekipman.horizontalHeader().setSectionResizeMode(2, QHeaderView.Stretch)
        self.tablo_ekipman.hideColumn(0)
        self._setup_table(self.tablo_ekipman)

        hl.addWidget(card)
        hl.addWidget(self.tablo_ekipman, 1)
        vl.addWidget(body, 1)
        return page

    # ════════════════════════════════════════════════════════════
    #   VERİ YÜKLEMESİ
    # ════════════════════════════════════════════════════════════
    def verileri_yukle(self):
        # Mevcut seçili ID'leri sakla — reload sonrası aynı şarkıda kal
        prev_akor_id  = self.combo_akor_secim.currentData()
        prev_kayit_id = self.combo_kayit_secim.currentData()

        self.tablo.setRowCount(0)
        self.combo_akor_secim.blockSignals(True)
        self.combo_kayit_secim.blockSignals(True)
        self.combo_akor_secim.clear()
        self.combo_kayit_secim.clear()

        self.cursor.execute("SELECT id, sarki_adi, sanatci, durum FROM sarkilar")
        rows = self.cursor.fetchall()

        # Durum renk haritası
        durum_renk = {
            "KAYITA HAZIR":         C['text_mid'],
            "SÖZLER YAZILDI":       C['teal'],
            "VOKAL KAYDI YAPILDI":  C['purple'],
            "GİTAR KAYDI YAPILDI":  C['gold_bright'],
        }

        for i, row in enumerate(rows):
            self.tablo.insertRow(i)
            for j, val in enumerate(row):
                item = QTableWidgetItem(str(val))
                item.setTextAlignment(Qt.AlignVCenter | Qt.AlignLeft)
                if j == 3:
                    item.setForeground(QColor(durum_renk.get(str(val), C['text_mid'])))
                self.tablo.setItem(i, j, item)
            self.combo_akor_secim.addItem(f"{row[1]}  —  {row[2]}", row[0])
            self.combo_kayit_secim.addItem(f"{row[1]}  —  {row[2]}", row[0])

        # Önceki seçimi geri yükle (sinyal hâlâ bloklu — form YENİDEN YÜKLENMEYECEK)
        if prev_akor_id is not None:
            idx = self.combo_akor_secim.findData(prev_akor_id)
            if idx >= 0:
                self.combo_akor_secim.setCurrentIndex(idx)

        if prev_kayit_id is not None:
            idx = self.combo_kayit_secim.findData(prev_kayit_id)
            if idx >= 0:
                self.combo_kayit_secim.setCurrentIndex(idx)

        # Sinyalleri aç — artık index değişmediği için secili_*_getir TETIKLENMEZ
        self.combo_akor_secim.blockSignals(False)
        self.combo_kayit_secim.blockSignals(False)

        # İlk yüklemede (prev_id yoktu) formu doldur
        if prev_akor_id is None:
            self.secili_akor_getir()
        if prev_kayit_id is None:
            self.secili_kayit_getir()

        self.tablo_fikir.setRowCount(0)
        self.cursor.execute("SELECT id, baslik, detay, dosya_yolu FROM fikirler")
        for i, row in enumerate(self.cursor.fetchall()):
            self.tablo_fikir.insertRow(i)
            for j, val in enumerate(row):
                item = QTableWidgetItem(str(val if val else ""))
                item.setTextAlignment(Qt.AlignVCenter | Qt.AlignLeft)
                self.tablo_fikir.setItem(i, j, item)

        self.tablo_ekipman.setRowCount(0)
        self.cursor.execute("SELECT id, cihaz_plugin, parametreler FROM ekipmanlar")
        for i, row in enumerate(self.cursor.fetchall()):
            self.tablo_ekipman.insertRow(i)
            for j, val in enumerate(row):
                item = QTableWidgetItem(str(val))
                item.setTextAlignment(Qt.AlignVCenter | Qt.AlignLeft)
                self.tablo_ekipman.setItem(i, j, item)

        self.status_bar.showMessage(
            f"  {len(rows)} şarkı    ·    {self.tablo_fikir.rowCount()} fikir"
            f"    ·    {self.tablo_ekipman.rowCount()} ayar    ·    repertuar.db"
        )

    # ════════════════════════════════════════════════════════════
    #   ANA REPERTUAR
    # ════════════════════════════════════════════════════════════
    def sarki_ekle(self):
        ad = self.input_sarki.text().strip()
        sanatci = self.input_sanatci.text().strip()
        if not ad or not sanatci:
            QMessageBox.warning(self, "Eksik Bilgi", "Şarkı adı ve sanatçı boş bırakılamaz.")
            return
        self.cursor.execute(
            "INSERT INTO sarkilar (sarki_adi, sanatci, durum, soz_ve_akor) VALUES (?,?,?,?)",
            (ad, sanatci, self.combo_durum.currentText(), "")
        )
        self.conn.commit()
        self.input_sarki.clear()
        self.input_sanatci.clear()
        self.verileri_yukle()
        self.status_bar.showMessage(f"  ✓ '{ad}' eklendi.", 3000)

    def sarki_sil(self):
        row = self.tablo.currentRow()
        if row == -1:
            return
        s_id = self.tablo.item(row, 0).text()
        ad   = self.tablo.item(row, 1).text()
        if QMessageBox.question(self, "Onay", f"'{ad}' silinsin mi?",
                                QMessageBox.Yes | QMessageBox.No) == QMessageBox.Yes:
            self.cursor.execute("DELETE FROM sarkilar WHERE id=?", (s_id,))
            self.conn.commit()
            self.verileri_yukle()

    def tablodan_sozlere_git(self, row, col):
        s_id = int(self.tablo.item(row, 0).text())
        idx = self.combo_akor_secim.findData(s_id)
        if idx != -1:
            self.combo_akor_secim.setCurrentIndex(idx)
        self._goto(1)

    # ════════════════════════════════════════════════════════════
    #   SÖZ / AKOR
    # ════════════════════════════════════════════════════════════
    def secili_akor_getir(self):
        s_id = self.combo_akor_secim.currentData()
        if s_id:
            self.cursor.execute("SELECT soz_ve_akor FROM sarkilar WHERE id=?", (s_id,))
            r = self.cursor.fetchone()
            self.text_akor.setText(r[0] if r and r[0] else "")

    def akor_kaydet(self):
        s_id = self.combo_akor_secim.currentData()
        if not s_id:
            return
        self.cursor.execute("UPDATE sarkilar SET soz_ve_akor=? WHERE id=?",
                            (self.text_akor.toPlainText(), s_id))
        self.conn.commit()
        self.status_bar.showMessage("  ✓ Sözler ve akorlar kaydedildi.", 3000)

    # ════════════════════════════════════════════════════════════
    #   KAYIT GÜNLÜĞÜ
    # ════════════════════════════════════════════════════════════
    def secili_kayit_getir(self):
        s_id = self.combo_kayit_secim.currentData()
        if s_id:
            self.cursor.execute(
                "SELECT gitar_kayit, vokal_kayit, mix_master, kayit_notlari FROM sarkilar WHERE id=?",
                (s_id,)
            )
            r = self.cursor.fetchone()
            if r:
                self.mini_gitar.setActive(bool(r[0]))
                self.mini_vokal.setActive(bool(r[1]))
                self.mini_mix.setActive(bool(r[2]))
                self.text_kayit_notlari.setText(r[3] if r[3] else "")

    def kayit_kaydet(self):
        s_id = self.combo_kayit_secim.currentData()
        if not s_id:
            return
        self.cursor.execute(
            "UPDATE sarkilar SET gitar_kayit=?,vokal_kayit=?,mix_master=?,kayit_notlari=? WHERE id=?",
            (int(self.mini_gitar.isActive()), int(self.mini_vokal.isActive()),
             int(self.mini_mix.isActive()), self.text_kayit_notlari.toPlainText(), s_id)
        )
        self.conn.commit()
        self.status_bar.showMessage("  ✓ Kayıt günlüğü güncellendi.", 3000)

    # ════════════════════════════════════════════════════════════
    #   FİKİR HAVUZU
    # ════════════════════════════════════════════════════════════
    def ses_dosyasi_sec(self):
        yol, _ = QFileDialog.getOpenFileName(
            self, "Ses Dosyası Seç", "",
            "Ses Dosyaları (*.mp3 *.wav *.m4a *.ogg *.flac);;Tüm Dosyalar (*)"
        )
        if yol:
            self.secilen_ses_dosyasi = yol
            self.lbl_dosya.setText(yol.split("/")[-1])
            self.lbl_dosya.setStyleSheet(f"color: {C['gold_bright']}; font-size: 23px;")

    def fikir_ekle(self):
        baslik = self.input_fikir_baslik.text().strip()
        if not baslik:
            QMessageBox.warning(self, "Eksik Bilgi", "Başlık boş bırakılamaz.")
            return
        self.cursor.execute(
            "INSERT INTO fikirler (baslik, detay, dosya_yolu) VALUES (?,?,?)",
            (baslik, self.input_fikir_detay.toPlainText(), self.secilen_ses_dosyasi)
        )
        self.conn.commit()
        self.input_fikir_baslik.clear()
        self.input_fikir_detay.clear()
        self.secilen_ses_dosyasi = ""
        self.lbl_dosya.setText("Dosya seçilmedi")
        self.lbl_dosya.setStyleSheet(f"color: {C['text_lo']}; font-size: 23px;")
        self.verileri_yukle()

    def fikir_sil(self):
        row = self.tablo_fikir.currentRow()
        if row == -1:
            return
        f_id = self.tablo_fikir.item(row, 0).text()
        if QMessageBox.question(self, "Onay", "Bu fikir silinsin mi?",
                                QMessageBox.Yes | QMessageBox.No) == QMessageBox.Yes:
            self.cursor.execute("DELETE FROM fikirler WHERE id=?", (f_id,))
            self.conn.commit()
            self.verileri_yukle()

    def ses_dosyasi_oynat(self):
        row = self.tablo_fikir.currentRow()
        if row == -1:
            QMessageBox.warning(self, "Seçim Yok", "Oynatmak için bir fikir seçin.")
            return
        yol = self.tablo_fikir.item(row, 3).text()
        if yol and yol != "None":
            QDesktopServices.openUrl(QUrl.fromLocalFile(yol))
        else:
            QMessageBox.information(self, "Ses Yok", "Bu fikre ses dosyası eklenmemiş.")

    # ════════════════════════════════════════════════════════════
    #   EKİPMAN
    # ════════════════════════════════════════════════════════════
    def ekipman_ekle(self):
        ad = self.input_ekipman_ad.text().strip()
        if not ad:
            QMessageBox.warning(self, "Eksik Bilgi", "Cihaz veya plugin adı girin.")
            return
        self.cursor.execute(
            "INSERT INTO ekipmanlar (cihaz_plugin, parametreler) VALUES (?,?)",
            (ad, self.input_ekipman_param.toPlainText())
        )
        self.conn.commit()
        self.input_ekipman_ad.clear()
        self.input_ekipman_param.clear()
        self.verileri_yukle()


    # ════════════════════════════════════════════════════════════
    #   PDF DIŞA AKTARMA
    # ════════════════════════════════════════════════════════════
    def pdf_sozler_aktar(self):
        """Seçili şarkının söz & akorlarını PDF olarak kaydeder"""
        try:
            from reportlab.lib.pagesizes import A4
            from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
            from reportlab.lib.units import cm
            from reportlab.lib.colors import HexColor, black, white
            from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, HRFlowable
            from reportlab.lib.enums import TA_LEFT, TA_CENTER
        except ImportError:
            QMessageBox.critical(self, "Hata", "reportlab kütüphanesi bulunamadi.\npip install reportlab")
            return

        s_id = self.combo_akor_secim.currentData()
        if not s_id:
            QMessageBox.warning(self, "Seçim Yok", "Önce bir şarkı seçin.")
            return

        self.cursor.execute("SELECT sarki_adi, sanatci, soz_ve_akor FROM sarkilar WHERE id=?", (s_id,))
        row = self.cursor.fetchone()
        if not row:
            return

        sarki_adi, sanatci, sozler = row
        sozler = sozler or ""

        kayit_yolu, _ = QFileDialog.getSaveFileName(
            self, "PDF Kaydet", f"{sarki_adi} - Söz ve Akorlar.pdf",
            "PDF Dosyaları (*.pdf)"
        )
        if not kayit_yolu:
            return

        from reportlab.platypus import BaseDocTemplate, PageTemplate, Frame
        from reportlab.lib.colors import HexColor as HC
        
        # ── Font Ayarları (Windows & Türkçe Karakter Uyumu) ──────────────
        from reportlab.pdfbase import pdfmetrics
        from reportlab.pdfbase.ttfonts import TTFont
        from reportlab.pdfbase.pdfmetrics import registerFontFamily
        import platform
        import os

        # İşletim sistemine göre font dizinini ve dosyalarını belirle
        if platform.system() == "Windows":
            _FDIR = "C:/Windows/Fonts/"
            f_norm, f_bold = "arial.ttf", "arialbd.ttf"
            f_mono, f_monob = "consola.ttf", "consolab.ttf"
        else: # Linux/Mac için varsayılan
            _FDIR = "/usr/share/fonts/truetype/dejavu/"
            f_norm, f_bold = "DejaVuSans.ttf", "DejaVuSans-Bold.ttf"
            f_mono, f_monob = "DejaVuSansMono.ttf", "DejaVuSansMono-Bold.ttf"

        try:
            # ReportLab'e TrueType fontları tanıtıyoruz
            pdfmetrics.registerFont(TTFont("DV", os.path.join(_FDIR, f_norm)))
            pdfmetrics.registerFont(TTFont("DV-Bold", os.path.join(_FDIR, f_bold)))
            pdfmetrics.registerFont(TTFont("DV-Mono", os.path.join(_FDIR, f_mono)))
            pdfmetrics.registerFont(TTFont("DV-MonoB", os.path.join(_FDIR, f_monob)))

            # Font ailelerini oluşturuyoruz
            registerFontFamily("DV", normal="DV", bold="DV-Bold", italic="DV", boldItalic="DV-Bold")
            registerFontFamily("DV-Mono", normal="DV-Mono", bold="DV-MonoB", italic="DV-Mono", boldItalic="DV-MonoB")
        except Exception as e:
            print(f"Font yükleme hatası: {e} - Lütfen sistem fontlarınızı kontrol edin.")

        PAGE_W, PAGE_H = A4
        GOLD  = HC("#C9A030")
        GOLD2 = HC("#F0C060")
        DARK  = HC("#05050F")
        CARD  = HC("#111128")
        LIGHT = HC("#EEEEFF")
        MID   = HC("#7878AA")
        DIM   = HC("#2E2E55")

        def dark_background(canvas, doc):
            canvas.saveState()
            # Tam sayfa koyu arka plan
            canvas.setFillColor(DARK)
            canvas.rect(0, 0, PAGE_W, PAGE_H, fill=1, stroke=0)
            # Sol kenar altın çizgi
            canvas.setFillColor(GOLD)
            canvas.rect(0, 0, 4, PAGE_H, fill=1, stroke=0)
            # Üst başlık bandı
            canvas.setFillColor(CARD)
            canvas.rect(0, PAGE_H - 1.8*cm, PAGE_W, 1.8*cm, fill=1, stroke=0)
            # Üst band alt çizgisi
            canvas.setStrokeColor(GOLD)
            canvas.setLineWidth(0.5)
            canvas.line(0, PAGE_H - 1.8*cm, PAGE_W, PAGE_H - 1.8*cm)
            # Üst band metni
            canvas.setFillColor(MID)
            canvas.setFont("DV", 8)
            canvas.drawString(1.2*cm, PAGE_H - 1.2*cm, "STÜDYO ASİSTANI  ·  SÖZ & AKOR RAPORU")
            canvas.drawRightString(PAGE_W - 1.2*cm, PAGE_H - 1.2*cm,
                                   datetime.now().strftime("%d.%m.%Y"))
            # Alt footer
            canvas.setFillColor(CARD)
            canvas.rect(0, 0, PAGE_W, 1.2*cm, fill=1, stroke=0)
            canvas.setStrokeColor(DIM)
            canvas.setLineWidth(0.3)
            canvas.line(0, 1.2*cm, PAGE_W, 1.2*cm)
            canvas.setFillColor(DIM)
            canvas.setFont("DV", 8)
            canvas.drawString(1.2*cm, 0.45*cm, f"{sarki_adi}  —  {sanatci}")
            canvas.drawRightString(PAGE_W - 1.2*cm, 0.45*cm,
                                   f"Sayfa {doc.page}")
            canvas.restoreState()

        frame = Frame(2.5*cm, 1.8*cm, PAGE_W - 5*cm, PAGE_H - 4.2*cm,
                      leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
        template = PageTemplate(id="dark", frames=[frame], onPage=dark_background)
        doc = BaseDocTemplate(kayit_yolu, pagesize=A4)
        doc.addPageTemplates([template])

        s_label  = ParagraphStyle("label",  fontSize=9,  textColor=MID,   fontName="DV-Bold",
                                   letterSpacing=3, spaceAfter=0)
        s_baslik = ParagraphStyle("baslik", fontSize=30, textColor=LIGHT,  fontName="DV-Bold",
                                   spaceAfter=4, leading=36)
        s_sanatci= ParagraphStyle("sanatci",fontSize=15, textColor=GOLD,   fontName="DV",
                                   spaceAfter=0, leading=22)
        s_tarih  = ParagraphStyle("tarih",  fontSize=9,  textColor=DIM,    fontName="DV")
        s_soz    = ParagraphStyle("soz",    fontSize=12, textColor=LIGHT,  fontName="DV-Mono",
                                   spaceAfter=1, leading=21)
        s_akor   = ParagraphStyle("akor",   fontSize=12, textColor=GOLD2,  fontName="DV-MonoB",
                                   spaceAfter=1, leading=21)

        story = []
        story.append(Paragraph("SÖZ & AKORLAR", s_label))
        story.append(Spacer(1, 0.3*cm))
        story.append(Paragraph(sarki_adi, s_baslik))
        story.append(Paragraph(sanatci,   s_sanatci))
        story.append(Spacer(1, 0.5*cm))
        story.append(HRFlowable(width="100%", thickness=1, color=GOLD, spaceAfter=0.6*cm))

        # Söz satırları — akor satırları altınla vurgulanır
        import re as _re
        for line in sozler.split('\n'):
            escaped = line.replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")
            if escaped.strip() == "":
                story.append(Spacer(1, 0.3*cm))
            else:
                # Satır büyük harf + akor karakterleri içeriyorsa akor stili
                is_chord = bool(_re.match(r'^\s*([A-G][#bmM0-9sus/add ]*\s*){2,}', line))
                story.append(Paragraph(escaped, s_akor if is_chord else s_soz))

        story.append(Spacer(1, 0.8*cm))
        story.append(HRFlowable(width="100%", thickness=0.4, color=DIM))
        story.append(Spacer(1, 0.25*cm))
        story.append(Paragraph("Stüdyo Asistanı  ·  Söz & Akor Raporu", s_tarih))

        doc.build(story)
        self.status_bar.showMessage(f"  ✓ PDF oluşturuldu: {os.path.basename(kayit_yolu)}", 5000)
        QDesktopServices.openUrl(QUrl.fromLocalFile(kayit_yolu))

    def pdf_kayit_aktar(self):
        """Seçili şarkının kayıt günlüğünü PDF olarak kaydeder"""
        try:
            from reportlab.lib.pagesizes import A4
            from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
            from reportlab.lib.units import cm
            from reportlab.lib.colors import HexColor
            from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, HRFlowable, Table, TableStyle
            from reportlab.lib.enums import TA_LEFT, TA_CENTER
            from reportlab.lib import colors
        except ImportError:
            QMessageBox.critical(self, "Hata", "reportlab kütüphanesi bulunamadi.\npip install reportlab")
            return

        s_id = self.combo_kayit_secim.currentData()
        if not s_id:
            QMessageBox.warning(self, "Seçim Yok", "Önce bir şarkı seçin.")
            return

        self.cursor.execute(
            "SELECT sarki_adi, sanatci, durum, gitar_kayit, vokal_kayit, mix_master, kayit_notlari FROM sarkilar WHERE id=?",
            (s_id,)
        )
        row = self.cursor.fetchone()
        if not row:
            return

        sarki_adi, sanatci, durum, gitar, vokal, mix, notlar = row
        notlar = notlar or ""

        kayit_yolu, _ = QFileDialog.getSaveFileName(
            self, "PDF Kaydet", f"{sarki_adi} - Kayıt Günlüğü.pdf",
            "PDF Dosyaları (*.pdf)"
        )
        if not kayit_yolu:
            return

        from reportlab.platypus import BaseDocTemplate, PageTemplate, Frame
        from reportlab.lib.colors import HexColor as HC
        
        # ── Font Ayarları (Windows & Türkçe Karakter Uyumu) ──────────────
        from reportlab.pdfbase import pdfmetrics
        from reportlab.pdfbase.ttfonts import TTFont
        from reportlab.pdfbase.pdfmetrics import registerFontFamily
        import platform
        import os

        # İşletim sistemine göre font dizinini ve dosyalarını belirle
        if platform.system() == "Windows":
            _FDIR = "C:/Windows/Fonts/"
            f_norm, f_bold = "arial.ttf", "arialbd.ttf"
            f_mono, f_monob = "consola.ttf", "consolab.ttf"
        else: # Linux/Mac için varsayılan
            _FDIR = "/usr/share/fonts/truetype/dejavu/"
            f_norm, f_bold = "DejaVuSans.ttf", "DejaVuSans-Bold.ttf"
            f_mono, f_monob = "DejaVuSansMono.ttf", "DejaVuSansMono-Bold.ttf"

        try:
            # ReportLab'e TrueType fontları tanıtıyoruz
            pdfmetrics.registerFont(TTFont("DV", os.path.join(_FDIR, f_norm)))
            pdfmetrics.registerFont(TTFont("DV-Bold", os.path.join(_FDIR, f_bold)))
            pdfmetrics.registerFont(TTFont("DV-Mono", os.path.join(_FDIR, f_mono)))
            pdfmetrics.registerFont(TTFont("DV-MonoB", os.path.join(_FDIR, f_monob)))

            # Font ailelerini oluşturuyoruz
            registerFontFamily("DV", normal="DV", bold="DV-Bold", italic="DV", boldItalic="DV-Bold")
            registerFontFamily("DV-Mono", normal="DV-Mono", bold="DV-MonoB", italic="DV-Mono", boldItalic="DV-MonoB")
        except Exception as e:
            print(f"Font yükleme hatası: {e} - Lütfen sistem fontlarınızı kontrol edin.")

        PAGE_W, PAGE_H = A4
        GOLD  = HC("#C9A030")
        GOLD2 = HC("#F0C060")
        DARK  = HC("#05050F")
        SURF  = HC("#0D0D1E")
        CARD  = HC("#111128")
        CARD2 = HC("#1A1A35")
        LIGHT = HC("#EEEEFF")
        MID   = HC("#7878AA")
        DIM   = HC("#2E2E55")
        GREEN = HC("#00E0A0")
        TEAL  = HC("#00C8C8")
        PURP  = HC("#9966FF")

        def dark_bg(canvas, doc):
            canvas.saveState()
            canvas.setFillColor(DARK)
            canvas.rect(0, 0, PAGE_W, PAGE_H, fill=1, stroke=0)
            # Sol kenar şerit
            canvas.setFillColor(GOLD)
            canvas.rect(0, 0, 4, PAGE_H, fill=1, stroke=0)
            # Üst header
            canvas.setFillColor(CARD)
            canvas.rect(0, PAGE_H - 1.8*cm, PAGE_W, 1.8*cm, fill=1, stroke=0)
            canvas.setStrokeColor(GOLD)
            canvas.setLineWidth(0.5)
            canvas.line(0, PAGE_H - 1.8*cm, PAGE_W, PAGE_H - 1.8*cm)
            canvas.setFillColor(MID)
            canvas.setFont("DV", 8)
            canvas.drawString(1.2*cm, PAGE_H - 1.2*cm,
                              "STÜDYO ASİSTANI  ·  KAYIT GÜNLÜĞÜ RAPORU")
            canvas.drawRightString(PAGE_W - 1.2*cm, PAGE_H - 1.2*cm,
                                   datetime.now().strftime("%d.%m.%Y  %H:%M"))
            # Alt footer
            canvas.setFillColor(CARD)
            canvas.rect(0, 0, PAGE_W, 1.2*cm, fill=1, stroke=0)
            canvas.setStrokeColor(DIM)
            canvas.setLineWidth(0.3)
            canvas.line(0, 1.2*cm, PAGE_W, 1.2*cm)
            canvas.setFillColor(DIM)
            canvas.setFont("DV", 8)
            canvas.drawString(1.2*cm, 0.45*cm, f"{sarki_adi}  —  {sanatci}")
            canvas.drawRightString(PAGE_W - 1.2*cm, 0.45*cm, f"Sayfa {doc.page}")
            canvas.restoreState()

        frame = Frame(2.5*cm, 1.8*cm, PAGE_W - 5*cm, PAGE_H - 4.2*cm,
                      leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
        template = PageTemplate(id="dark", frames=[frame], onPage=dark_bg)
        doc = BaseDocTemplate(kayit_yolu, pagesize=A4)
        doc.addPageTemplates([template])

        s_label  = ParagraphStyle("lbl",   fontSize=9,  textColor=MID,   fontName="DV-Bold", letterSpacing=3)
        s_baslik = ParagraphStyle("bas",   fontSize=30, textColor=LIGHT,  fontName="DV-Bold", spaceAfter=4, leading=36)
        s_alt    = ParagraphStyle("alt",   fontSize=15, textColor=GOLD,   fontName="DV", leading=22)
        s_not    = ParagraphStyle("not",   fontSize=12, textColor=LIGHT,  fontName="DV-Mono", spaceAfter=2, leading=20)
        s_bslk   = ParagraphStyle("bslk",  fontSize=10, textColor=MID,    fontName="DV-Bold", letterSpacing=2, spaceBefore=6)
        s_durum  = ParagraphStyle("dur",   fontSize=14, textColor=GOLD2,  fontName="DV-Bold")
        s_foot   = ParagraphStyle("foot",  fontSize=9,  textColor=DIM,    fontName="DV")

        story = []
        story.append(Paragraph("KAYIT GÜNLÜĞÜ", s_label))
        story.append(Spacer(1, 0.3*cm))
        story.append(Paragraph(sarki_adi, s_baslik))
        story.append(Paragraph(sanatci,   s_alt))
        story.append(Spacer(1, 0.5*cm))
        story.append(HRFlowable(width="100%", thickness=1, color=GOLD, spaceAfter=0.5*cm))

        # Durum badge
        story.append(Paragraph("GÜNCEL DURUM", s_bslk))
        story.append(Spacer(1, 0.15*cm))
        story.append(Paragraph(durum, s_durum))
        story.append(Spacer(1, 0.5*cm))

        # Aşama tablosu — renkli
        story.append(Paragraph("KAYIT AŞAMALARI", s_bslk))
        story.append(Spacer(1, 0.2*cm))

        def asama_row(isim, done, renk_hex):
            c_isim = HC(renk_hex)
            c_stat = GREEN if done else MID
            isaret = f'<font color="#00E0A0">✓  TAMAMLANDI</font>' if done else '<font color="#7878AA">○  BEKLIYOR</font>'
            return [
                Paragraph(f'<font color="{renk_hex}">{isim}</font>', s_not),
                Paragraph(isaret, s_not),
            ]

        td = [
            [Paragraph('<font color="#7878AA"><b>AŞAMA</b></font>', s_not),
             Paragraph('<font color="#7878AA"><b>DURUM</b></font>', s_not)],
            asama_row("Gitar Kaydı",  bool(gitar), "#C9A030"),
            asama_row("Vokal Kaydı",  bool(vokal), "#00C8C8"),
            asama_row("Mix & Master", bool(mix),   "#9966FF"),
        ]
        t = Table(td, colWidths=[9*cm, 7*cm])
        t.setStyle(TableStyle([
            ('BACKGROUND',     (0,0), (-1, 0), CARD2),
            ('BACKGROUND',     (0,1), (-1, 1), CARD),
            ('BACKGROUND',     (0,2), (-1, 2), SURF),
            ('BACKGROUND',     (0,3), (-1, 3), CARD),
            ('LINEBELOW',      (0,0), (-1,-2), 0.4, HC("#202040")),
            ('TOPPADDING',     (0,0), (-1,-1), 12),
            ('BOTTOMPADDING',  (0,0), (-1,-1), 12),
            ('LEFTPADDING',    (0,0), (-1,-1), 16),
            ('RIGHTPADDING',   (0,0), (-1,-1), 16),
        ]))
        story.append(t)
        story.append(Spacer(1, 0.6*cm))

        # Stüdyo notları
        if notlar.strip():
            story.append(HRFlowable(width="100%", thickness=0.4, color=HC("#202040"), spaceAfter=0.3*cm))
            story.append(Paragraph("STÜDYO NOTLARI", s_bslk))
            story.append(Spacer(1, 0.2*cm))
            for line in notlar.split('\n'):
                escaped = line.replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")
                if escaped.strip() == "":
                    story.append(Spacer(1, 0.2*cm))
                else:
                    story.append(Paragraph(escaped, s_not))

        story.append(Spacer(1, 0.8*cm))
        story.append(HRFlowable(width="100%", thickness=0.4, color=DIM))
        story.append(Spacer(1, 0.25*cm))
        story.append(Paragraph("Stüdyo Asistanı  ·  Kayıt Günlüğü Raporu", s_foot))

        doc.build(story)
        self.status_bar.showMessage(f"  ✓ PDF oluşturuldu: {os.path.basename(kayit_yolu)}", 5000)
        QDesktopServices.openUrl(QUrl.fromLocalFile(kayit_yolu))

    def ekipman_sil(self):
        row = self.tablo_ekipman.currentRow()
        if row == -1:
            return
        e_id = self.tablo_ekipman.item(row, 0).text()
        if QMessageBox.question(self, "Onay", "Bu ayar silinsin mi?",
                                QMessageBox.Yes | QMessageBox.No) == QMessageBox.Yes:
            self.cursor.execute("DELETE FROM ekipmanlar WHERE id=?", (e_id,))
            self.conn.commit()
            self.verileri_yukle()


# ═══════════════════════════════════════════════════════════════════
#   BAŞLANGIÇ
# ═══════════════════════════════════════════════════════════════════
if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyle("Fusion")

    palette = QPalette()
    BG = QColor(2, 2, 10)
    FG = QColor(238, 238, 255)
    palette.setColor(QPalette.Window,          BG)
    palette.setColor(QPalette.WindowText,      FG)
    palette.setColor(QPalette.Base,            QColor(13, 13, 30))
    palette.setColor(QPalette.AlternateBase,   QColor(17, 17, 40))
    palette.setColor(QPalette.ToolTipBase,     FG)
    palette.setColor(QPalette.ToolTipText,     FG)
    palette.setColor(QPalette.Text,            FG)
    palette.setColor(QPalette.Button,          QColor(20, 20, 45))
    palette.setColor(QPalette.ButtonText,      FG)
    palette.setColor(QPalette.Highlight,       QColor(201, 160, 48))
    palette.setColor(QPalette.HighlightedText, BG)
    app.setPalette(palette)

    login = LoginEkran()
    if login.exec_() == QDialog.Accepted:
        win = RepertuarApp()
        win.show()
        sys.exit(app.exec_())