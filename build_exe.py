"""Build the program. Run on Windows to get an .exe."""
import PyInstaller.__main__

PyInstaller.__main__.run([
    "launcher.py", "--onefile", "--noconfirm", "--name", "EconomicButterfly",
    "--add-data", "app.py:.", "--hidden-import", "model", "--hidden-import", "learn", "--hidden-import", "texts",
    "--collect-all", "streamlit", "--collect-all", "plotly",
])
