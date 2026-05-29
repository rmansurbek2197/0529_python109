class TaxCalculator:
    def __init__(self, income):
        self.income = income
        self.tax_rates = {
            'low': 0.10,
            'medium': 0.20,
            'high': 0.30
        }

    def calculate_tax(self):
        if self.income <= 10000:
            return self.income * self.tax_rates['low']
        elif self.income <= 50000:
            return (10000 * self.tax_rates['low']) + ((self.income - 10000) * self.tax_rates['medium'])
        else:
            return (10000 * self.tax_rates['low']) + (40000 * self.tax_rates['medium']) + ((self.income - 50000) * self.tax_rates['high'])

    def calculate_net_income(self):
        return self.income - self.calculate_tax()

class FinanceManager:
    def __init__(self):
        self.tax_calculators = []

    def add_tax_calculator(self, tax_calculator):
        self.tax_calculators.append(tax_calculator)

    def calculate_total_tax(self):
        total_tax = 0
        for tax_calculator in self.tax_calculators:
            total_tax += tax_calculator.calculate_tax()
        return total_tax

    def calculate_total_net_income(self):
        total_net_income = 0
        for tax_calculator in self.tax_calculators:
            total_net_income += tax_calculator.calculate_net_income()
        return total_net_income

def main():
    finance_manager = FinanceManager()
    while True:
        print("1. Add tax calculator")
        print("2. Calculate total tax")
        print("3. Calculate total net income")
        print("4. Exit")
        choice = input("Enter your choice: ")
        if choice == "1":
            income = float(input("Enter income: "))
            tax_calculator = TaxCalculator(income)
            finance_manager.add_tax_calculator(tax_calculator)
        elif choice == "2":
            print(f"Total tax: {finance_manager.calculate_total_tax()}")
        elif choice == "3":
            print(f"Total net income: {finance_manager.calculate_total_net_income()}")
        elif choice == "4":
            break
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()