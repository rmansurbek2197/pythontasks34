class Restaurant:
    def __init__(self, name):
        self.name = name
        self.menu = {}
        self.orders = {}

    def add_to_menu(self, dish, price):
        self.menu[dish] = price

    def view_menu(self):
        for dish, price in self.menu.items():
            print(f"{dish}: {price}")

    def take_order(self, order_id, dish, quantity):
        if dish in self.menu:
            if order_id in self.orders:
                self.orders[order_id].append((dish, quantity))
            else:
                self.orders[order_id] = [(dish, quantity)]
        else:
            print("Dish not found in menu")

    def view_order(self, order_id):
        if order_id in self.orders:
            print(f"Order {order_id}:")
            for dish, quantity in self.orders[order_id]:
                print(f"{dish} x {quantity}")
        else:
            print("Order not found")

    def calculate_total(self, order_id):
        if order_id in self.orders:
            total = 0
            for dish, quantity in self.orders[order_id]:
                total += self.menu[dish] * quantity
            return total
        else:
            print("Order not found")

class OrderSystem:
    def __init__(self):
        self.restaurants = {}

    def add_restaurant(self, name):
        self.restaurants[name] = Restaurant(name)

    def view_restaurants(self):
        for name in self.restaurants:
            print(name)

    def get_restaurant(self, name):
        return self.restaurants.get(name)

system = OrderSystem()
system.add_restaurant("Example Restaurant")
restaurant = system.get_restaurant("Example Restaurant")
restaurant.add_to_menu("Pizza", 10.99)
restaurant.add_to_menu("Burger", 8.99)
restaurant.view_menu()
restaurant.take_order(1, "Pizza", 2)
restaurant.take_order(1, "Burger", 1)
restaurant.view_order(1)
print(restaurant.calculate_total(1))