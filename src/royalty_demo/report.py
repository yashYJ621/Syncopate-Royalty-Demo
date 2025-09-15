from jinja2 import Template
from pathlib import Path

TEMPLATE = Template("""
<!doctype html>
<html><head><meta charset="utf-8"><title>Royalty Summary</title></head>
<body>
<h1>Royalty Health Summary</h1>
<ul>
  <li>Rows: {{ rows }}</li>
  <li>Total Amount: {{ total_amount }}</li>
  <li>Duplicates: {{ duplicates }}</li>
  <li>Missing ISRC: {{ missing_isrc }}</li>
</ul>
</body></html>
""")

def write_summary(metrics: dict, out_html: Path):
    out_html.write_text(TEMPLATE.render(**metrics), encoding="utf-8")
