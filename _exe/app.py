"""三个窗 · Three Wins —— Windows 桌面版启动器（pywebview + WebView2）"""

import os
import sys

import webview

APP_NAME = "三个窗"


def resource(path: str) -> str:
    base = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base, path)


def data_dir() -> str:
    root = os.environ.get("LOCALAPPDATA") or os.path.expanduser("~")
    d = os.path.join(root, "ThreeWins")
    os.makedirs(d, exist_ok=True)
    return d


def main() -> None:
    webview.settings["OPEN_EXTERNAL_LINKS_IN_BROWSER"] = True
    webview.settings["ALLOW_DOWNLOADS"] = False

    page = resource("三格窗-v3.html")
    webview.create_window(
        APP_NAME,
        url="file:///" + page.replace("\\", "/"),
        width=1180,
        height=800,
        min_size=(380, 560),
        background_color="#f7f7f5",
        text_select=True,
    )
    webview.start(private_mode=False, storage_path=data_dir())


if __name__ == "__main__":
    main()