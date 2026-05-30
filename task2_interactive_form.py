# task2_interactive_form.py
# ЛБ №4 - Завдання 2
# Інтерактивна форма
# з сигналами та слотами

import sys

from PyQt6.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QPushButton,
    QLineEdit,
    QSpinBox,
    QComboBox,
    QCheckBox,
    QMessageBox,
    QVBoxLayout,
    QFormLayout,
    QHBoxLayout
)


def update_status(text):
    """
    Звичайна функція
    для демонстрації
    signal-slot.
    """

    print(
        f"Введений текст: "
        f"{text}"
    )


class InteractiveForm(QWidget):
    """
    Інтерактивна форма.
    """

    def __init__(self):
        super().__init__()

        self.setWindowTitle(
            "ЛБ №4 - Інтерактивна форма"
        )

        self.setMinimumSize(
            600,
            400
        )

        self.setup_ui()

    def setup_ui(self):
        """
        Створення UI.
        """

        main_layout = (
            QVBoxLayout()
        )

        form_layout = (
            QFormLayout()
        )

        # ===== Ім'я =====
        self.name_input = (
            QLineEdit()
        )

        self.name_input.setPlaceholderText(
            "Введіть ім'я"
        )

        form_layout.addRow(
            "Ім'я:",
            self.name_input
        )

        # ===== Вік =====
        self.age_input = (
            QSpinBox()
        )

        self.age_input.setRange(
            1,
            100
        )

        self.age_input.setValue(
            18
        )

        form_layout.addRow(
            "Вік:",
            self.age_input
        )

        # ===== Мова =====
        self.language_combo = (
            QComboBox()
        )

        self.language_combo.addItems([
            "Python",
            "Java",
            "C++",
            "JavaScript"
        ])

        form_layout.addRow(
            "Мова:",
            self.language_combo
        )

        # ===== Checkbox =====
        self.checkbox = (
            QCheckBox(
                "Погоджуюсь "
                "з правилами"
            )
        )

        form_layout.addRow(
            self.checkbox
        )

        main_layout.addLayout(
            form_layout
        )

        # ===== Label результату =====
        self.result_label = (
            QLabel(
                "Введіть дані..."
            )
        )

        main_layout.addWidget(
            self.result_label
        )

        # ===== Кнопки =====
        buttons_layout = (
            QHBoxLayout()
        )

        self.submit_button = (
            QPushButton(
                "Підтвердити"
            )
        )

        self.submit_button.setEnabled(
            False
        )

        self.reset_button = (
            QPushButton(
                "Скинути"
            )
        )

        buttons_layout.addWidget(
            self.submit_button
        )

        buttons_layout.addWidget(
            self.reset_button
        )

        main_layout.addLayout(
            buttons_layout
        )

        # ==========================
        # SIGNALS & SLOTS
        # ==========================

        # 1. textChanged
        self.name_input.textChanged.connect(
            self.update_label
        )

        # 2. lambda slot
        self.age_input.valueChanged.connect(
            lambda value:
            self.result_label.setText(
                f"Вік: {value}"
            )
        )

        # 3. function slot
        self.name_input.textChanged.connect(
            update_status
        )

        # 4. checkbox -> button
        self.checkbox.stateChanged.connect(
            self.submit_button.setEnabled
        )

        # Buttons
        self.submit_button.clicked.connect(
            self.validate_form
        )

        self.reset_button.clicked.connect(
            self.reset_form
        )

        self.setLayout(
            main_layout
        )

    def update_label(
        self,
        text
    ):
        """
        Оновлення label.
        """

        self.result_label.setText(
            f"Ім'я: {text}"
        )

    def validate_form(self):
        """
        Валідація форми.
        """

        name = (
            self.name_input
            .text()
            .strip()
        )

        age = (
            self.age_input
            .value()
        )

        language = (
            self.language_combo
            .currentText()
        )

        if not name:
            QMessageBox.warning(
                self,
                "Помилка",
                "Ім'я не може "
                "бути порожнім!"
            )
            return

        if age < 1 or age > 100:
            QMessageBox.warning(
                self,
                "Помилка",
                "Некоректний вік!"
            )
            return

        self.result_label.setText(
            f"Користувач: "
            f"{name}, "
            f"{age} років, "
            f"{language}"
        )

        QMessageBox.information(
            self,
            "Успіх",
            "Дані успішно "
            "збережено!"
        )

    def reset_form(self):
        """
        Скидання форми.
        """

        self.name_input.clear()

        self.age_input.setValue(
            18
        )

        self.language_combo.setCurrentIndex(
            0
        )

        self.checkbox.setChecked(
            False
        )

        self.result_label.setText(
            "Введіть дані..."
        )


def main():
    """
    Запуск програми.
    """

    app = QApplication(
        sys.argv
    )

    window = (
        InteractiveForm()
    )

    window.show()

    sys.exit(
        app.exec()
    )


if __name__ == "__main__":
    main()