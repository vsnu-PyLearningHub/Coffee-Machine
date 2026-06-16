# Coffee Machine

A simple command-line coffee machine simulator built with Python. Users can order different types of coffee, specify the number of cups, insert money using dollar bills and coins, and receive change. The machine keeps track of available resources and total profit while ensuring enough ingredients are available for each order.

## Features

* Order espresso, latte, or cappuccino
* Supports multiple cups per order
* Accepts dollars, quarters, dimes, nickels, and pennies
* Calculates and returns change
* Tracks available water, milk, and coffee resources
* Displays a resource and profit report
* Prevents orders when ingredients are insufficient
* Allows the machine to be turned off

## Files

* `main.py` – Contains the coffee machine logic.
* `art.py` – Contains the ASCII art logo displayed when the program starts.

## Requirements

* Python 3.x

## How to Run

1. Clone the repository:

```bash
git clone https://github.com/yourusername/Coffee-Machine.git
```

2. Move to the project directory:

```bash
cd Coffee-Machine
```

3. Run the program:

```bash
python main.py
```

## Menu

| Drink      | Water (ml) | Milk (ml) | Coffee (g) | Cost ($) |
| ---------- | ---------: | --------: | ---------: | -------: |
| Espresso   |         50 |         0 |         18 |     1.50 |
| Latte      |        200 |       150 |         24 |     2.50 |
| Cappuccino |        250 |       100 |         24 |     3.00 |

## Gameplay

1. Choose a drink: espresso, latte, or cappuccino.
2. Specify the quantity required.
3. Insert money using dollars and coins.
4. The machine checks whether enough resources are available.
5. If payment is sufficient, the coffee is prepared and change is returned.
6. Use `report` to view the remaining resources and total profit.
7. Use `off` to turn off the machine.

## Example

```text
What would you like? (espresso, latte, cappuccino): cappuccino
How many quantity you need: 2

Insert the money
How many dollars: 10
How many quarters: 0
How many dimes: 0
How many nickles: 0
How many pennies: 0

Here your change $4.0
Here are your 2 cups of cappuccino ☕️. Enjoy!
```

## Concepts Used

* Functions
* Dictionaries
* Loops
* Conditional statements
* User input
* Global variables
* Resource management
* Modular programming

## Author

Vishnu K V
