import unittest
from html.parser import HTMLParser
from pathlib import Path
class Parser(HTMLParser):
    def __init__(self):
        super().__init__(); self.tags=[]
    def handle_starttag(self, tag, attrs): self.tags.append((tag,dict(attrs)))
class Structure(unittest.TestCase):
    def setUp(self):
        self.base=Path(__file__).parent; self.p=Parser(); self.p.feed((self.base/'index.html').read_text(encoding='utf8'))
    def test_main_heading(self):
        self.assertEqual(sum(t=='h1' for t,a in self.p.tags),1); self.assertTrue(any(t=='main' for t,a in self.p.tags))
    def test_css_and_viewport(self):
        self.assertTrue(any(t=='link' and a.get('href')=='style.css' for t,a in self.p.tags)); self.assertTrue((self.base/'style.css').is_file()); self.assertTrue(any(a.get('name')=='viewport' for t,a in self.p.tags))
    def test_internal_links_and_labels(self):
        ids=[a['id'] for t,a in self.p.tags if 'id' in a]; self.assertEqual(len(ids),len(set(ids)))
        for t,a in self.p.tags:
            if t=='a' and a.get('href','').startswith('#'): self.assertIn(a['href'][1:],ids)
            if t=='label': self.assertIn(a.get('for'),ids)
