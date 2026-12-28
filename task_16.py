def month_calendar(start_weekday, days):
    cells = ["  "] * start_weekday + [f"{day:2}" for day in range(1, days + 1)]
    weeks = []
    for i in range(0, len(cells), 7):
        weeks.append(" ".join(cells[i : i + 7]))
    return "\n".join(weeks)
