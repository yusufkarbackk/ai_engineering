import csv


def read_csv_file(file_path):
    data = []
    try:
        with open(file_path, "r", encoding="utf-8", newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                row["id"] = int(row["id"])
                data.append(row)

        return data
    except FileNotFoundError:
        raise FileNotFoundError("file tidak ditemukan")


def write_csv_file(file_path, data, fieldnames):
    with open(file_path, "w", encoding="uth-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(data)


def filter_users_by_role(users, role):
    result = []

    for row in users:
        if row["role"] == role:
            result.append(row)
    return result


def count_users_by_role(users):
    result = {}
    for row in users:
        role = row["role"]
        result[role] = result.get(role, 0) + 1
    return result
