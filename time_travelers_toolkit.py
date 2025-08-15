import datetime as dt
from decimal import Decimal
from random import randint, choice
import custom_module

current_date = dt.date.today()
current_time = dt.datetime.now().time()

print(f"Current Date: {current_date}")
print(f"Current Time: {current_time:%H:%M:%S}")

base_cost = Decimal("1000.00")
current_year = current_date.year

random_year = randint(1800, 2500)
year_difference = abs(current_year - random_year)
cost_multiplier = Decimal("0.5")
final_cost = base_cost + (Decimal(year_difference) * cost_multiplier)

destinations = [
    "Ancient Rome",
    "Medieval Europe",
    "The Future Metropolis",
    "The Roaring Twenties",
    "Jurassic Era",
    "The Space Colonies",
]

selected_destination = choice(destinations)

message = custom_module.generate_time_travel_message(
    random_year, selected_destination, final_cost
)
print(message)
