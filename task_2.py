birthdays = {
    "Ada Lovelace": "10/12/1815",
    "Alan Turing": "23/06/1912",
    "Grace Hopper": "09/12/1906",
    "Guido van Rossum": "31/01/1956",
    "Dennis Ritchie": "09/09/1941"
}

name = input("Введіть ім'я: ")

if name in birthdays:
    print(f"{name}'s birthday is {birthdays[name]}.")
else:
    print(f"Sadly, we don't have {name}'s birthday.")


    