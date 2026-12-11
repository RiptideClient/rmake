# Expected result

This guide is intended to contributors and myself.

## Organization

Build is organized across several `build.toml` files. Each `build.toml` should be in charge to build the sources from its directory. For example:

```
build.toml
README.md
LICENSE
game/
    build.toml
    src/
    include/
```

In the example below, `game/build.toml` would build the files in `games/src` and `build.toml` would manage the build globally.

## Features

### Project configuration

```toml
[project]
name = "hello_world"
```

This is purely cosmetic.

### Languages configuration

### C++

```toml
[config.cxx]
std = 26
extensions = false
```

Base configuration for the C++ compiler.

* `std`: C++ standard like you would type it in CMake
* `extensions`: Allow GNU extensions or not