"""Cờ danh tính cần bằng chứng: GPS không kèm tọa độ là ca hợp lệ."""
import csv
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'src'))
import kiem_cabin as qc


class IdentityTest(unittest.TestCase):
    def flags(self, note, file='cab_test.mp4'):
        with patch.object(qc, 'FLAGS', []):
            qc.hoso_danh_tinh_co_ban({'manifest': [{'file': file, 'ghi_chu': note}]})
            return list(qc.FLAGS)

    def test_gps_without_coordinates_is_valid(self):
        for note in ('GPS tắt', 'gps không có tọa độ', 'GPS', 'GPS 30 fps', 'GPS phiên bản 2.0'):
            with self.subTest(note=note):
                self.assertEqual(self.flags(note), [])

    def test_real_coordinates_remain_flagged(self):
        for note in ('GPS 10.7769,106.7009', 'gps: 21.0285, 105.8542',
                     'GpS=-10.7769; +106.7009', 'GPS 0,0', 'GPS -90,180'):
            with self.subTest(note=note):
                self.assertEqual(len(self.flags(note)), 1)

    def test_invalid_ranges_and_incomplete_coordinates_are_not_locations(self):
        for note in ('GPS 91,106.7', 'GPS 10.7,181', 'GPS 10.7769', 'GPS 10.7,1067', 'GPS 900,0'):
            with self.subTest(note=note):
                self.assertEqual(self.flags(note), [])

    def test_name_detection_independent_of_gps_and_no_duplicate_flag(self):
        self.assertEqual(len(self.flags('GPS tắt', 'Nguyen_Van_An.mp4')), 1)
        self.assertEqual(len(self.flags('GPS 10.7769,106.7009', 'Nguyen_Van_An.mp4')), 1)

    def test_training_regression_false_positive_removed_real_gps_preserved(self):
        with (ROOT / 'luyen/CAB-L01/hoso/manifest.csv').open(encoding='utf-8', newline='') as f:
            rows = list(csv.DictReader(f))
        with patch.object(qc, 'FLAGS', []):
            qc.hoso_danh_tinh_co_ban({'manifest': rows})
            flagged = {r['doi_tuong'] for r in qc.FLAGS}
        self.assertNotIn('cab_2019.mp4', flagged)  # CAB-L01-032: GPS tắt
        self.assertIn('cab_2006.mp4', flagged)  # CAB-L01-031: tọa độ thật


if __name__ == '__main__':
    unittest.main()
