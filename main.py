import webview
import os
import sys


def get_resource_path(relative_path):
    """Get absolute path to resource, works for dev and for PyInstaller"""
    try:
        # PyInstaller creates a temp folder and stores path in _MEIPASS
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)


class Api:
    def hello_from_python(self, name):
        """
        A function that can be called from JavaScript.
        """
        print(f"Python received: {name}")
        return f"Hello {name} from the Python side!"


def main():
    api = Api()

    # Get the absolute path to the index.html file
    html_file = get_resource_path("index.html")

    # Create the webview window
    window = webview.create_window(
        "Python Webview GUI", url="http://localhost", js_api=api, width=800, height=600
    )

    # Start the webview
    webview.start(gui="qt")


if __name__ == "__main__":
    main()
