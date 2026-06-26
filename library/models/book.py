from dataclasses import dataclass
@dataclass
class Book:
    name: str
    author: str
    year: int
    available: bool
    
    @property
    def info(self) -> str:
        return f"{self.name} by {self.author} ({self.year}): {"Available" if self.available else "Not available"}"