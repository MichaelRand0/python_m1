from dataclasses import dataclass, field

class StringUtils:

    @staticmethod
    def is_empty(s: str) -> bool:
        return len(s.strip()) < 1
    @staticmethod
    def capitalize_words(s: str) -> str:
        return s.title()
    @staticmethod
    def truncate(s: str, max_length: int) -> str:
        return f"{s[:max_length]}..." if len(s) > max_length else s


class User:
    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age

    @classmethod
    def from_dict(cls, data: dict) -> "User":
        return cls(data["name"], data["age"])
    @classmethod
    def from_str(cls, s: str) -> "User":
        splitted = s.split(":")
        name: str = splitted[0]
        age: int = int(splitted[1])
        return cls(name, age)
    @classmethod
    def anonymous(cls) -> "User":
        return cls("User", 0)

john = User(name="John", age=15)
alice = User.from_str("Alice:24")
alex = User.from_dict({"name": "Alex", "age": "51"})
anon = User.anonymous()

@dataclass
class Product:
    name: str
    price: float
    tags: list[str] = field(default_factory=list)
    discount: float = 0.0
    id: int = field(default=0, repr=False)

    def __post_init__(self):
        if (self.discount > 1 or self.discount < 0) or self.price < 0:
            raise ValueError("discount can't be more than 1 or below 0. price must be > 0")
        self.name = self.name.lower()

    @classmethod
    def from_dict(cls, data: dict) -> "Product":
        return cls(data["name"], float(data["price"]), data["tags"], float(data["discount"]), int(data["id"]))
    
    @property
    def final_price(self) -> float:
        return self.price * (1 - self.discount)

car = Product.from_dict({"name": "Ford Mustang 2024", "price": "7799.9", "tags": "['car', 'Mustang']", "discount": "0.5", "id": "1"})

plane = Product("MS 776", 560220, ["plane"], 1.2, 2)

print(f"car: {car.final_price}")