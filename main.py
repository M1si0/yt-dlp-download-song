# please dont look at this horrendous code. I will not stop you, i will only advise you.

from rich import print

from yt_dlp.postprocessor.metadataparser import MetadataParserPP
import yt_dlp

from pathlib import Path

downloads = Path.home() / "Downloads"
downloads.mkdir(parents=True, exist_ok=True)

def askUser(options):
    for i, option in enumerate(options):
        print(F"[bold][blue]{i+1}.[/bold][/blue][white] {option}[/white]")

    user = None
    while True:
        try:
            user = int(input("> "))
        except ValueError:
            print(F"[red]Invalid option. Option must be 1-{len(options)}")
        else:
            if user > 0 and user < (len(options)+1):
                break
            else:
                print(F"[red]Invalid option. Option must be 1-{len(options)}")

    return user

def download(url):
    ydl_opts = {
        'format': 'bestaudio/best',
        'paths': {"home": str(downloads)},
        'outtmpl': "%(title)s.%(ext)s",
        'quiet': True,
        'no_warnings': True,
        'noprogress': False,
        'progress': True,
        'postprocessors': [
            {
                'key': "MetadataParser",
                'when': "pre_process",
                'actions': [
                    (MetadataParserPP.Actions.REPLACE, 'title', r'\s*(\([^()]*\)|\[[^\[\]]*\])', ''),
                ],
            },
            {
                'key': "FFmpegExtractAudio",
                'preferredcodec': "mp3",
                'preferredquality': "192", # kbps
            }
        ],
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])

def downloadPlaylist(url):
    ydl_opts = {
        'format': 'bestaudio/best',
        'outtmpl': "/home/michael/Downloads/DownloadedSongs/" + "%(playlist_index)s. %(title)s.%(ext)s",
        'quiet': True,
        'no_warnings': True,
        'postprocessors': [
            {
                'key': "MetadataParser",
                'when': "pre_process",
                'actions': [
                    (MetadataParserPP.Actions.REPLACE, 'title', r'\s*(\([^()]*\)|\[[^\[\]]*\])', ''),
                ],
            },
            {
                'key': "FFmpegExtractAudio",
                'preferredcodec': "mp3",
                'preferredquality': "192", # kbps
            }
        ],
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])

def main():
    option = askUser([
        "Download from youtube.",
        "Download multiple songs from youtube.",
        "Download playlist from youtube.",
        "Quit."
    ])

    if option == 1:
        # Download
        url = input("Url: ")

        download(url)
    elif option == 2:
        # Download multiple
        print("[bold]Format: www.youtube.com/watch?v=(your id) or just your id")
        print("[bold]Enter d if you want to finish entering url's!")
        url = []

        while True:
            id = input("Add: ")
            if id.lower() == "d": break

            if id.startswith("www.youtube.com") or id.startswith("https://www.youtube.com"):
                url.append(id)
            else:
                url.append(
                    F"www.youtube.com/watch?v={id}"
                )

        for i,v in enumerate(url):
            print(F"[green][bold]Downloading: {v} [/green][bold][red]{i+1}/{len(url)}")

            download(v)
    elif option == 3:
        # Download playlist
        url = input("Url: ")

        downloadPlaylist(url)

    elif option == 4:
        # Quit
        return

if __name__ == "__main__":
    main()