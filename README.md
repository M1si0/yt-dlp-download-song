# yt-dlp-download-song

an easy download script for yt-dlp. Allows downloading songs / playlist (containing songs). Made for myself.

# Installation instructions
### Linux
  * Download the binary and make it run.
  ```sh
  chmod +x main
  ```
  * And run it
  ```sh
  ./main
  ```
### Windows
  * Download the code as a .zip, unzip it. Now make sure you are on python 3.14, by using the command
  ```sh
  python3 --version
  ```
  * Now make a .venv
  ```sh
  python3 -m venv .venv
  ```
  * Activate it
  ```sh
  .venv/Scripts/activate
  ```
  * Install all the dependencies
  ```sh
  pip install -r requirements.txt
  ```
  * And finally run the script
  ```sh
  python main.py
  ```
  * If you are more tech savvy, you can make a .exe for yourself by using pyinstaller.
