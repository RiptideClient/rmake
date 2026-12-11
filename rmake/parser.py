import toml
from rmake.dependency import Dependency

class ParserData:
    def __init__(self) -> None:
        self.project_name: str = ""
        self.cxx_std: int = 0
        self.cxx_extensions: bool = False
        self.export_compile_cmd: bool = False
        self.subdirs: list[str] = []
        self.dependencies: list[Dependency] = []

class Parser:
    def __init__(self, project_dir: str, src: str) -> None:
        self.project_dir: str = project_dir
        self.src: str = src
        self.data = ParserData()

    # Includes strings from a file using the $> operator.
    # There must be one string per line, otherwise they will not be treated
    # as a list but as a single string.
    def parse_string_include(self, path: str) -> list[str]:
        with open(f"{self.project_dir}/{path}", "r") as f:
            strings = [s.rstrip("\n") for s in f.readlines()]
        return strings

    def parse(self) -> None:
        data = toml.loads(self.src)

        # [project]
        self.data.project_name = data["project"]["name"]

        # [config.cxx]
        self.data.cxx_std = data["config"]["cxx"]["std"]
        self.data.cxx_extensions = data["config"]["cxx"]["extensions"]

        # [build]
        self.data.export_compile_cmd = data["build"]["export_compile_commands"]
        self.data.subdirs = data["build"]["subdirs"]

        for d in self.data.subdirs:
            if d.startswith("$>"):
                self.data.subdirs[0:0] = self.parse_string_include(d[2:])
                self.data.subdirs.remove(d)

        # [dependencies.*]
        for dep_name, dep_data in data["dependencies"].items():
            dep_kind = dep_data["kind"]
            dep = Dependency(dep_name, dep_kind, dep_data["link"],
                dep_data["branch"] if dep_kind == "git" else "",
                dep_data["clone_all"] if dep_kind == "git" else False
            )
            self.data.dependencies.append(dep)