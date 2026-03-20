from abc import ABC, abstractmethod
class Exchanger (ABC):
    def __init__(self, name):
        self.name= name
    @abstractmethod
    def exchange(self, value):
        pass
    def describe(self, value):
        exchanged = self.exchange(value)
        result = f"{self.name}: {value} -> {exchanged}"
        return result
    
class USDToEUR(Exchanger):
    def __init__(self):
        self.name = "USDToEUR"
    def exchange(self, value):
        result = round(value * 0.9216, 2)
        return result
    
class USDToGBP(Exchanger):
    def __init__(self):
        self.name = "USDToGBP"
    def exchange(self, value):
        result = round(value * 0.7893, 2)
        return result
    
class USDToJPY(Exchanger):
    def __init__(self):
        self.name = "USDToJPY"
    def exchange(self, value):
        result = round(value * 149.52, 2)
        return result
    
class CustomExchanger:
    def __init__(self, name, rate):
        self.name= name
        self.rate= rate
    def exchange(self, value):
        result = round(value * self.rate, 2)
        return result
    def describe(self, value):
        exchanged = self.exchange(value)
        result = f'{self.name}: {value} -> {exchanged}'
        return result

    
class ExchangeLog:
    def __init__(self):
        self.entries_list=[]
    def record(self, exchanger_name, original, exchanged):
        result = f'{exchanger_name}: {original} -> {exchanged}'
        self.entries_list.append(result)
    def show(self):
        for entry in self.entries_list:
            print(entry)   

class ExchangeDesk:
    def __init__(self, name):
        self.name=name
        self.list_exchangers=[]
        self.log = ExchangeLog()   
    def add_exchanger(self, exchanger):
        self.list_exchangers.append(exchanger)
    def exchange_all(self, value):
        print(f"=== {self.name} ===")
        for exchanger in self.list_exchangers:
            result = exchanger.describe(value)
            print(result)
            exchanged = exchanger.exchange(value)
            self.log.record(exchanger.name, value, exchanged)

    def show_log(self):
        print(f"--- Log for {self.name} ---")
        self.log.show()
desk = ExchangeDesk('Airport Kiosk')
desk.add_exchanger(USDToEUR())
desk.add_exchanger(USDToGBP())
desk.add_exchanger(USDToJPY())
desk.add_exchanger(CustomExchanger('USDToUZS', 12850.0))

desk.exchange_all(200)
print()
desk.exchange_all(75)
print()
desk.show_log()

try:
    e = Exchanger('test')
except TypeError:
    print('Cannot instantiate abstract class')       
