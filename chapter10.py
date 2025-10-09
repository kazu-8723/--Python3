#10-1
class Thing:
    pass

example = Thing()

print(Thing)
print(example)

#10-2
class Thing2:
    letters = "abc"

print(Thing2.letters)

#10-3
class Thing3:
    def __init__(self):
        self.letters = "xyz"

#10-4
class Element:
    def __init__(self, name, symbol, number):
        self.name = name
        self.symbol = symbol
        self.number = number

hydrogen = Element("Hydrogen", "H", "1")

#10-5
el_dict = {"name" : "Hydrogen", "symbol" : "H", "number" : "1"}
hydrogen = Element(el_dict["name"], el_dict["symbol"], el_dict["number"])

hydrogen = Element(**el_dict)

#10-6
class Element:
    def __init__(self, name, symbol, number):
        self.name = name
        self.symbol = symbol
        self.number = number
    def dump(self):
        print(f"name = {self.name}, symbol = {self.symbol}, number = {self.number}")

el_dict = {"name" : "Hydrogen", "symbol" : "H", "number" : "1"}
hydrogen = Element(**el_dict)

print(hydrogen.dump())

#10-7

#10-8

#10-9

#10-10
