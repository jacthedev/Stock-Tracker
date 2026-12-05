import os
from shelf import Shelf


def clear_file():
    if os.path.exists("shelf.json"):
        os.remove("shelf.json")


# test 1: add works
shelf = Shelf()
shelf.add("kiwi", 3)
assert shelf.items == {"kiwi": 3}

# test 2: remove can't go negative
shelf = Shelf()
shelf.add("kiwi", 3)
shelf.remove("kiwi", 10)
assert shelf.items == {"kiwi": 0}

# test 3: add refuses zero
shelf = Shelf()
try:
    shelf.add("kiwi", 0)
    assert False, "add should have refused an amount of 0"
except ValueError:
    pass

# test 4: save and load
clear_file()
shelf = Shelf()
shelf.add("kiwi", 3)
shelf.save()
later = Shelf()
later.load()
assert later.items == shelf.items

# test 5: the history survives a reload
clear_file()
shelf = Shelf()
shelf.add("kiwi", 3)
shelf.save()
later = Shelf()
later.load()
later.undo()
assert later.items == {"kiwi": 0}

# test 6: a damaged file doesn't crash load
with open("shelf.json", "w") as f:
    f.write('{"items": {"kiwi": 3')
shelf = Shelf()
shelf.load()
assert shelf.items == {}
assert shelf.history == []

clear_file()
print("all tests passed")