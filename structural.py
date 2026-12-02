def add_measurement(records, date, temperature):
    records.append({'date': date, 'temperature': temperature})


def average_temperature(records):
    if not records:
        return None
    return sum(record['temperature'] for record in records) / len(records)


def days_above_threshold(records, threshold):
    return [record['date'] for record in records if record['temperature'] > threshold]


def coldest_day(records):
    if not records:
        return None
    return min(records, key=lambda record: record['temperature'])['date']


def main():
    records = []
    for date, temperature in [('2026-11-25', 5), ('2026-11-26', -2),
                              ('2026-11-27', 8), ('2026-11-28', 3)]:
        add_measurement(records, date, temperature)
    print('Средняя температура:', average_temperature(records))
    print('Дни с температурой выше 3 °C:', ', '.join(days_above_threshold(records, 3)))
    print('День с минимальной температурой:', coldest_day(records))


if __name__ == '__main__':
    main()
