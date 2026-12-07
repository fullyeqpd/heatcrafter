#!/usr/bin/env python3
"""Add the temporary sitewide launch notice after generated page styling."""
from pathlib import Path
import re
from export_markup import ExportMarkup, replace_ranges
ROOT = Path(__file__).resolve().parents[1]
NOTICE = '''<!-- hc-launch-start -->
<aside class="hc-launch-notice" aria-label="Website status">
  <strong>Site under construction.</strong> Our Buffalo Grove showroom is open by appointment.
  <a href="mailto:info@heatcrafter.com?subject=HeatCrafter%20showroom%20visit">Email us to plan a visit</a>.
</aside>
<!-- hc-launch-end -->'''
FORMS = {'contact/index.html': ('Contact our team', 'HeatCrafter%20question', 'Email HeatCrafter'),
         'schedule-a-visit/index.html': ('Request a showroom visit', 'HeatCrafter%20showroom%20visit', 'Email us to request a visit')}
for path in sorted(ROOT.rglob('index.html')):
    text = path.read_text()
    if 'data-pencil-name="Page/' not in text: continue
    text = re.sub(r'<!-- hc-launch-start -->.*?<!-- hc-launch-end -->\n?', '', text, flags=re.S)
    parser = ExportMarkup(text)
    header = parser.named('Header')
    text = replace_ranges(text, [(header['start'], header['start'], NOTICE + '\n')])
    key = path.relative_to(ROOT).as_posix()
    if key in FORMS and 'class="hc-launch-contact"' not in text:
        node = ExportMarkup(text).named('FormCard')
        title, subject, label = FORMS[key]
        fallback = f'''<section class="hc-launch-contact" aria-label="{title}">
  <h2>{title}</h2>
  <p>While we finish the site, please email <a href="mailto:info@heatcrafter.com?subject={subject}">info@heatcrafter.com</a>.</p>
  <p>Tell us what you’re looking for and how to reach you. Showroom visits are by appointment.</p>
  <a class="hc-launch-email" href="mailto:info@heatcrafter.com?subject={subject}">{label}</a>
</section>'''
        text = replace_ranges(text, [(node['start'], node['end'], fallback)])
    path.write_text(text)
