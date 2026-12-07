class Item:
    def __init__(self, item_id, name, weight):
        if weight <= 0:
            raise ValueError('Вес предмета должно быть положиетльным числом')
        self.item_id = item_id
        self.name = name
        self.weight = weight

class Inventory:
    def __init__(self, capacity):
        if capacity <= 0:
            raise ValueError('Вместимость должно быть положиельным числом')
        self._capacity = capacity
        self.items = {}

    @property
    def capacity(self):
        return self._capacity

    @property
    def total_weight(self):
        weight = 0
        for i in self.items.values():
            weight += i.weight
        return weight

    def add(self, item):
        if item.item_id in self.items:
            raise ValueError('Такой предмет уже есть')
        if self.total_weight + item.weight > self._capacity:
            raise ValueError('Невозможно добавить предмет: не хватает вместимости')
        self.items[item.item_id] = item

    def remove(self, item_id):
        if item_id in self.items:
             return self.items.pop(item_id)
        else:
            raise KeyError('Предмет с таким id не найден')


class Hero:
    def __init__(self, name, capacity):
        self.name = name
        self.inventory = Inventory(capacity)

    def pick_up(self, item):
        self.inventory.add(item)

    def drop(self, item_id):
        return self.inventory.remove(item_id)


hero = Hero("Следопыт", 10)
rope = Item("I1", "Верёвка", 3)
hero.pick_up(rope)
print(hero.inventory.total_weight)
dropped_item = hero.drop("I1") # возвращает объект класса Item
print(hero.inventory.total_weight)