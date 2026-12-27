"""Сравнение учебных профилей по четырём интересам."""

CRITERIA = ("Математика", "Разработка", "Экономика", "Дизайн")
PROFILES = {
    "Программная инженерия": (3, 5, 1, 1),
    "Бизнес-информатика": (2, 3, 4, 1),
    "Дизайн": (1, 1, 1, 7),
    "Прикладная математика": (6, 3, 1, 0),
}


def rank(values):
    if len(values) != len(CRITERIA) or any(
        type(x) is not int or not 0 <= x <= 5 for x in values
    ):
        raise ValueError("Нужны четыре целых числа от 0 до 5")
    if not any(values):
        return []
    rows = []
    for name, weights in PROFILES.items():
        parts = [x * w for x, w in zip(values, weights)]
        rows.append((sum(parts), name, parts))
    return sorted(rows, key=lambda row: -row[0])


def ask(label):
    while True:
        value = input(f"{label} (0–5): ").strip()
        if value in ("0", "1", "2", "3", "4", "5"):
            return int(value)
        print("Введите целое число от 0 до 5.")


def main():
    rows = rank([ask(label) for label in CRITERIA])
    if not rows:
        print("Недостаточно предпочтений для рекомендации.")
        return
    for total, name, parts in rows:
        mark = "*" if total == rows[0][0] else " "
        detail = ", ".join(
            f"{key} {part / 10:.1f}" for key, part in zip(CRITERIA, parts)
        )
        print(f"{mark} {name}: {total / 10:.1f} из 5 ({detail})")
    print("* Лидеры по учебной модели. Сверьте программы вузов.")


if __name__ == "__main__":
    main()
