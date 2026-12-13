# income = float(input("Enter gross income: "))
# dependents = int(input("Enter number of dependents: "))
# taxable = max(0, income - 10000 - 3000 * dependents)
# tax = taxable * 0.20
# print("Taxable income:", round(taxable, 2))
# print("Income tax:", round(tax, 2))

# principal = float(input("Enter investment amount: "))
# years = int(input("Enter number of years: "))
# rate = float(input("Enter rate (%): ")) / 100
# print(f"{'Year':<6}{'Start':>12}{'Interest':>12}{'End':>12}")
# balance = principal
# for year in range(1, years + 1):
#     interest = balance * rate
#     print(f"{year:<6}{balance:>12.2f}{interest:>12.2f}{balance + interest:>12.2f}")
#     balance += interest
# print(f"Total interest earned: {balance - principal:.2f}")

# def newton_sqrt(x, tolerance=1e-6):
#     if x < 0:
#         raise ValueError("Number must be non-negative")
#     if x == 0:
#         return 0.0
#     estimate = x
#     while abs(x - estimate ** 2) > tolerance * x:
#         estimate = (estimate + x / estimate) / 2
#     return estimate

# n = float(input("Enter a positive number: "))
# print(f"Square root: {newton_sqrt(n):.6f}")

# import re

# def count_syllables(word):
#     word = word.lower()
#     count = len(re.findall(r"[aeiouy]+", word))
#     if word.endswith("e") and not word.endswith("le") and count > 1:
#         count -= 1
#     return max(1, count)

# filename = input("Enter file name: ")
# with open(filename) as f:
#     text = f.read()

# sentences = [s for s in re.split(r"[.!?]+", text) if s.strip()]
# words = re.findall(r"[A-Za-z']+", text)
# if not words or not sentences:
#     raise SystemExit("File has no readable text")
# syllables = sum(count_syllables(w) for w in words)

# wps = len(words) / len(sentences)
# spw = syllables / len(words)
# index = 206.835 - 1.015 * wps - 84.6 * spw
# grade = 0.39 * wps + 11.8 * spw - 15.59

# print("Sentences:", len(sentences))
# print("Words:", len(words))
# print("Syllables:", syllables)
# print(f"Flesch Index: {index:.2f}")
# print(f"Grade Level: {grade:.2f}")

# import random

# articles = ("A", "THE")
# nouns = ("BOY", "GIRL", "BAT", "BALL")
# verbs = ("HIT", "SAW", "LIKED")
# prepositions = ("WITH", "BY")

# def noun_phrase():
#     return random.choice(articles) + " " + random.choice(nouns)

# def prepositional_phrase():
#     return random.choice(prepositions) + " " + noun_phrase()

# def verb_phrase():
#     return random.choice(verbs) + " " + noun_phrase() + " " + prepositional_phrase()

# def sentence():
#     return noun_phrase() + " " + verb_phrase()

# for _ in range(int(input("Enter number of sentences: "))):
#     print(sentence())

# import random

# hedges = ("Please tell me more.",
#           "Many of my patients tell me the same thing.",
#           "Please continue.")
# qualifiers = ("Why do you say that ", "You seem to think that ",
#               "Can you explain why ")
# replacements = {"i": "you", "me": "you", "my": "your", "am": "are",
#                 "we": "you", "us": "you", "mine": "yours"}

# def change_person(sentence):
#     words = sentence.lower().rstrip(".!?").split()
#     return " ".join(replacements.get(w, w) for w in words)

# def reply(sentence):
#     if random.randint(1, 4) == 1:
#         return random.choice(hedges)
#     return random.choice(qualifiers) + change_person(sentence) + "?"

# print("Good morning. What can I do for you today? (type QUIT to exit)")
# while True:
#     text = input(">> ").strip()
#     if text.upper() == "QUIT":
#         print("Have a nice day!")
#         break
#     print(reply(text) if text else "Please say something.")

# import os

# def count_files(path):
#     total = 0
#     for root, dirs, files in os.walk(path):
#         total += len(files)
#     return total

# def total_size(path):
#     size = 0
#     for root, dirs, files in os.walk(path):
#         for name in files:
#             size += os.path.getsize(os.path.join(root, name))
#     return size

# def search(path, target):
#     return [os.path.join(root, name)
#             for root, dirs, files in os.walk(path)
#             for name in files if target in name]

# MENU = """1.List  2.Up  3.Down  4.Count files
# 5.Size  6.Search  7.Quit"""

# while True:
#     print("\nCurrent directory:", os.path.basename(os.getcwd()))
#     print(MENU)
#     choice = input("Enter choice: ")
#     if choice == "1":
#         print(*sorted(os.listdir()), sep="\n")
#     elif choice == "2":
#         os.chdir("..")
#     elif choice == "3":
#         name = input("Directory name: ")
#         if os.path.isdir(name):
#             os.chdir(name)
#         else:
#             print("No such directory")
#     elif choice == "4":
#         print("Files:", count_files("."))
#     elif choice == "5":
#         print("Bytes:", total_size("."))
#     elif choice == "6":
#         found = search(".", input("Search for: "))
#         print(*found or ["Not found"], sep="\n")
#     elif choice == "7":
#         break
#     else:
#         print("Invalid choice")

# import turtle

# def c_curve(t, length, level):
#     if level == 0:
#         t.forward(length)
#     else:
#         step = length / 2 ** 0.5
#         t.left(45)
#         c_curve(t, step, level - 1)
#         t.right(90)
#         c_curve(t, step, level - 1)
#         t.left(45)

# level = int(input("Enter level (0-14): "))
# screen = turtle.Screen()
# screen.tracer(0)
# t = turtle.Turtle()
# t.hideturtle()
# t.penup()
# t.goto(-100, 100)
# t.pendown()
# c_curve(t, 200, level)
# screen.update()
# screen.exitonclick()

# import random

# def roll():
#     return random.randint(1, 6) + random.randint(1, 6)

# def play(show=False):
#     first = roll()
#     rolls = [first]
#     if first in (7, 11):
#         won = True
#     elif first in (2, 3, 12):
#         won = False
#     else:
#         while True:
#             total = roll()
#             rolls.append(total)
#             if total in (first, 7):
#                 won = total == first
#                 break
#     if show:
#         print("Rolls:", rolls)
#         print("You win!" if won else "You lose.")
#     return won, len(rolls)

# play(show=True)
# games = int(input("Games to simulate: "))
# results = [play() for _ in range(games)]
# wins = sum(won for won, _ in results)
# print("Wins:", wins, " Losses:", games - wins)
# print(f"Win probability: {wins / games:.3f}")
# print(f"Average rolls per game: {sum(n for _, n in results) / games:.2f}")

# from atm import Account

# account = Account("Student", "1234", 5000)
# if input("Enter PIN: ") != account.pin:
#     raise SystemExit("Wrong PIN")

# while True:
#     print("\n1 Balance  2 Deposit  3 Withdraw  4 Exit")
#     choice = input("Choice: ")
#     if choice == "1":
#         print("Balance:", account.balance)
#     elif choice in ("2", "3"):
#         try:
#             amount = float(input("Amount: "))
#         except ValueError:
#             print("Invalid amount")
#             continue
#         action = account.deposit if choice == "2" else account.withdraw
#         print(action(amount))
#     elif choice == "4":
#         print("Thank you!")
#         break
#     else:
#         print("Invalid choice")

# import tkinter as tk
# from tkinter import messagebox
# from atm import Account

# account = Account("Student", "1234", 5000)

# def show_balance():
#     status.set(f"Balance: Rs. {account.balance:.2f}")

# def transact(action):
#     if pin.get() != account.pin:
#         messagebox.showerror("ATM", "Wrong PIN")
#         return
#     if action is None:
#         show_balance()
#         return
#     try:
#         value = float(amount.get())
#     except ValueError:
#         messagebox.showerror("ATM", "Enter a valid amount")
#         return
#     messagebox.showinfo("ATM", action(value))
#     show_balance()

# root = tk.Tk()
# root.title("Simple ATM")
# pin, amount, status = tk.StringVar(), tk.StringVar(), tk.StringVar()

# tk.Label(root, text="PIN").grid(row=0, column=0, padx=8, pady=4)
# tk.Entry(root, textvariable=pin, show="*").grid(row=0, column=1, columnspan=2)
# tk.Label(root, text="Amount").grid(row=1, column=0, padx=8, pady=4)
# tk.Entry(root, textvariable=amount).grid(row=1, column=1, columnspan=2)

# tk.Button(root, text="Balance",
#           command=lambda: transact(None)).grid(row=2, column=0, pady=8)
# tk.Button(root, text="Deposit",
#           command=lambda: transact(account.deposit)).grid(row=2, column=1)
# tk.Button(root, text="Withdraw",
#           command=lambda: transact(account.withdraw)).grid(row=2, column=2)
# tk.Label(root, textvariable=status).grid(row=3, column=0, columnspan=3)

# root.mainloop()

