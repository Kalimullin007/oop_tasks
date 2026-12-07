class ClockTime:
    def __init__(self, hours, minutes):
        if not self.is_valid(hours, minutes):
            raise ValueError('Некорректно введенное время.')
        self.hours = hours
        self.minutes = minutes

    @staticmethod
    def is_valid(hours, minutes):
        return type(hours) is int and type(minutes) is int and 0 <= hours <= 23 and 0 <= minutes <= 59


    def add_minutes(self, amount):
        if type(amount) != int or amount < 0:
            raise ValueError('Добавленное время должно быть не отрицательным')
        self.minutes += amount
        if self.minutes > 59:
            self.hours += self.minutes // 60
            self.minutes = self.minutes - self.minutes // 60 * 60
        if self.hours > 23:
            self.hours = self.hours - self.hours // 24 * 24

    def to_string(self):
        return f'{self.hours:02d}:{self.minutes:02d}'

    def __str__(self):
        return self.to_string() # написал на всякий случай, так как в задании было сказано "print созданного объекта должен выводить строку в формате HH:MM с ведущими нулями"



print(ClockTime.is_valid(23, 50))
print(ClockTime.is_valid(24, 0))
time = ClockTime(23, 50)
time.add_minutes(25)
print(time.to_string())