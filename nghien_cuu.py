import json

from danh_muc import category_report


JULY_JSON = """
{
  "name": "Tháng 7",
  "items": [
    {"name": "Ăn uống", "items": [90000, {"name": "Cà phê", "items": [45000, -10000]}]},
    {"name": "Di chuyển", "items": [70000]},
    {"name": "Giải trí", "items": []}
  ]
}
"""


def json_to_category(node):
    items = []
    for item in node["items"]:
        if isinstance(item, dict):
            items.append(json_to_category(item))
        else:
            items.append(item)
    return node["name"], items


if __name__ == "__main__":
    july = json_to_category(json.loads(JULY_JSON))
    print(category_report(july))
