import argparse
from rmake.parser import Parser
from rmake.generator import Generator

def main() -> None:
    arg_parser = argparse.ArgumentParser()
    arg_parser.add_argument("-l", "--location", type=str, help="build file location")
    args = arg_parser.parse_args()

    location: str = "."
    if args.location:
        location = args.location

    with open(f"{location}/build.toml", "r") as f:
        data = f.read()

    parser = Parser(location, data)
    parser.parse()

    generator = Generator(f"{location}/CMakeLists.txt")
    generator.generate(parser.data)

if __name__ == "__main__":
    main()