# task1_basic_widgets.py
# ЛБ №4 - Завдання 1
# Вікно з базовими віджетами
# та менеджерами компонування

import sys

from PyQt6.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QPushButton,
    QLineEdit,
    QTextEdit,
    QComboBox,
    QCheckBox,
    QSlider,
    QSpinBox,
    QVBoxLayout,
    QHBoxLayout,
    QFormLayout
)

from PyQt6.QtCore import Qt


class BasicWidgetsWindow(QWidget):
    """
    Головне вікно
    з базовими віджетами.
    """

    def __init__(self):
        super().__init__()

        self.setWindowTitle(
            "ЛБ №4 - Базові віджети PyQt6"
        )

        self.setMinimumSize(
            700,
            500
        )

        self.setup_ui()

    def setup_ui(self):
        """
        Створення інтерфейсу.
        """

        # ===== Головний layout =====
        main_layout = QVBoxLayout()

        # ===== Заголовок =====
        title_label = QLabel(
            "Демонстрація "
            "базових віджетів"
        )

        title_label.setToolTip(
            "Головна мітка"
        )

        main_layout.addWidget(
            title_label
        )

        # ===== Form Layout =====
        form_layout = (
            QFormLayout()
        )

        # QLabel + QLineEdit
        self.name_input = (
            QLineEdit()
        )

        self.name_input.setPlaceholderText(
            "Введіть ім'я"
        )

        self.name_input.setToolTip(
            "Поле введення імені"
        )

        form_layout.addRow(
            "Ім'я:",
            self.name_input
        )

        # QTextEdit
        self.description_text = (
            QTextEdit()
        )

        self.description_text.setPlaceholderText(
            "Введіть опис..."
        )

        self.description_text.setToolTip(
            "Текстова область"
        )

        form_layout.addRow(
            "Опис:",
            self.description_text
        )

        # QComboBox
        self.combo = (
            QComboBox()
        )

        self.combo.addItems([
            "Python",
            "Java",
            "C++",
            "JavaScript"
        ])

        self.combo.setToolTip(
            "Вибір мови"
        )

        form_layout.addRow(
            "Мова:",
            self.combo
        )

        # QSpinBox
        self.spin_box = (
            QSpinBox()
        )

        self.spin_box.setRange(
            1,
            100
        )

        self.spin_box.setValue(
            18
        )

        self.spin_box.setToolTip(
            "Ваш вік"
        )

        form_layout.addRow(
            "Вік:",
            self.spin_box
        )

        main_layout.addLayout(
            form_layout
        )

        # ===== Horizontal Layout =====
        controls_layout = (
            QHBoxLayout()
        )

        # QCheckBox
        self.checkbox = (
            QCheckBox(
                "Погоджуюсь "
                "з умовами"
            )
        )

        self.checkbox.setChecked(
            True
        )

        self.checkbox.setToolTip(
            "Прапорець"
        )

        controls_layout.addWidget(
            self.checkbox
        )

        # QSlider
        self.slider = (
            QSlider(
                Qt.Orientation.Horizontal
            )
        )

        self.slider.setRange(
            0,
            100
        )

        self.slider.setValue(
            50
        )

        self.slider.setToolTip(
            "Рівень"
        )

        controls_layout.addWidget(
            self.slider
        )

        main_layout.addLayout(
            controls_layout
        )

        # ===== Кнопка =====
        self.button = (
            QPushButton(
                "Підтвердити"
            )
        )

        self.button.setToolTip(
            "Кнопка підтвердження"
        )

        self.button.setEnabled(
            True
        )

        main_layout.addWidget(
            self.button
        )

        self.setLayout(
            main_layout
        )


def main():
    """
    Запуск програми.
    """

    app = QApplication(
        sys.argv
    )

    window = (
        BasicWidgetsWindow()
    )

    window.show()

    sys.exit(
        app.exec()
    )


if __name__ == "__main__":
    main()