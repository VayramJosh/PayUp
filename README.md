# PayUp!
Split a bill, including tip or service charge, across a group.

## Run
    python run.py

## Install
    pip install .
    payup

## Make a double-clickable app
    pip install pyinstaller
    python -m PyInstaller --onefile --windowed --name PayUp run.py

The app appears in the dist folder. On Ubuntu, install Tkinter first if needed:
    sudo apt install python3-tk
