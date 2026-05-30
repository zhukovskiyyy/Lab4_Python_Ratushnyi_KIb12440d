# task4_custom_signals.py
# ЛБ №4 - Завдання 4
# Кастомні сигнали
# та міжкомпонентна взаємодія

import sys

from PyQt6.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QPushButton,
    QLineEdit,
    QListWidget,
    QVBoxLayout,
    QHBoxLayout
)

from PyQt6.QtCore import (
    pyqtSignal
)


class InputWidget(QWidget):
    """
    Компонент введення.
    """

    # Кастомні сигнали
    text_sent = pyqtSignal(
        str
    )

    item_count_changed = (
        pyqtSignal(
            int,
            str
        )
    )

    def __init__(self):
        super().__init__()

        self.setup_ui()

    def setup_ui(self):
        """
        Побудова UI.
        """

        layout = (
            QHBoxLayout()
        )

        self.input_field = (
            QLineEdit()
        )

        self.input_field.setPlaceholderText(
            "Введіть текст..."
        )

        self.send_button = (
            QPushButton(
                "Додати"
            )
        )

        layout.addWidget(
            self.input_field
        )

        layout.addWidget(
            self.send_button
        )

        self.setLayout(
            layout
        )

        self.send_button.clicked.connect(
            self.send_text
        )

    def send_text(self):
        """
        Відправка тексту.
        """

        text = (
            self.input_field
            .text()
            .strip()
        )

        if text:
            # Signal 1
            self.text_sent.emit(
                text
            )

            # Signal 2
            self.item_count_changed.emit(
                len(text),
                text
            )

            self.input_field.clear()


class DisplayWidget(QWidget):
    """
    Компонент
    відображення.
    """

    def __init__(self):
        super().__init__()

        self.setup_ui()

    def setup_ui(self):
        """
        Побудова UI.
        """

        layout = (
            QVBoxLayout()
        )

        self.info_label = (
            QLabel(
                "Очікування..."
            )
        )

        self.list_widget = (
            QListWidget()
        )

        layout.addWidget(
            self.info_label
        )

        layout.addWidget(
            self.list_widget
        )

        self.setLayout(
            layout
        )

    def add_item(
        self,
        text
    ):
        """
        Додає елемент.
        """

        self.list_widget.addItem(
            text
        )

    def update_info(
        self,
        count,
        text
    ):
        """
        Оновлює label.
        """

        self.info_label.setText(
            f"Текст: "
            f"{text} | "
            f"Довжина: "
            f"{count}"
        )


class MainWidget(QWidget):
    """
    Батьківський віджет.
    """

    def __init__(self):
        super().__init__()

        self.setWindowTitle(
            "ЛБ №4 - "
            "Кастомні сигнали"
        )

        self.setMinimumSize(
            700,
            450
        )

        self.setup_ui()

    def setup_ui(self):
        """
        Побудова UI.
        """

        layout = (
            QVBoxLayout()
        )

        self.input_widget = (
            InputWidget()
        )

        self.display_widget = (
            DisplayWidget()
        )

        # ==================
        # SIGNAL CONNECTIONS
        # ==================

        # Signal(str)
        self.input_widget.text_sent.connect(
            self.display_widget.add_item
        )

        # Signal(int, str)
        self.input_widget.item_count_changed.connect(
            self.display_widget.update_info
        )

        # ==================
        # Disconnect Demo
        # ==================
        self.disconnect_button = (
            QPushButton(
                "Відключити "
                "оновлення"
            )
        )

        self.disconnect_button.clicked.connect(
            self.disconnect_signal
        )

        layout.addWidget(
            self.input_widget
        )

        layout.addWidget(
            self.display_widget
        )

        layout.addWidget(
            self.disconnect_button
        )

        self.setLayout(
            layout
        )

    def disconnect_signal(self):
        """
        Від'єднання сигналу.
        """

        try:
            self.input_widget.item_count_changed.disconnect(
                self.display_widget.update_info
            )

            self.disconnect_button.setText(
                "Сигнал "
                "відключено"
            )

            self.disconnect_button.setEnabled(
                False
            )

        except TypeError:
            pass


def main():
    """
    Запуск програми.
    """

    app = QApplication(
        sys.argv
    )

    window = MainWidget()

    window.show()

    sys.exit(
        app.exec()
    )


if __name__ == "__main__":
    main()