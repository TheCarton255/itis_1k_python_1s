class Employee:
    def __init__(self, id, bakssss):
        self.id = id
        self.bakssss = bakssss

    def getId(self):
        result = f"Твоя зпшечка за месяц равна {round(self.bakssss - (self.bakssss * 0.13))}$"
        return result

class SalesEmployee(Employee):
    def __init__(self, id, bakssss, sales):
        super().__init__(id, bakssss)
        self.sales = sales

    def get_zp(self):
        super().get_zp()
        return result + self.sales


a = Employee("1", 30000)
b = SalesEmployee("2", 30000,20000)
print(a.getId())
print(b.getId())