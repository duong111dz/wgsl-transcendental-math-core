import unittest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from shader_math.payne_hanek_fold import fold_wgsl_radiance_frames

class TestPayneHanekFold(unittest.TestCase):
    def test_exact_ceiling_boundary(self):
        ceiling = 32
        data = b'x' * ceiling
        try:
            res = fold_wgsl_radiance_frames(data, ceiling)
            self.assertIsInstance(res, float)
        except ValueError:
            self.fail("fold_wgsl_radiance_frames raised ValueError on exact frame_ceiling boundary!")

    def test_exceed_ceiling(self):
        ceiling = 16
        data = b'x' * (ceiling + 1)
        with self.assertRaises(ValueError):
            fold_wgsl_radiance_frames(data, ceiling)

if __name__ == '__main__':
    unittest.main()
