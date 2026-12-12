# Guide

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

#### C++

```toml
[config.cxx]
std = 26
extensions = false
```

Base configuration for the C++ compiler.

* `std`: C++ standard like you would type it in CMake
* `extensions`: Allow GNU extensions or not

### Build configuration

```toml
[build]
export_compile_commands = true
subdirs = []
```

Build configuration.

* `export_compile_commands`: generate `compile_commands.json`
* `subdirs`: a list of directories

#### Special syntax for `subdirs`

You can use `$>` followed by a filename to load directories from this file. In the file, there must be one path per line.

### Dependencies

A dependency is declared using

```toml
[dependencies.dependency_name]
```

You need to replace `dependency_name` by the actual name of the dependency.  
There are several kinds of dependencies.

#### Git dependencies

```toml
[dependencies.abcd]
kind = "git"
link = "https://github.com/some_user/abcd"
branch = "main"
clone_all = false
```

* `link`: link to the git repository
* `branch`: which branch to clone
* `clone_all`: if set to `false`, then it is like using `--depth=1`

#### File dependencies

```toml
[dependencies.abcd]
kind = "file"
link = "https://some_website.com/downloads/abcd.txt
```

* `link`: link to the file to download

### Libraries

> ![WARNING]
> Libraries support is not fully defined.

Currently, libraries refer to both external and internal libraries. You can declare a library by doing

```toml
[libraries.library_name]
precompiled_headers = []
sources = []
includes = []
```

Replace `library_name` by the name of the library.

* `precompiled_headers`: a list of headers that will be precompiled for the library (PCH)
* `sources`: a list of source files to compile
* `includes`: a list of directories containing header files
* `libraries`: a list of libraries to link with

### Executables

```toml
[executables.executable_name]
sources = []
includes = []
libraries = []
```

* `sources`: a list of source files to compile
* `includes`: a list of directories containing header files
* `libraries`: a list of libraries to link with

### Global files search

rmake should support global file search in `sources`-like fields using the `*` symbol, which is a placeholder for anything. For example, `sources = ["src/*.cpp"]` looks for all `.cpp` files inside `src`.