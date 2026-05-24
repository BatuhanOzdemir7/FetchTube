
# FetchTube 🎵 [or YTSmartCLI]

An advanced, interactive Command Line Interface (CLI) tool designed to preview, manage, and download YouTube videos or audio playlists seamlessly. It features real-time search previews, customizable download directories, and dynamic time-stamped folder organization.

## Key Features

- **Smart Search & Preview:** Type a song name or a keywords query; the application fetches the exact video title from YouTube and asks for your confirmation before adding it to the download queue. No more accidental or wrong downloads!
- **Dual Format Support:** Toggle between extracting high-quality audio (**MP3** at 192kbps) or downloading full-definition video (**MP4** with synchronized audio tracking).
- **Interactive Queue Management:** Review your selected tracks, verify titles, and remove unwanted entries before executing the final batch download.
- **Dynamic Smart Folder Organization:** Automatically creates a fresh, isolated folder for each batch session named with the exact current date and timestamp (`Downloads_YYYY-MM-DD_HH-MM-SS`).
- **Flexible Path Customization:** Automatically detects your operating system's default `Downloads` folder, while giving you the freedom to set any custom absolute path directly through the terminal menu.

## Prerequisites

Before running this tool, ensure you have the following components installed on your environment:
- **Python 3.x**
- **FFmpeg** (Crucial for merging high-quality video/audio layers and converting to MP3 format). Ensure FFmpeg is added to your system's Environment Variables (PATH).

## Installation

1. Clone the repository to your local machine:
   ```bash
   git clone [https://github.com/BatuhanOzdemir7/FetchTube.git](https://github.com/BatuhanOzdemir7/FetchTube.git)
   cd FetchTube
   ```
   2.  Install the stable upstream release of the core engine:
   
    
    ```
    pip install yt-dlp
    ```
    

## How to Use

Launch the interactive application by executing the script in your preferred terminal:

Bash

```
python youtube-download.py
```

### Navigating the App:

1.  **[1] Search / Add Items:** Paste a direct link or simply type a keyword. Wait for the engine to verify the entry, preview the title, and confirm with `E` (Yes) or `H` (No). Press `Enter` on an empty line to step back.
    
2.  **[2] View / Edit Queue:** Inspect your current queue list. Type the respective item index number to delete any specific track from the list.
    
3.  **[3] Choose Format:** Swap between global outputs (**MP3** audio or **MP4** video).
    
4.  **[4] Modify Destination Path:** View your current target directory or input a custom local path (e.g., `D:\MyMusic`).
    
5.  **[5] Execute Download:** Initiates the engine to download all items within a freshly timestamped sub-folder inside your selected target directory.
    

## Core Technologies

-   [yt-dlp](https://github.com/yt-dlp/yt-dlp) - The powerful, actively maintained command-line media downloader backend.
    
-   Built-in Python modules: `os`, `datetime`.
