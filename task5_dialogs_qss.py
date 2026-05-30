# task5_dialogs_qss.py
# ЛБ №4 - Завдання 5
# Діалогові вікна + QSS

import sys

from PyQt6.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
    QMessageBox,
    QFileDialog,
    QInputDialog,
    QDialog,
    QLineEdit,
    QDialogButtonBox
)


# ==========================
# CUSTOM DIALOG
# ==========================
class UserDialog(QDialog):
    """
    Власне модальне
    діалогове вікно.
    """

    def __init__(self):
        super().__init__()

        self.setWindowTitle(
            "Дані користувача"
        )

        self.setMinimumWidth(
            300
        )

        self.setup_ui()

    def setup_ui(self):
        """
        Створення UI.
        """

        layout = (
            QVBoxLayout()
        )

        self.name_input = (
            QLineEdit()
        )

        self.name_input.setPlaceholderText(
            "Введіть ім'я"
        )

        self.city_input = (
            QLineEdit()
        )

        self.city_input.setPlaceholderText(
            "Введіть місто"
        )

        layout.addWidget(
            QLabel("Ім'я:")
        )

        layout.addWidget(
            self.name_input
        )

        layout.addWidget(
            QLabel("Місто:")
        )

        layout.addWidget(
            self.city_input
        )

        # Кнопки OK / Cancel
        buttons = (
            QDialogButtonBox(
                QDialogButtonBox.StandardButton.Ok
                |
                QDialogButtonBox.StandardButton.Cancel
            )
        )

        buttons.accepted.connect(
            self.accept
        )

        buttons.rejected.connect(
            self.reject
        )

        layout.addWidget(
            buttons
        )

        self.setLayout(
            layout
        )

    def get_data(self):
        """
        Повернення даних.
        """

        return {
            "name":
            self.name_input.text(),

            "city":
            self.city_input.text()
        }


# ==========================
# MAIN WINDOW
# ==========================
class StyledWindow(QWidget):
    """
    Головне вікно.
    """

    def __init__(self):
        super().__init__()

        self.setWindowTitle(
            "ЛБ №4 - "
            "Dialogs + QSS"
        )

        self.setMinimumSize(
            700,
            450
        )

        self.setup_ui()
        self.apply_styles()

    def setup_ui(self):
        """
        Створення UI.
        """

        layout = (
            QVBoxLayout()
        )

        self.info_label = (
            QLabel(
                "Очікування дії..."
            )
        )

        self.info_label.setObjectName(
            "mainLabel"
        )

        layout.addWidget(
            self.info_label
        )

        # Buttons
        button_layout = (
            QHBoxLayout()
        )

        self.msg_button = (
            QPushButton(
                "QMessageBox"
            )
        )

        self.input_button = (
            QPushButton(
                "QInputDialog"
            )
        )

        self.file_button = (
            QPushButton(
                "QFileDialog"
            )
        )

        self.custom_button = (
            QPushButton(
                "QDialog"
            )
        )

        button_layout.addWidget(
            self.msg_button
        )

        button_layout.addWidget(
            self.input_button
        )

        button_layout.addWidget(
            self.file_button
        )

        button_layout.addWidget(
            self.custom_button
        )

        layout.addLayout(
            button_layout
        )

        self.setLayout(
            layout
        )

        # SIGNALS
        self.msg_button.clicked.connect(
            self.show_message
        )

        self.input_button.clicked.connect(
            self.show_input_dialog
        )

        self.file_button.clicked.connect(
            self.show_file_dialog
        )

        self.custom_button.clicked.connect(
            self.show_custom_dialog
        )

    # ======================
    # DIALOGS
    # ======================

    def show_message(self):
        """
        QMessageBox.
        """

        result = (
            QMessageBox.question(
                self,
                "Підтвердження",
                "Продовжити?"
            )
        )

        if (
            result ==
            QMessageBox.StandardButton.Yes
        ):

            self.info_label.setText(
                "Натиснуто YES"
            )

        else:
            self.info_label.setText(
                "Натиснуто NO"
            )

    def show_input_dialog(self):
        """
        QInputDialog.
        """

        text, ok = (
            QInputDialog
            .getText(
                self,
                "Ввід",
                "Введіть ім'я:"
            )
        )

        if ok and text:

            self.info_label.setText(
                f"Ім'я: "
                f"{text}"
            )

    def show_file_dialog(self):
        """
        QFileDialog.
        """

        file_name, _ = (
            QFileDialog
            .getOpenFileName(
                self,
                "Вибір файлу"
            )
        )

        if file_name:

            self.info_label.setText(
                f"Файл: "
                f"{file_name}"
            )

    def show_custom_dialog(self):
        """
        Власний QDialog.
        """

        dialog = UserDialog()

        if dialog.exec():

            data = (
                dialog.get_data()
            )

            self.info_label.setText(
                f"{data['name']} "
                f"з міста "
                f"{data['city']}"
            )

    # ======================
    # QSS
    # ======================
    def apply_styles(self):
        """
        Стилізація QSS.
        """

        self.setStyleSheet(
            """
            QWidget {
                background-color: #f5f5f5;
                font-size: 14px;
            }

            QLabel {
                color: #222;
                font-weight: bold;
            }

            QPushButton {
                background-color: #4CAF50;
                color: white;
                border: none;
                border-radius: 8px;
                padding: 8px;
            }

            QPushButton:hover {
                background-color: #45a049;
            }

            QPushButton:pressed {
                background-color: #2f7d32;
            }

            QLineEdit {
                border: 2px solid #ccc;
                border-radius: 5px;
                padding: 6px;
            }

            QLineEdit:focus {
                border: 2px solid #4CAF50;
            }

            QLabel#mainLabel {
                font-size: 18px;
                color: darkblue;
            }
            """
        )


def main():
    """
    Запуск програми.
    """

    app = QApplication(
        sys.argv
    )

    window = StyledWindow()

    window.show()

    sys.exit(
        app.exec()
    )


if __name__ == "__main__":
    main()