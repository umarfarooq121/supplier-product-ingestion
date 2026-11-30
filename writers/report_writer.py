import json


def write_rejected_report(rejected_products, file_path):
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(rejected_products, f, indent=4, ensure_ascii=False, default=str)