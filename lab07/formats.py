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

def parse_settings(lines: list[str]) -> dict:
    result = {}
    list_name = ''

    for line in lines:
        line = line.split('#')[0].strip()

        if line == '':
            continue

        if line.startswith('- ') and list_name != '':
            value = line[2:]

            result[list_name].append(value)
            continue

        if ':' in line:
            name, value = line.split(':', 1)
            name = name.strip()
            value = value.strip()

            if value == '':
                result[name] = []
                list_name = name
            else:
                list_name = ''

                if value.lower() in ['true', 'yes']:
                    result[name] = True
                elif value.lower() in ['false', 'no']:
                    result[name] = False
                else:
                    try:
                        result[name] = int(value)
                    except ValueError:
                        try:
                            result[name] = float(value)
                        except ValueError:
                            result[name] = value

    return result


def merge_by_key(rows: list[dict], extra: dict, key: str = "id") -> list[dict]:
    result = []

    for row in rows:
        new_row = extra.get(row.get(key), {}).copy()
        new_row.update(row)
        result.append(new_row)

    return result


def records_to_json(records: list[dict]) -> str:
    return json.dumps(records, ensure_ascii=False, indent=2, sort_keys=True)