# import modules
from typing import Callable
import re

# initialize the generator
def generator_numbers(text: str):
    list_num = re.findall(r"\d\d*\.*\d*\d", text)
    yield list_num 
    

# initialize the function
def sum_profit(text: str, func: Callable):
    list_num = next(generator_numbers(text)) # return a list with numbers
    return sum(map(float, list_num)) # return sum

text = "Загальний дохід працівника складається з декількох частин: 1000.01 як основний дохід, доповнений додатковими надходженнями 27.45 і 324.00 доларів."
total_income = sum_profit(text, generator_numbers)
print(f"Загальний дохід: {total_income}") # Загальний дохід: 1351.46