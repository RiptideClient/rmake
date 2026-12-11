import subprocess

class Dependency:
    def __init__(self, name: str, kind: str, link: str, branch: str,
    clone_all: bool) -> None:
        self.name = name
        # Kinds:
        # * git
        # * file
        self.kind = kind
        self.link = link
        self.branch = branch
        self.clone_all = clone_all

    def download(self) -> None:
        if self.kind == "git":
            if self.clone_all:
                subprocess.run(["git", "clone", self.link, f".rmake_dependencies/{self.name}"])
            else:
                subprocess.run(["git", "clone", self.link, f".rmake_dependencies/{self.name}", "--depth=1"])
        elif self.kind == "file":
            subprocess.run(["wget", self.link, "-O", f".rmake_dependencies/{self.name}"])