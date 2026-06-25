import json


def generate_diff(file1, file2):
    # получаю все ключи в обоих файлах
    all_keys = set(file1.keys()) | set(file2.keys())

    # накопитель для итогового результата
    result = []

    # делаю обход и проставляю статус по каждому ключу
    for key in sorted(all_keys):
        if key in file1 and key not in file2:
            value = file1[key]
            result.append(f"  - {key}: {value}")
        elif key in file2 and key not in file1:
            value = file2[key]
            result.append(f"  + {key}: {value}")
        elif file1[key] == file2[key]:
            value = file1[key]
            result.append(f"    {key}: {value}")
        else:
            # запоминаем значения в обоих файлах
            old_value = file1[key]
            new_value = file2[key]
            # добавляем оба значения в результат
            result.append(f"  - {key}: {old_value}")
            result.append(f"  + {key}: {new_value}")

    body = "\n".join(result)
    diff = f"{{\n{body}\n}}"
    return diff