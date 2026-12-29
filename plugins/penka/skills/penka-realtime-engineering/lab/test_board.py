import unittest,tempfile,secrets,sqlite3
from pathlib import Path
from aiohttp import web
from board import Board
from choose import choose
class Cases(unittest.TestCase):
    def setUp(self):
        folder=tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path=Path(folder.name)/'db'
        self.keys={k:secrets.token_urlsafe(32) for k in ('owner','editor')}
        self.board=Board(self.path,self.keys,8790)
        self.addCleanup(self.board.db.close)
        self.edit=dict(base=0,value='ok',cell='A1',op=secrets.token_urlsafe(24))

    def test_duplicates(self):
        self.board.mutate('editor',self.edit)
        self.assertTrue(self.board.mutate('editor',self.edit)['duplicate'])
        with self.assertRaises(web.HTTPConflict):self.board.mutate('editor',dict(self.edit,value='changed'))
        self.assertEqual(self.board.rebuild(2),{'A1':['ok',1]})

    def test_conflict(self):
        self.board.mutate('editor',self.edit)
        conflict=self.board.mutate('owner',dict(self.edit,value='other'))
        self.assertTrue(conflict['conflict'])
        self.assertEqual(conflict['value'],'ok')

    def test_role(self):
        for role in ['read','off']:
            self.board.set_role('editor',role)
            with self.assertRaises(web.HTTPForbidden):self.board.mutate('editor',self.edit)
        self.assertEqual(self.board.rebuild(1),{})

    def test_external(self):
        with sqlite3.connect(self.path) as db:
            db.execute("INSERT INTO cells VALUES('B2','external',1,'owner',?)",(self.edit['op'],))
        self.assertEqual(self.board.rebuild(1),{'B2':['external',1]})
        with self.assertRaises(sqlite3.IntegrityError):
            with self.board.db:self.board.db.execute("UPDATE cells SET value='stale' WHERE cell='B2'")

    def test_protocol(self):
        self.assertEqual(choose('collaboration','desktop')['primary'],'WebSocket')
        self.assertEqual(choose('dashboard','web')['primary'],'SSE with HTTP commands')
        self.assertEqual(choose('media','web')['primary'],'WebRTC')
        self.assertEqual(choose('sensor','mobile')['primary'],'MQTT')
        self.assertEqual(choose('events','backend')['primary'],'durable stream')

    def test_invalid(self):
        for bad in [dict(cell='Z100'),dict(base=True),dict(value='x'*257),dict(op='')]:
            with self.assertRaises(web.HTTPBadRequest):self.board.mutate('owner',dict(self.edit,**bad))
