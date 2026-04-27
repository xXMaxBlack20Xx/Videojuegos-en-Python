import unittest

from sleeping_dragons.constants import HEIGHT, WAKE_WARNING_SECONDS, WIDTH
from sleeping_dragons.entities import AWAKE, SLEEPING, WARNING, Dragon
from sleeping_dragons.game import LEVEL_INTRO, MENU, PLAYING, SleepingDragonsGame
from sleeping_dragons.geometry import clamp, point_in_rect, rects_overlap
from sleeping_dragons.levels import LEVELS, LairSpec


class FakeActor:
    width = 45
    height = 58

    def __init__(self, image, pos):
        self.image = image
        self.pos = pos

    @property
    def x(self):
        return self.pos[0]

    @x.setter
    def x(self, value):
        self.pos = (value, self.pos[1])

    @property
    def y(self):
        return self.pos[1]

    @y.setter
    def y(self, value):
        self.pos = (self.pos[0], value)


class GeometryTests(unittest.TestCase):
    def test_clamp_limits_values(self):
        self.assertEqual(clamp(-2, 0, 10), 0)
        self.assertEqual(clamp(12, 0, 10), 10)
        self.assertEqual(clamp(6, 0, 10), 6)

    def test_rect_overlap(self):
        self.assertTrue(rects_overlap((0, 0, 10, 10), (9, 9, 10, 10)))
        self.assertFalse(rects_overlap((0, 0, 10, 10), (10, 10, 10, 10)))


class DragonTests(unittest.TestCase):
    def test_dragon_cycles_through_states(self):
        spec = LairSpec(
            egg_count=1,
            egg_pos=(100, 100),
            dragon_pos=(200, 200),
            sleep_seconds=0.5,
            awake_seconds=0.75,
            alert_radius=100,
        )
        dragon = Dragon(spec)

        self.assertEqual(dragon.state, SLEEPING)
        dragon.update(0.6)
        self.assertEqual(dragon.state, WARNING)
        dragon.update(WAKE_WARNING_SECONDS + 0.1)
        self.assertEqual(dragon.state, AWAKE)
        self.assertTrue(dragon.can_attack((250, 200)))
        self.assertFalse(dragon.can_attack((400, 200)))
        dragon.update(0.8)
        self.assertEqual(dragon.state, SLEEPING)


class LevelDataTests(unittest.TestCase):
    def test_level_data_is_playable(self):
        self.assertGreaterEqual(len(LEVELS), 4)
        for level in LEVELS:
            self.assertGreater(level.target_eggs, 0)
            self.assertTrue(point_in_rect(level.start_pos, (0, 0, WIDTH, HEIGHT)))
            self.assertEqual(len(level.exit_rect), 4)
            self.assertGreaterEqual(sum(lair.egg_count for lair in level.lairs), 6)
            for lair in level.lairs:
                self.assertIn(lair.egg_count, {1, 2, 3})
                self.assertTrue(point_in_rect(lair.egg_pos, (0, 0, WIDTH, HEIGHT)))
                self.assertTrue(point_in_rect(lair.dragon_pos, (0, 0, WIDTH, HEIGHT)))
                self.assertGreater(lair.sleep_seconds, 0)
                self.assertGreater(lair.awake_seconds, 0)
                self.assertGreater(lair.alert_radius, 0)


class GameFlowTests(unittest.TestCase):
    def test_confirm_starts_intro_then_gameplay(self):
        game = SleepingDragonsGame(FakeActor)

        self.assertEqual(game.state, MENU)
        game.confirm()
        self.assertEqual(game.state, LEVEL_INTRO)
        game.confirm()
        self.assertEqual(game.state, PLAYING)

    def test_restart_level_removes_unbanked_level_eggs(self):
        game = SleepingDragonsGame(FakeActor)
        game.start_new_run()
        game.confirm()
        game.level_eggs = 4
        game.total_eggs = 7

        game.restart_level()

        self.assertEqual(game.level_eggs, 0)
        self.assertEqual(game.total_eggs, 3)


if __name__ == "__main__":
    unittest.main()
