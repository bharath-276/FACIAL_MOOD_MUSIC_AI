def recommend_music(emotion):
    music_links = {
        "Happy": ("Lofi Beats", "https://open.spotify.com/playlist/37i9dQZF1DX9sIqqvKsjG8"),
        "Sad": ("Calm Piano", "https://www.youtube.com/watch?v=1ZYbU82GVz4"),
        "Angry": ("Soft Instrumental", "https://www.youtube.com/watch?v=2OEL4P1Rz04"),
        "Fear": ("Ambient Focus", "https://www.youtube.com/watch?v=DWcJFNfaw9c"),
        "Neutral": ("White Noise", "https://www.youtube.com/watch?v=nMfPqeZjc2c"),
        "Surprise": ("Light Jazz", "https://www.youtube.com/watch?v=Dx5qFachd3A"),
        "Disgust": ("Nature Sounds", "https://www.youtube.com/watch?v=OdIJ2x3nxzQ")
    }

    return music_links.get(emotion, ("Focus Music", "https://www.youtube.com"))
