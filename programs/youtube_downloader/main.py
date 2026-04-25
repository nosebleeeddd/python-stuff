# YouTube video downloader

# Installs Youtube video by user
# providing URL.
# Downloads as MP4.

# USE pytubefix
# pip3 install pytubefix


from pytubefix import YouTube
import tkinter as tk
from tkinter import filedialog


def download_video(url, save_path):
    try:
        # grabs instance of the YouTube vid by URL
        yt = YouTube(url)
        # Filter for mp4 file, 'video file'
        streams = yt.streams.filter(progressive=True, file_extension="mp4")

        # grab highest resolution stream
        highest_res_stream = streams.get_highest_resolution()

        highest_res_stream.download(output_path=save_path)
        print("Video downloaded succesfully!")

    except Exception as e:
        print(e)

# select folder
def open_file_dialog():
    folder = filedialog.askdirectory()
    if folder:
        print(f"selected folder: {folder}")

    return folder


if __name__ == "__main__":
    # tkinter window
    root = tk.Tk()
    # hides window
    root.withdraw()

    # input for URL
    video_url = input("Please enter a YouTube URL: ").strip()
    # save directory function
    save_dir = open_file_dialog()

    # if no save_dir provided
    if save_dir:
        print("Started download...")
        download_video(video_url, save_dir)
    else:
        print("Invalid Save location")

