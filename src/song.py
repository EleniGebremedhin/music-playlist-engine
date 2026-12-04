class Song:
    def __init__(self, song_id, title, artist,album, duration):
        # Chacke if the song_id is an intejer or a string
        if isinstance(song_id, bool) or not isinstance(song_id, (int, str)):
            raise TypeError("Song ID must be an intejer or string.")
        if isinstance(song_id, str) and not song_id.strip():
            raise ValueError("Song ID cannot be empty.")
        # Cheak if the duration is postive intejer
        if isinstance(duration, bool) or not isinstance(duration,int):
            raise TypeError("Duration must be an integer.")
        if duration <=  0:
            raise ValueError("Duration must be greater than zero.")
        # Store the song information
        self.song_id = song_id
        self.title = title
        self.artist = artist
        self.album = album
        self.duration = duration

    