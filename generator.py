# generator_numbers
import re
from typing import Callable, Generator

def generator_numbers(text: str) -> Generator[float, None, None]:
    pattern = r'\s(\d+\.\d+|\d+)\s'
    for match in re.finditer(pattern, text):
        yield float(match.group())
        

def sum_profit(text: str, func: Callable) -> float:
    return sum(func(text))

text = '''The employee’s total income consists of several components: 1000.01 as the base salary, 
supplemented by additional earnings of 27.45 and 324.00 dollars.'''

total_income = sum_profit(text, generator_numbers)

print(f'The total income of the employee is: {total_income}')