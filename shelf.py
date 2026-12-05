import json


class Shelf:
    def __init__(self):
        self.items = {}
        self.history = []

    def add(self, item, amount):
        if amount <= 0:
            raise ValueError("amount must be more than 0")
        self.items[item] = self.items.get(item, 0) + amount
        self.history.append((item, amount))

    def remove(self, item, amount):
        if amount <= 0:
            raise ValueError("amount must be more than 0")
        left = self.items.get(item, 0) - amount
        if left < 0:
            self.items[item] = 0
        else:
            self.items[item] = left

    def report(self, limit):
        for item, amount in self.items.items():
            if amount < limit:
                print(item, amount, "low")
            else:
                print(item, amount)

    def low(self, limit):
        low_items = []
        for item, amount in self.items.items():
            if amount < limit:
                low_items.append(item)
        return low_items

    def total(self):
        result = 0
        for amount in self.items.values():
            result += amount
        return result

    def undo(self):
        if len(self.history) == 0:
            raise ValueError("nothing to undo")
        record = self.history.pop()
        self.items[record[0]] -= record[1]

    def save(self):
        data = {"items": self.items, "history": self.history}
        with open("shelf.json", "w") as f:
            f.write(json.dumps(data))

    def load(self):
        try:
            with open("shelf.json") as f:
                data = json.loads(f.read())
                self.items = data.get("items", {})
                self.history = data.get("history", [])
        except (FileNotFoundError, json.JSONDecodeError):
            self.items = {}
            self.history = []


class Shop:
    def __init__(self, name):
        self.name = name
        self.shelf = Shelf()
        self.shelf.load()

    def summary(self):
        print(self.name, ":", len(self.shelf.items), "items")

    def restock(self, item, amount):
        self.shelf.add(item, amount)
        self.shelf.save()

    def sell(self, item, amount):
        self.shelf.remove(item, amount)
        self.shelf.save()

    def low_names(self, limit):
        return self.shelf.low(limit)


