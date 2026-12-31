"""Look up a selected book across two libraries.
Book: Chapter 7, section 7.3
Run: python -m ch07.solutions.library
"""
from ch07.lab import Desk, balance, run

for selected, arg in [("B3","B4"),("B4","B4"),("B3","B3")]:
    store = Desk("north",selected,{("north","B3"):0,("south","B4"):120})
    result, _ = run(store,"lookup",{"invoice":arg})
    print(selected, arg, store.reads, balance(result.new_messages(),"lookup","c7"))
