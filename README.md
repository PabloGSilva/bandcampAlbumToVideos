# Bandcamp Album to Video(s)

This tool turns `.wav` files and `.jpg` files into youtube-ready `.mp4` files.

I created this for my own hobbyist purposes so i could upload my Bandcamp records into YouTube.

## How to use

Well first off you have to install `moviepy` through:

```pip install moviepy```

Then you can probably just run the code no problem. It will prompt you with the path of the album, on which the `.wav` files and the `.jpg` cover art should exist in the root directory. Then you will be able to select between two modes, one will create a video for each audio file and the other will create one video with all the songs, alongside a `.txt` containing all the timestamps.