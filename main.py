from oop.encapsulation import BankAccount
from oop.polymorphism import Rectangle, Circle


def print_difference_table():
    print("\n DIFFERENCE TABLE ")
    print("-" * 70)
    print(f"{'Feature':<20}{'Encapsulation':<25}{'Polymorphism'}")
    print("-" * 70)
    print(f"{'Purpose':<20}{'Data Hiding':<25}{'Multiple Behaviors'}")
    print(f"{'Focus':<20}{'Security':<25}{'Flexibility'}")
    print(f"{'Method':<20}{'Private variables':<25}{'Method overriding'}")
    print(f"{'Example':<20}{'BankAccount':<25}{'Shape.area()'}")
    print("-" * 70)



print("\nENCAPSULATION DEMO")
account = BankAccount("Jayesh", 5000)
account.deposit(2000)
account.withdraw(1000)
print("Final Balance:", account.get_balance())


print("\nPOLYMORPHISM DEMO")
shapes = [Rectangle(), Circle()]
for shape in shapes:
    print("Area:", shape.area())


print_difference_table()
