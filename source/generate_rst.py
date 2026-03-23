"""
generate_rst.py

A utility module for generating reStructuredText (.rst) files for Python modules
to be used with Sphinx documentation.

This script scans a given directory for Python modules (excluding specified directories)
and automatically creates corresponding .rst files using the `.. automodule::` directive.
These files are intended to be included in a Sphinx documentation build.

Usage:
    Run this script as a standalone module to generate .rst files:

        $ python generate_rst.py

    This will:
        - Search for all `.py` files (excluding `__init__.py`) in the specified source directory.
        - Skip excluded directories like `tests`, `build`, and `__pycache__`.
        - Output `.rst` files to the `UNUSED_GENERATED_RST` directory.

Functions:
    - generate_module_rst(module_name, output_dir):
        Generates a .rst file for a single module using the Sphinx automodule directive.

    - find_modules(root_dir, exclude_dirs=None):
        Recursively finds Python modules in a directory, excluding specified directories.

Note:
    The generated .rst files are basic and intended to be edited or moved to the
    relevant Sphinx documentation folder (`api/` or similar) as needed.

Example output:
    my_module.rst
    =============

    .. automodule:: my_module
       :members:
       :undoc-members:
       :show-inheritance:
"""

import os

from conf import EXCLUDED_DIRS

from utils.file_ops import get_git_root


def generate_module_rst(module_name, output_dir):
    """Generates a reStructuredText file for a Python module using the standard template.

    Args:
        module_name (str): The name of the Python module (e.g., 'my_module').
        output_dir (str): The directory where the .rst file will be created.
    """
    filename = os.path.join(output_dir, f"{module_name}.rst")
    escape_character_module_name = module_name.replace("_", "\\_")
    with open(filename, "w") as f:
        f.write(f"{escape_character_module_name} Module\n")
        f.write("=" * (len(escape_character_module_name) + 7) + "\n\n")
        f.write(f".. automodule:: {module_name}\n")
        f.write("   :members:\n")
        f.write("   :undoc-members:\n")
        f.write("   :show-inheritance:\n")
    print(f"Generated: {filename}")


def find_modules(root_dir, exclude_dirs=None):
    """Finds Python modules (.py files) and packages (directories with __init__.py)
    within a given root directory.

    Args:
        root_dir (str): The root directory to search for modules and packages.
        exclude_dirs (list, optional): A list of directory names to exclude.
            Defaults to None.

    Returns:
        list: A list of module and package names (strings).
    """
    modules = []
    if exclude_dirs is None:
        exclude_dirs = []
    for item in os.listdir(root_dir):
        item_path = os.path.join(root_dir, item)
        if os.path.isdir(item_path) and item not in exclude_dirs:
            modules.extend(
                find_modules(item_path, exclude_dirs)
            )  # Recursively search subdirectories
        elif item.endswith(".py") and item != "__init__.py":
            modules.append(item[:-3])  # Found a module (remove .py extension)
    return modules


if __name__ == "__main__":
    source_code_path = get_git_root()
    output_directory = "./source/UNUSED_GENERATED_RST"
    excluded_directories = set(
        [
            "build",
            "tests",
            "docs",
            ".git",
            "__pycache__",
            "examples",
        ]
        + EXCLUDED_DIRS
    )

    # Ensure the output directory exists
    os.makedirs(output_directory, exist_ok=True)

    # Find all modules and packages
    modules_to_document = find_modules(source_code_path, excluded_directories)

    if not modules_to_document:
        print(f"No Python modules or packages found in: {source_code_path}")
    else:
        # Generate .rst files for each module
        for module in sorted(modules_to_document):  # Sort for consistent order
            generate_module_rst(module, output_directory)

        print(f"\nGenerated .rst files in: {output_directory}")
        print("Remember to move only relevant .rst files to other subdirectories.")
