import os
import sys
from pathlib import Path

if sys.platform == "darwin" and "DYLD_FALLBACK_LIBRARY_PATH" not in os.environ:
    os.environ["DYLD_FALLBACK_LIBRARY_PATH"] = "/opt/homebrew/lib"
    os.execv(sys.executable, [sys.executable, *sys.argv])

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "computer_store"))
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "computer_store.settings")

import django

django.setup()

from django.template.loader import render_to_string
from weasyprint import HTML

cod_html = render_to_string("test_pdf.html")
HTML(string=cod_html).write_pdf("test.pdf")
