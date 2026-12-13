# בונה את דף המשימה לחופש כ-HTML עצמאי (RTL, Arial, הלוגו מוטבע). אותו תוכן כמו build_assignment_docx.js.
# שימוש: python3 tools/build_assignment_html.py
import base64, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
logo = base64.b64encode((ROOT / 'tools/deck/logo.png').read_bytes()).decode()
src = (ROOT / 'tools/assignment_body.html').read_text(encoding='utf-8')
out = ROOT / 'lessons/עבודה-לחופש/עבודה-במדעים.html'
out.write_text(src.replace('{{LOGO}}', 'data:image/png;base64,' + logo), encoding='utf-8')
print('→', out)
