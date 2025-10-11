"""Entry point for the Openhand as a Service GUI."""

import os
import sys

# Make the project root importable even if folder has a dash
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
if CURRENT_DIR not in sys.path:
    sys.path.insert(0, CURRENT_DIR)

from ui.gui import launch_gui  # pylint: disable=wrong-import-position, import-error


def main():
    """Run the application."""
    launch_gui()


if __name__ == "__main__":
    main()
