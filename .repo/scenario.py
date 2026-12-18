from pathlib import Path
from evidence import rust_example

PATHS = ("src/", "Cargo.toml", "Cargo.lock", "rust-toolchain.toml")
WORKLOAD = "Catalog initialization and 500,000 plan and current-term lookups"
NODE = False
SCENE = None


def install():
    pass


def prepare(root):
    return rust_example(root, Path(__file__).with_name("scenes") / "measurement.rs")
