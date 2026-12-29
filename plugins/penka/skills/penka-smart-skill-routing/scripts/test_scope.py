import unittest,sys
from pathlib import Path
import route
root=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(root/'penka-modes/scripts'))
from plan import plan,PROFILES

class Scope(unittest.TestCase):
    def test_realtime(self):
        for prompt in ('ویرایش هم‌زمان سلول','offline sync','CRDT','live collaboration','اشتراک صفحه','ریل تایم','ریلتایم','اعلان لحظه‌ای','چت زنده','real-time dashboard','SSE','WebSocket','Socket.IO','WebRTC','MQTT','SignalR','实时','в реальном времени','الوقت الحقيقي'):
            self.assertIn('penka-realtime-engineering',route.route(prompt),prompt)
        self.assertNotIn('penka-realtime-engineering',route.route('assets'))
    def test_duplicates(self):
        for task in ('database','دیتابیس','امنیت دیتابیس mysql','postgres security migration auth database'):
            x=route.explain(task)
            all_names=x['selected']+x['deferred']
            self.assertEqual(len(all_names),len(set(all_names)))
    def test_modes(self):
        for mode,profile in PROFILES.items():
            x=plan('mysql database security wordpress ui rtl migration release',mode,Path(route.__file__))['routing']
            self.assertLessEqual(len(x['selected']),profile['limit']+1)
            self.assertFalse(set(x['selected'])&set(x['deferred']))
            self.assertTrue(set(x['deferred_risks'])<=set(x['deferred']))
    def test_budget(self):
        x=plan('database migration release mysql ui','balanced',Path(route.__file__),budget=1)['routing']
        self.assertIn('penka-migration-validation',x['selected']+x['deferred_risks'])
        self.assertGreater(x['over_budget_bytes'],0)
    def test_farsi(self):
        self.assertNotEqual(plan('دسترسی‌پذیری','auto',Path(route.__file__))['mode'],'security')
        self.assertIn('penka-load-stress-testing',route.route('تست فشار'))
        self.assertIn('penka-responsive-inspector',route.route('تراز بندی و اندازه ها'))
