# Class methods

class Pizza:
    base_price = 10

    @classmethod
    def with_toppings(cls, count):
        return cls.base_price + 2 * count

print(Pizza.with_toppings(3))
