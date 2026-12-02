from src.song import Song

song1 = Song(101, "Merkeb", "Tedros Kasuhun", "Ethiorica", 263)

print("Song ID:", song1.song_id)
print("Title:", song1.title)
print("Artist:", song1.artist)
print("Album:", song1.album)
print("Duration:", song1.duration, "seconds")

print("\nTesting invalid duration:")

try:
    invalid_song = Song(102, "Test Song", "Test Artist", "Test Album", -30)
except ValueError as error:
    print("Error:", error)
