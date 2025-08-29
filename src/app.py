import sys
from pathlib import Path

from PyQt6.QtWidgets import QApplication

from src.ui.main_window import MainWindow
from src.version import __app_name__, __version__


def main():
    app = QApplication(sys.argv)
    app.setApplicationName(__app_name__)
    app.setApplicationVersion(__version__)

    root = Path(__file__).resolve().parents[1]

    qss_file = root / "src" / "ui" / "styles" / "app.qss"
    if qss_file.is_file():
        app.setStyleSheet(qss_file.read_text(encoding="utf-8"))

    win = MainWindow()
    win.show()
    return app.exec()

if __name__ == "__main__" :
    main()
