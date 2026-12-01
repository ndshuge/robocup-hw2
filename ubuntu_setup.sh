#!/bin/bash
set -e
printf 'OS: '; grep '^PRETTY_NAME=' /etc/os-release
/usr/bin/python3 --version
if /usr/bin/python3 -c 'import cv2; print(cv2.__version__)'; then exit 0; fi
/usr/bin/python3 -m venv "$HOME/.venvs/robocup-hw2"
"$HOME/.venvs/robocup-hw2/bin/python" -m pip install --disable-pip-version-check --timeout 8 --retries 1 opencv-python-headless
"$HOME/.venvs/robocup-hw2/bin/python" -c 'import cv2; print("OpenCV",cv2.__version__)'
