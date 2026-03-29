class Bank_acc:
  
    def __init__(self, number, sum):
        self.account_number = number
        self.balance = sum
        print(f"Начальный баланс: {sum} $")
     
    def add(self, sum):
        self.balance = self.balance + sum
        print(f"На счет зачислено: {sum} $")
         
    def snt(self, sum):
        if self.balance >= sum: 
            self.balance = self.balance - sum
            print(f"Со счета снято: {sum} $")
        else:
            print("Недостаточно средств на счете")

    @property
    def sc(self):     #Функция не работает(я хотел узнать сколько на счету через код)
        return self.balance
  
 
ba= Bank_acc("1617061726071637", 4700)
ba.add(67)
ba.snt(52)
ba.add(67)
ba.snt(52)
ba.sc