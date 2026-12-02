import json


def csv_to_records(text: str) -> list[dict]:
    lines = text.splitlines()

    if not lines:
        return []

    headers = lines[0].split(',')
    result = []

    for i in range(len(headers)):
        headers[i] = headers[i].strip()

    for line in lines[1:]:
        if line == '':
            continue

        values = line.split(',')
        record = {}

        for i in range(len(headers)):
            if i < len(values):
                record[headers[i]] = values[i].strip()
            else:
                record[headers[i]] = ''

        result.append(record)

    return result

def parse_settings(yaml_str: str) -> dict:
    result = {}
    for line in yaml_str.strip().splitlines():
        if not line.strip() or line.strip().startswith('#'):
            continue
        
        key, value = line.split(':', 1)
        result[key.strip()] = value.strip()
        
    return result




def merge_by_key(rows: list[dict], extra: dict, key: str = "id") -> list[dict]:
    result = []

    for row in rows:
        new_row = extra.get(row.get(key), {}).copy()
        new_row.update(row)
        result.append(new_row)

    return result

def records_to_json(records: list[dict]) -> str:
    items = []
    for record in records:
        pairs = []
        for k, v in sorted(record.items()):
            if isinstance(v, bool):
                val = "true" if v else "false"
            elif v is None:
                val = "null"
            elif isinstance(v, str):
                val = f'"{v}"'
            else:
                val = str(v)
            pairs.append(f'    "{k}": {val}')
        items.append("  {\n" + ",\n".join(pairs) + "\n  }")
        
    return "[\n" + ",\n".join(items) + "\n]"



