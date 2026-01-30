import sys, time
from PyQt5.QtWidgets import QApplication, QWidget, QLabel
from PyQt5.QtCore import QTimer, Qt, QPoint
from PyQt5.QtGui import QFont
import ctypes

class Stopwatch(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint | Qt.Tool)
        self.setAttribute(Qt.WA_TranslucentBackground)

        self.label = QLabel("00:00.000", self)
        self.label.setFont(QFont("Consolas", 32))
        self.label.setStyleSheet("color:white; background:#111; padding: 10px; border-radius:10px;")

        self.start_time = None
        self.elapsed = 0
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_time)

        self.drag_pos = QPoint()
        self.resize(520, 500)

    # Dragging the Window
    def mousePressEvent(self, e):
        if e.button() == Qt.LeftButton:
            self.drag_pos = e.globalPos() - self.frameGeometry().topLeft()

    def mouseMoveEvent(self, e):
        if e.buttons() == Qt.LeftButton:
            self.move(e.globalPos() - self.drag_pos)

    # Start/Pause
    def mouseReleaseEvent(self, e):
        if e.button() == Qt.RightButton:
            if self.timer.isActive():
                self.pause()
            else:
                self.start()

    def start(self):
        self.start_time = time.time() - self.elapsed
        self.timer.start(10)

    def pause(self):
        self.timer.stop()
        self.elapsed = time.time() - self.start_time

    def reset(self):
        self.timer.stop()
        self.elapsed = 0 
        self.start_time = None
        self.label.setText("00:00.000")

    def update_time(self):
        t= self.elapsed = time.time() - self.start_time
        m = int(t // 60)
        s = int(t % 60)
        ms = int((t * 1000) % 1000)
        self.label.setText(f"{m:02}:{s:02}.{ms:03}")

    # Click Through
    def toggle_clickthrough(self, enable=True):
        hwnd = self.winId().__int__()
        style = ctypes.windll.user32.GetWindowLongW(hwnd, -20)
        if enable : 
            ctypes.windll.user32.SetWindowLongW(hwnd, -20, style | 0x80000 | 0x20)
        else:
            ctypes.windll.user32.SetWindowLongW(hwnd, -20, style & ~0x80000)

    # Reset Key
    def keyPressEvent(self, e):
        if e.modifiers() == (Qt.ControlModifier | Qt.ShiftModifier) and e.key() == Qt.Key_R:
            self.reset()
            
app = QApplication(sys.argv)
w = Stopwatch()
w.show()
# w.toggle_clickthrough(True)

sys.exit(app.exec_())