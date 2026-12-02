def count_by_extension(paths) -> dict:
    result = {}

    for x in paths:
        name = x.split('/')[-1]

        if '.' in name:
            r = name.rsplit('.', 1)[1].lower()
        else:
            r = ''

        result[r] = result.get(r, 0) + 1

    return result


def deepest_path(paths):
    paths = sorted(paths)
    mx = -1
    v = ''

    for x in paths:
        if x.count('/') > mx:
            mx = x.count('/')
            v = x

    return v
def human_size(n_bytes: int) -> str:
    units = ['Б', 'КБ', 'МБ', 'ГБ', 'ТБ']
    size = n_bytes
    i = 0

    while size >= 1024 and i < 4:
        size = size / 1024
        i += 1

    if i == 0:
        return str(size) + ' ' + units[i]

    return f'{size:.1f} {units[i]}'






