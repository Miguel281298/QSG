import sys
from pathlib import Path

if getattr(sys, "frozen", False):
    BASE_DIR = Path(sys._MEIPASS)
    EXE_DIR = Path(sys.executable).parent
else:
    BASE_DIR = Path(__file__).resolve().parent.parent.parent
    EXE_DIR = BASE_DIR

def resource_path(filename):
    """ Archivos de la carpeta resource """
    return BASE_DIR / "resource" / filename

def style_path(filename):
    """ Archivos QSS. """
    if getattr(sys, "frozen", False):
        return BASE_DIR / "views" / "styles" / filename
    return BASE_DIR / "src" / "views" / "styles" / filename

def load_stylesheet(filename):
    path = style_path(filename)
    with open(path, "r", encoding="utf-8") as file:
        style = file.read()
    resource_dir = resource_path("").as_posix()
    style = style.replace("url(resource/", f"url({resource_dir}/")
    return style

def database_path():
    """ Base de datos SQLite """
    if getattr(sys, "frozen", False):
        return EXE_DIR / "database.db"
    return BASE_DIR / "data" / "database.db"