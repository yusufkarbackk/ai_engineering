import unittest
import tempfile
from main import (
    count_users_by_role,
    filter_users_by_role,
    read_csv_file,
    write_csv_file,
)
import os
import csv


class TestCSV(unittest.TestCase):
    data = [
        {"id": 1, "name": "Alice", "role": "data_engineer"},
        {"id": 2, "name": "Bob", "role": "data_analyst"},
        {"id": 3, "name": "Charlie", "role": "ml_engineer"},
        {"id": 4, "name": "David", "role": "data_engineer"},
        {"id": 5, "name": "Eve", "role": "data_analyst"},
    ]

    field_names = ["id", "name", "role"]

    def test_read_csv_file(self):

        with tempfile.TemporaryDirectory() as temp_dir:
            temp_file_path = os.path.join(temp_dir, "test_users.csv")

            with open(temp_file_path, "w", encoding="utf-8") as f:
                writer = csv.DictWriter(f, fieldnames=self.field_names)
                writer.writeheader()
                writer.writerows(self.data)

            result = read_csv_file(temp_file_path)

            self.assertEqual(result, self.data)

    def test_read_missing_csv_file(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            missing_file_path = os.path.join(temp_dir, "tidak_ada.csv")

            with self.assertRaises(FileNotFoundError):
                read_csv_file(missing_file_path)

    def test_write_csv_file(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            temp_file_path = os.path.join(temp_dir, "test_users.csv")

            with open(temp_file_path, "w", encoding="utf-8", newline="") as file:
                writer = csv.DictWriter(file, fieldnames=self.field_names)

                writer.writeheader()
                writer.writerows(self.data)

            with open(temp_file_path, mode="r", encoding="utf-8", newline="") as f:

                result = csv.DictReader(f)

                self.assertEqual(result.fieldnames, self.field_names)

    def test_filter_users_by_role(self):
        roles = [
            {"id": 1, "name": "Alice", "role": "data_engineer"},
            {"id": 4, "name": "David", "role": "data_engineer"},
        ]

        get_roles = filter_users_by_role(self.data, "data_engineer")

        self.assertEqual(get_roles, roles)

    def test_filter_users_by_role_no_match(self):
        get_roles = filter_users_by_role(self.data, "data_engineers")

        self.assertEqual(get_roles, [])

    def test_count_users_by_role(self):
        users = {"data_engineer": 2, "data_analyst": 2, "ml_engineer": 1}
        
        get_users = count_users_by_role(self.data)
        
        self.assertEqual(get_users, users)


if __name__ == "__main__":
    unittest.main()
