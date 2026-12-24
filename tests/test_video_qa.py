"""Pure unit tests for QA policy and mathematical luma heuristic."""
import unittest

from scripts.qa_video import metadata_result, motion_result


class TestVideoQA(unittest.TestCase):
    def fixture(self):
        return {
            "format": {"format_name": "mov,mp4,m4a,3gp,3g2,mj2", "duration": "30.0"},
            "streams": [{"codec_type": "video", "index": 0, "width": 1080,
                         "height": 1920, "avg_frame_rate": "30/1",
                         "duration": "30.0", "codec_name": "h264",
                         "pix_fmt": "yuv420p", "sample_aspect_ratio": "1:1"},
                        {"codec_type": "audio", "index": 1}],
        }

    def test_final_profile(self):
        result = metadata_result(self.fixture(), "final")
        self.assertTrue(all(result["checks"].values()))
        self.assertEqual(result["metadata"]["audio_streams"], 1)

    def test_bad_resolution_rate_duration(self):
        data = self.fixture()
        data["streams"][0].update(width=1920, height=1080, avg_frame_rate="25/1", duration="19")
        result = metadata_result(data, "final")
        self.assertFalse(result["checks"]["resolution"])
        self.assertFalse(result["checks"]["fps"])
        self.assertFalse(result["checks"]["duration"])
        self.assertTrue(all(metadata_result(data, "inspect")["checks"].values()))

    def test_invalid_rotation_and_pixel_aspect(self):
        data = self.fixture()
        data["streams"][0].update(side_data_list=[{"rotation": 90}], sample_aspect_ratio="2:1")
        result = metadata_result(data, "final")
        self.assertFalse(result["checks"]["no_metadata_rotation"])
        self.assertFalse(result["checks"]["square_pixels"])

    def test_no_video_stream(self):
        self.assertFalse(metadata_result({"streams": [{"codec_type": "audio"}]}, "final")["checks"]["video_stream"])

    def test_static_detection(self):
        # 7 samples at 4 fps = six transitions (1.5 seconds).
        result = motion_result([bytes([100]*16)] * 7, 4)
        self.assertEqual(result["near_static_intervals"][0]["duration"], 1.5)
        self.assertFalse(result["near_black_intervals"])

    def test_motion_and_black_detection(self):
        frames = [bytes([i % 2 * 255] * 16) for i in range(12)]
        result = motion_result(frames, 4)
        self.assertEqual(result["near_static_intervals"], [])
        self.assertEqual(result["near_black_intervals"], [])
        black = motion_result([bytes([0]*16)] * 4, 4)
        self.assertEqual(black["near_black_intervals"][0]["duration"], 1)
        self.assertFalse(black["near_static_intervals"])

    def test_reject_malformed_samples(self):
        with self.assertRaises(ValueError):
            motion_result([b"1", b"22"], 4)


if __name__ == "__main__":
    unittest.main()
