class Category:
    def __init__(self, name):
        self.name = name
        self.ledger = list()       

    def __str__(self):
        title = f"{self.name:*^30}\n"
        items = ""
        total = 0
        for item in self.ledger:
            items += f"{item['description'][0:23]:23}" + f"{item['amount']:>7.2f}" + "\n"
            total += item["amount"]
        output = title + items + "Total: " + str(total)
        return output   


    def deposit(self, amount, description = ""):
        self.ledger.append({"amount": amount, "description": description})

    def withdraw(self, amount, description = ""):
        if self.check_funds(amount):
            self.ledger.append({"amount": -amount, "description": description})
            return True
        return False

    def get_balance(self):
        total_cash = 0
        for item in self.ledger:
            total_cash += item["amount"]
        return total_cash

    def transfer(self, amount, category):
        if self.check_funds(amount):
            self.withdraw(amount, "Transfer to " + category.name)
            category.deposit(amount, "Transfer from " + self.name)
            return True
        return False

    def check_funds(self, amount):
        if self.get_balance() >= amount:
            return True
        return False                                    
    

    def get_withdrawls(self):
        total = 0
        for item in self.ledger:
            if item["amount"] < 0:
                total += item["amount"]
        return total

food = Category('Food')
food.deposit(1000, 'initial deposit')
food.withdraw(10.15, 'groceries')
food.withdraw(15.89, 'burgerking')

clothing = Category('Clothing')
food.transfer(50, clothing)


def create_spend_chart(categories):
    #step 1 Put category names into a padded list
    names_list = []
    withd_list = []
    for category in categories:
        names = category.name
        names_list.append(names)
        height = (len(max(names_list, key=len)))
        padded = [word.ljust(height) for word in names_list]
         

    #step 2 Get percentages, put into a list
        w_total = 0
        for item in category.ledger:        
            amount = item["amount"]
            if amount < 0:
                w_total += amount

        withd_list.append(w_total)
    total = int(round(sum(withd_list)))
    percentages = []
    for x in withd_list:
        per = x * 100 / total
        per = round(per//10) * 10
        percentages.append(per)

    #step 3 Build a chart
    chart = "Percentage spent by category\n"              
    for x in reversed(range(0, 110, 10)):
        chart += f"{str(x) + '|':>4}"
        for percent in percentages:
            if percent >= x:
                chart += " o "
            else:
                chart += "   "
        chart += " \n"
    L = len(names_list)
    chart += f"    {(L*3+1) * '-'}\n"

    for row in zip(*padded):
        chart += ("     " + "  ".join(row)) + "  \n"
    return chart.rstrip("\n")                    
    

print(food)

print(create_spend_chart([food, clothing]))




