from art import logo

MENU = {
    "espresso": {
        "ingredients": {
            "water" : 50,
            "coffee": 18
        },
        "cost": 1.5,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 3.0,
    }
}

profit = 0
resource = {
    "water": 10000,
    "milk": 10000,
    "coffee": 5000
}

def calculate_total():
    print('Insert the money')
    dollars = int(input('How many dollars: '))
    quarters = int(input('How many quarters: '))
    dimes = int(input('How many dimes: '))
    nickles = int(input('How many nickles: '))
    pennies = int(input('How many pennies: '))
    total = dollars * 1 + quarters * 0.25 + dimes * 0.10 + nickles * 0.05 + pennies * 0.01
    return total

def make_coffee(order_ingredients, choice, quantity):
    for item in order_ingredients:
        resource[item] -= order_ingredients[item]
    print(f"Here are your {quantity} cups of {choice} ☕️. Enjoy!")

def is_resource_sufficient(order_ingredients):
    for item in order_ingredients:
        if resource[item] < order_ingredients[item]:
            print(f"Sorry there is not enough {item}.")
            return False
    return True

def is_payment_successful(total, cost):
    if total >= cost:
        balance = round(total - cost, 2)
        print(f'Here your change ${balance}')
        global profit
        profit += cost
        return True
    else:
        print("Sorry, that's not enough money. Money refunded.")
        return False

game_over = False
while not game_over:
    print(logo)
    choice = input('What would you like? (espresso, latte, cappuccino): ')
    if choice == "off":
        game_over = True
    elif choice == "report":
        print('The report')
        print(f'Water: {resource['water']}')
        print(f'Milk: {resource['milk']}')
        print(f'Coffee: {resource['coffee']}')
        print(f'Money: {profit}')
    elif choice not in MENU:
        print('Invalid choice')
    else:
        drink = MENU[choice]
        quantity = int(input('How many quantity you need: '))
        if quantity <= 0:
            print("Please enter a positive quantity.")
            # continue is used inside a loop to skip the rest of the current iteration and immediately start the next iteration.
            continue
        order_ingredients = {}

        for item in drink['ingredients']:
            order_ingredients[item] = drink['ingredients'][item] * quantity

        cost = drink['cost'] * quantity
        if is_resource_sufficient(order_ingredients):
            total = calculate_total()
            if is_payment_successful(total, cost):
                make_coffee(order_ingredients, choice, quantity)
                want_continue = input('Do you want to continue? {yes or no}: ')
                if want_continue == "yes":
                    print("\n"*20)
                elif want_continue == "no":
                    game_over = True


