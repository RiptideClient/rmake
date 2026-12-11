import toml

class ParserData:
    def __init__(self) -> None:
        self.project_name: str = ""
        self.cxx_std: str = ""
        self.cxx_extensions: bool = False
        self.export_compile_cmd: bool = False

class Parser:
    def __init__(self, src: str) -> None:
        self.src: str = src
        self.output: str = "CMakeLists.txt"
        self.data = ParserData()

    def parse(self) -> None:
        data = toml.loads(self.src)

        # [project]
        self.data.project_name = data["project"]["name"]

        # [config.cxx]
        self.data.cxx_std = data["config"]["cxx"]["std"]
        self.data.cxx_extensions = data["config"]["cxx"]["extensions"]