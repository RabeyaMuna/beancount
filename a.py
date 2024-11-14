from beancount import print_entries
from beancount.loader import load_string

row = r"""
2014-06-10 * "Entry with escaped \"symbols\" \ \r \n"
  Assets:Account1       111.00 BEAN
  Assets:Cash          -111.00 BEAN

2014-06-20 custom "budget" Assets:Account2 "balance < 200.00 USD" 200.00 10.00 USD
"""

print_entries(load_string(row)[0])
