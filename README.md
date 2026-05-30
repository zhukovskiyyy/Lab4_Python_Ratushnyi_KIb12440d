# Лабораторна робота №4

## Розробка GUI-застосунків з використанням PyQt6

### Опис

У цьому репозиторії міститься виконання лабораторної роботи №4 з дисципліни Python.

Тема роботи:

**«Розробка GUI-застосунків з використанням PyQt6»**

У лабораторній роботі реалізовано:

* використання базових віджетів PyQt6;
* менеджери компонування (`QVBoxLayout`, `QHBoxLayout`, `QFormLayout`);
* систему сигналів та слотів;
* інтерактивні форми з валідацією;
* `QMainWindow`, меню, toolbar та statusbar;
* кастомні сигнали (`pyqtSignal`);
* міжкомпонентну взаємодію;
* `QDialog`, `QMessageBox`, `QInputDialog`, `QFileDialog`;
* стилізацію інтерфейсу через QSS.

---

## Структура проєкту

```text
LB4_PyQt6_Ratushnyi/
│── task1_basic_widgets.py
│── task2_interactive_form.py
│── task3_main_window.py
│── task4_custom_signals.py
│── task5_dialogs_qss.py
│── requirements.txt
│── README.md
```

---

## Встановлення залежностей

Перед запуском встановіть бібліотеку PyQt6:

```bash
pip install -r requirements.txt
```

або:

```bash
pip install PyQt6
```

---

## Запуск програм

### Завдання 1 — Базові віджети

```bash
python task1_basic_widgets.py
```

### Завдання 2 — Інтерактивна форма

```bash
python task2_interactive_form.py
```

### Завдання 3 — QMainWindow

```bash
python task3_main_window.py
```

### Завдання 4 — Кастомні сигнали

```bash
python task4_custom_signals.py
```

### Завдання 5 — Dialogs + QSS

```bash
python task5_dialogs_qss.py
```

---

## Реалізований функціонал

### Завдання 1

* 6+ базових віджетів;
* вкладені layouts;
* масштабування інтерфейсу.

### Завдання 2

* signal-slot механізм;
* lambda expression;
* валідація форми;
* QMessageBox.

### Завдання 3

* `QMainWindow`;
* `menuBar()`;
* `QToolBar`;
* `statusBar()`;
* `QFileDialog`.

### Завдання 4

* кастомні сигнали;
* взаємодія компонентів;
* `disconnect()`.

### Завдання 5

* `QDialog`;
* `QMessageBox`;
* `QInputDialog`;
* `QFileDialog`;
* стилізація через QSS.

---

## Вимоги

* Python 3.x
* PyQt6

---

## Автор

**Ратушний Максим**
