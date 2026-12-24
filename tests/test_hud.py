import unittest
from theory_studio.hud import replace_fixed_hud

class FakeScene:
    def __init__(self, old):
        self.active={old}
        self.events=[]
    def remove_fixed_in_frame_mobjects(self, item):
        self.events.append(("unregister",item))
    def remove(self,item):
        self.events.append(("remove",item))
        self.active.remove(item)
    def add_fixed_in_frame_mobjects(self,item):
        if self.active:
            raise AssertionError("old HUD still visible")
        self.events.append(("register",item))
        self.active.add(item)

class HUDTests(unittest.TestCase):
    def test_replace_removes_before_adding(self):
        scene=FakeScene("old")
        self.assertEqual(replace_fixed_hud(scene,"old","new"),"new")
        self.assertEqual(scene.events,[("unregister","old"),("remove","old"),("register","new")])
        self.assertEqual(scene.active,{"new"})
    def test_remove(self):
        scene=FakeScene("old")
        self.assertIsNone(replace_fixed_hud(scene,"old",None))
        self.assertFalse(scene.active)
    def test_same_card_is_invalid(self):
        item=object()
        with self.assertRaises(ValueError):
            replace_fixed_hud(FakeScene(item),item,item)
