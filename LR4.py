from itertools import combinations


class Item:
    def __init__(self, name, weight, value):
        self.name = name
        self.weight = weight
        self.value = value


def knapsack(items, capacity):
    def node_bound_count(i, weight, value):
        if weight > capacity:
            return 0

        node_value = value
        j = i
        total_weight = weight

        while j < len(items) and total_weight + items[j].weight <= capacity:
            node_value += items[j].value
            total_weight += items[j].weight
            j += 1

        if j < len(items):
            node_value += (capacity - total_weight) * (items[j].value / items[j].weight)

        return node_value

    def branch_bound(i, weight, value, selected):
        nonlocal max_value, best_items

        if weight <= capacity and value > max_value:
            max_value = value
            best_items = [mandatory]
            for item in selected:
                best_items.append(item)

        if i == len(items):
            return 0

        if node_bound_count(i, weight, value) > max_value:
            branch_bound(i + 1, weight, value, selected)

        if weight + items[i].weight <= capacity:
            if node_bound_count(i + 1, weight + items[i].weight, value + items[i].value) > max_value:

                selected.append(items[i])

                branch_bound(i + 1, weight + items[i].weight, value + items[i].value, selected)

                selected.pop() #убираем последний предмет


    mandatory = Item('d', 1, 10)
    items = [item for item in items if item.name != 'd']

    items = sorted(items, key=lambda x: x.value / x.weight, reverse=True)

    max_value = mandatory.value
    best_items = [mandatory]

    branch_bound(0, mandatory.weight, mandatory.value, [])

    return max_value, best_items


if __name__ == '__main__':
    items = [
        Item('r', 3, 25),
        Item('p', 2, 15),
        Item('a', 2, 15),
        Item('m', 2, 20),
        Item('i', 1, 5),
        Item('k', 1, 15),
        Item('x', 3, 20),
        Item('t', 1, 25),
        Item('f', 1, 15),
        Item('d', 1, 10),
        Item('s', 2, 20),
        Item('c', 2, 20)
    ]

    capacity = 8
    initial_score = 20

    max_value, best_items = knapsack(items, capacity)

    total_value = sum(item.value for item in items)
    final_score = initial_score - total_value + 2 * max_value


    print("Инвентарь:")

    inventory = []
    for item in best_items:
        for j in range(item.weight):
            inventory.append('[' + item.name + ']')

    for i in range(0, capacity, 4):
        print(' '.join(inventory[i:i + 4]))

    print("Итоговые очки выживания:", final_score)



# поиск всех комбинаций

def find_all_combinations(items, capacity, initial_score):
    total_value = sum(item.value for item in items)
    result = []

    # комбинации от 1 вещи до всех 
    for count in range(1, len(items) + 1):
        for selected in combinations(items, count):

            weight = sum(item.weight for item in selected)
            value = sum(item.value for item in selected)

            if weight > capacity:
                continue


            if not any(item.name == 'd' for item in selected): #есть хотя бы один
                continue

            score = initial_score  - total_value + 2 * value

            if score > 0:
                result.append((selected, weight, score))

    return result


# Проверяем вместимость 7 и 8 ячеек
for capacity in [7, 8]:
    result = find_all_combinations(items, capacity, 20)

    print("\nВместимость:", capacity)
    print("Количество комбинаций:", len(result))

    for selected, weight, score in result:
        names = [item.name for item in selected]
        print(names, "Вес:", weight, "Счёт:", score)