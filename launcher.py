"""Entry point for the packaged program: starts the Streamlit screen."""
import os
import sys

from streamlit.web import cli

base = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
sys.argv = ["streamlit", "run", os.path.join(base, "app.py"),
            "--global.developmentMode=false", *sys.argv[1:]]
sys.exit(cli.main())
