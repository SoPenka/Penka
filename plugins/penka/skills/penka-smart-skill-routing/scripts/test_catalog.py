import unittest
from pathlib import Path
import route

class Catalog(unittest.TestCase):
    def test_explicit(self):
        for guide in Path(route.__file__).resolve().parents[2].glob('*/SKILL.md'):
            name = guide.parent.name
            with self.subTest(name=name):
                selected = route.route('skill '+name)
                self.assertIn(name, selected[:2])
                self.assertEqual(len(selected),len(set(selected)))

    def test_layout(self):
        for prompt in ('هم‌ترازی دکمه‌ها','ترازبندی','responsive toolbar','محاذاة','выравнивание','响应式','对齐','misaligned cards'):
            self.assertIn('penka-responsive-inspector',route.route(prompt),prompt)
        self.assertNotIn('penka-responsive-inspector',route.route('unresponsive API'))
