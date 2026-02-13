
from PySide6.QtWidgets import QCheckBox
from PySide6.QtCore import Qt, QPropertyAnimation, Property, QRectF, QPointF, QEasingCurve
from PySide6.QtGui import QPainter, QColor, QBrush, QPen

class ModernToggle(QCheckBox):
    def __init__(self, parent=None):
        super().__init__(parent)
        
        # Configure the widget
        self.setCursor(Qt.PointingHandCursor)
        self.setFixedSize(60, 30)  # Default size
        
        # Colors
        self._bg_color_off = QColor("#E0E0E0")
        self._bg_color_on = QColor("#4CAF50")
        self._circle_color = QColor("#FFFFFF")
        
        # Animation state
        self._circle_position = 3  # Start position (left padding)
        
        # Setup animation
        self._animation = QPropertyAnimation(self, b"circle_position", self)
        self._animation.setEasingCurve(QEasingCurve.InOutCubic)
        self._animation.setDuration(300)  # ms
        
        # Connect state change to animation
        self.stateChanged.connect(self._start_animation)

    @Property(float)
    def circle_position(self):
        return self._circle_position

    @circle_position.setter
    def circle_position(self, pos):
        self._circle_position = pos
        self.update()  # Trigger repaint

    def _start_animation(self, state):
        self._animation.stop()
        if self.isChecked():
            self._animation.setEndValue(self.width() - 27) # Width - circle size - padding
        else:
            self._animation.setEndValue(3)
        self._animation.start()

    def hitButton(self, pos):
        # Allow clicking anywhere on the widget
        return self.contentsRect().contains(pos)

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)

        # Draw background (track)
        rect = QRectF(0, 0, self.width(), self.height())
        if self.isChecked():
            bg_color = self._bg_color_on
        else:
            bg_color = self._bg_color_off
            
        painter.setBrush(QBrush(bg_color))
        painter.setPen(Qt.NoPen)
        painter.drawRoundedRect(rect, 15, 15)

        # Draw circle handle
        circle_rect = QRectF(self._circle_position, 3, 24, 24)
        painter.setBrush(QBrush(self._circle_color))
        painter.drawEllipse(circle_rect)

        painter.end()
