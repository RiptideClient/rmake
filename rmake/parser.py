import toml

class Parser:
    def __init__(self, src: str) -> None:
        self.src: str = src

    def parse(self) -> None:
        print(f"Input:\n{self.src}")