class Measurement:
    def __init__(self, date, temperature):
        self._date = date
        self._temperature = temperature

    @property
    def date(self):
        return self._date

    @property
    def temperature(self):
        return self._temperature


class TemperatureJournal:
    def __init__(self):
        self._records = []

    def add_measurement(self, date, temperature):
        self._records.append(Measurement(date, temperature))

    def average_temperature(self):
        if not self._records:
            return None
        return sum(record.temperature for record in self._records) / len(self._records)

    def days_above_threshold(self, threshold):
        return [record.date for record in self._records if record.temperature > threshold]

    def coldest_day(self):
        if not self._records:
            return None
        return min(self._records, key=lambda record: record.temperature).date


def main():
    journal = TemperatureJournal()
    for date, temperature in [('2026-11-25', 5), ('2026-11-26', -2),
                              ('2026-11-27', 8), ('2026-11-28', 3)]:
        journal.add_measurement(date, temperature)
    print('Средняя температура:', journal.average_temperature())
    print('Дни с температурой выше 3 °C:', ', '.join(journal.days_above_threshold(3)))
    print('День с минимальной температурой:', journal.coldest_day())


if __name__ == '__main__':
    main()
