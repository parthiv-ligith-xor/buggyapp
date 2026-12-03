import socket
import subprocess
import sys
import time
import webbrowser


URL = "http://127.0.0.1:8000/"


def main():
    subprocess.run(
        [sys.executable, "manage.py", "migrate", "--noinput"],
        check=True,
    )
    server = subprocess.Popen(
        [sys.executable, "manage.py", "runserver", "127.0.0.1:8000"]
    )

    try:
        deadline = time.monotonic() + 30
        while time.monotonic() < deadline:
            if server.poll() is not None:
                raise RuntimeError("Django server stopped before it was ready.")
            try:
                with socket.create_connection(("127.0.0.1", 8000), timeout=0.25):
                    break
            except OSError:
                time.sleep(0.2)
        else:
            raise RuntimeError("Timed out waiting for the Django server to start.")

        print("Opening BuggyBoard in your browser...")
        webbrowser.open(URL)
        server.wait()
    except KeyboardInterrupt:
        pass
    finally:
        if server.poll() is None:
            server.terminate()
            server.wait()


if __name__ == "__main__":
    main()
