from src.song import Song
from src.singly_linked_list import SinglyLinkedPlaylist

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

print("\nTesting invalid duration:")

try:
    invalid_song = Song(103, "Test Song", "Test Artist", "Test Album", 5.5)
except TypeError as error:
    print("Error:", error)

# Testing SinglyLinkedPlayList

song2 = Song(102, "Dastal", "Tedros Kasahun", "Ethiorica", 270)
song3 = Song(103, "Zetsedal", "Tedros Kasahun", "Ethiorica", 320)

playList = SinglyLinkedPlaylist()

playList.add_song(song1)
playList.add_song(song2)
playList.add_song(song3)

print("\nTesting  Singly Linked PlayList:")
print("PlayList size:", playList.size)
print("First song:", playList.head.song.title)
print("Last song:", playList.tail.song.title)
print("Current song:", playList.current.song.title)

print("\nTesting  song insertion:")

song4 = Song(106, "Jember", "Tedros Kasahun", "Ethiorica", 300)

playList.insert_song(1, song4)

current_node = playList.head

while current_node is not None:
    print(current_node.song.title)
    current_node = current_node.next

print("\nTesting  song removal:")

playList.remove_song(106)

print("Playlist size:", playList.size)

current_node = playList.head

while current_node is not None:
    print(current_node.song.title)
    current_node = current_node.next

print("\nTesting  song search:")

results = playList.search_song("Dastal")

for song in results:
    print(song.title, "-", song.artist)