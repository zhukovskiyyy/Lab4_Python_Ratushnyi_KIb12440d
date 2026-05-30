# task3_main_window.py
# ЛБ №4 - Завдання 3
# QMainWindow, меню,
# toolbar та statusbar

import sys

from PyQt6.QtWidgets import (
    QApplication,
    QMainWindow,
    QTextEdit,
    QFileDialog,
    QMessageBox,
    QToolBar
)

from PyQt6.QtGui import (
    QAction
)


class MainWindow(QMainWindow):
    """
    Головне вікно
    додатка.
    """

    def __init__(self):
        super().__init__()

        self.setWindowTitle(
            "ЛБ №4 - QMainWindow"
        )

        self.setMinimumSize(
            800,
            500
        )

        self.setup_ui()

    def setup_ui(self):
        """
        Побудова UI.
        """

        # ==================
        # CENTRAL WIDGET
        # ==================
        self.text_edit = (
            QTextEdit()
        )

        self.text_edit.setPlaceholderText(
            "Введіть текст..."
        )

        self.setCentralWidget(
            self.text_edit
        )

        # Оновлення statusbar
        self.text_edit.textChanged.connect(
            self.update_status
        )

        # ==================
        # STATUS BAR
        # ==================
        self.statusBar().showMessage(
            "Готово"
        )

        # ==================
        # MENU
        # ==================
        menu_bar = (
            self.menuBar()
        )

        # ===== Файл =====
        file_menu = (
            menu_bar.addMenu(
                "Файл"
            )
        )

        open_action = QAction(
            "Відкрити",
            self
        )

        open_action.setShortcut(
            "Ctrl+O"
        )

        open_action.triggered.connect(
            self.open_file
        )

        file_menu.addAction(
            open_action
        )

        clear_action = QAction(
            "Очистити",
            self
        )

        clear_action.setShortcut(
            "Ctrl+L"
        )

        clear_action.triggered.connect(
            self.clear_text
        )

        file_menu.addAction(
            clear_action
        )

        # ===== Довідка =====
        help_menu = (
            menu_bar.addMenu(
                "Довідка"
            )
        )

        about_action = QAction(
            "Про програму",
            self
        )

        about_action.triggered.connect(
            self.show_about
        )

        help_menu.addAction(
            about_action
        )

        exit_action = QAction(
            "Вихід",
            self
        )

        exit_action.setShortcut(
            "Ctrl+Q"
        )

        exit_action.triggered.connect(
            self.close
        )

        help_menu.addAction(
            exit_action
        )

        # ==================
        # TOOLBAR
        # ==================
        toolbar = (
            QToolBar()
        )

        self.addToolBar(
            toolbar
        )

        toolbar.addAction(
            open_action
        )

        toolbar.addAction(
            clear_action
        )

        toolbar.addAction(
            about_action
        )

    def open_file(self):
        """
        Відкриття файлу.
        """

        file_name, _ = (
            QFileDialog
            .getOpenFileName(
                self,
                "Виберіть файл",
                "",
                "Text Files (*.txt);;"
                "All Files (*)"
            )
        )

        if file_name:

            with open(
                file_name,
                "r",
                encoding="utf-8"
            ) as file:

                content = (
                    file.read()
                )

                self.text_edit.setText(
                    content
                )

            self.statusBar().showMessage(
                f"Відкрито: "
                f"{file_name}"
            )

    def clear_text(self):
        """
        Очистка тексту.
        """

        self.text_edit.clear()

        self.statusBar().showMessage(
            "Текст очищено"
        )

    def show_about(self):
        """
        Вікно About.
        """

        QMessageBox.about(
            self,
            "Про програму",
            "ЛБ №4\n"
            "QMainWindow\n"
            "PyQt6"
        )

    def update_status(self):
        """
        Оновлення statusbar.
        """

        text = (
            self.text_edit
            .toPlainText()
        )

        count = len(text)

        self.statusBar().showMessage(
            f"Символів: "
            f"{count}"
        )


def main():
    """
    Запуск програми.
    """

    app = QApplication(
        sys.argv
    )

    window = MainWindow()

    window.show()

    sys.exit(
        app.exec()
    )


if __name__ == "__main__":
    main()