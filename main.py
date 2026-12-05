from src.song import Song
from src.singly_linked_list import SinglyLinkedPlaylist
from src.doubly_linked_list import DoublyLinkedPlaylist
from src.circular_linked_list import CircularLinkedPlaylist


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

print("\nTesting   current song:")

current = playList.current_song()

if current is not None:
    print("Currrent song:", current.title)
else:
    print("No song selected.")

print("\nTesting next song:")
next_song = playList.next_song()
if next_song is not None:
    print("Current song:", next_song.title)

print("\nTesting display playlist:")
playList.display_playlist()

print("\nTesting  total duration:")
print("Total duration:", playList.total_duration(), "seconds")

print("\nTesting  reverse playlist:")
playList.reverse_playlist()
playList.display_playlist()

current = playList.current_song()
if current is not None:
    print("Current song after reversing:", current.title)

print("\nTesting  empty playlist:")
empty_playlist = SinglyLinkedPlaylist()

print("Current song:", empty_playlist.current_song())
print("Total duration:", empty_playlist.total_duration())

empty_playlist.display_playlist()
empty_playlist.next_song()
empty_playlist.remove_song(101)

print("\nTesting single-song playlist:")
single_playlist = SinglyLinkedPlaylist()
single_song = Song(201, "Slefikir", "Tedros Kasahun", "Tikur-sew", 200)
single_playlist.add_song(single_song)

print("Current song:", single_playlist.current_song().title)
print("Total duration:", single_playlist.total_duration(), "seconds")

single_playlist.next_song()
single_playlist.display_playlist()

print("\nTesting duplicate song ID:")
duplicate_song = Song(201, "Deju", "Tamrat", "Anleyayim", 180)

try:
    single_playlist.add_song(duplicate_song)
except ValueError as error:
    print("Error:", error)

print("\nTesting invalid insertion position:")
try:
    single_playlist.insert_song(-1, Song(202, "Kanchiaybeltm", "Tamrat", "Anleyayim", 200))
except IndexError as error:
    print("Error:", error)

print("\nTesting position greater than playlist size:")
try:
    single_playlist.insert_song(5, Song(203, "Yefikir", "Tamrat", "Anleyayim", 220))
except IndexError as error:
    print("Error:", error)

print("\nTesting duplicate Id with insert:")
try:
    single_playlist.insert_song(1, Song(201, "Kezasefer", "Tamrat", "Kezasefer", 250))
except ValueError as error:
    print("Error:", error)

print("\nTesting  Doubly Linked PlayList:")
doubly_playlist = DoublyLinkedPlaylist()
doubly_playlist.add_song(song1)
doubly_playlist.add_song(song2)
doubly_playlist.add_song(song3)

print("Playlist size:", doubly_playlist.size)
print("First song:", doubly_playlist.head.song.title)
print("Last song:", doubly_playlist.tail.song.title)

print("\nTesting  Doubly Linked insertion:")

song4 = Song(107, "Jember", "Tedros Kasahun", "Ethiorica", 300)
doubly_playlist.insert_song(1, song4)

print("Playlist size:", doubly_playlist.size)
print("Song at position 1:", doubly_playlist.head.next.song.title)

print("\nTesting  insertion at beginning and end:")

song5 = Song(108, "Shegye", "Rophnan", "Zetegn", 250)
song6 = Song(109, "Nor", "Rophnan", "Zetegn", 320)

doubly_playlist.insert_song(0, song5)
doubly_playlist.insert_song(doubly_playlist.size, song6)

print("First song:", doubly_playlist.head.song.title)
print("Last song:", doubly_playlist.tail.song.title)

print("\nTesting  daubly linked removal:")

doubly_playlist.remove_song(107)

print("Playlist size:", doubly_playlist.size)
print("First song:", doubly_playlist.head.song.title)
print("Second song:", doubly_playlist.head.next.song.title)

print("\nTesting  removal of first song:")

doubly_playlist.remove_song(doubly_playlist.head.song.song_id)

print("New first song:", doubly_playlist.head.song.title)
print("Playlist size :", doubly_playlist.size)

print("\nTesting removal of last song:")

doubly_playlist.remove_song(doubly_playlist.tail.song.song_id)

print("New last song:", doubly_playlist.tail.song.title)
print("Playlist size:", doubly_playlist.size)

print("\nTesting removal of current song:")

current_song = doubly_playlist.current_song()
print("Current song before removal:", current_song.title)

doubly_playlist.remove_song(current_song.song_id)

print("Current song after removal:", doubly_playlist.current_song().title)

print("\nTesting doubly linked search:")

results = doubly_playlist.search_song("Dastal")

for song in results:
    print(song.title)

print("\nTesting doubly linked next song:")

next_song = doubly_playlist.next_song()

if next_song is not None:
    print("Current song:", next_song.title)

print("\nTesting doubly linked previous song:")

previous_song = doubly_playlist.previous_song()

if previous_song is not None:
    print("Current song:", previous_song.title)

print("\nTesting navigation boundaries:")

doubly_playlist.current = doubly_playlist.tail

print("Last song:", doubly_playlist.current_song().title)
doubly_playlist.next_song()
print("After next:", doubly_playlist.current_song().title)

doubly_playlist.current = doubly_playlist.head

print("First song:", doubly_playlist.current_song().title)
doubly_playlist.previous_song()
print("After previous:", doubly_playlist.current_song().title)

print("\nTesting doubly linked playlist display:")

doubly_playlist.display_playlist()

print("\nTesting doubly linked playlist duration:")

print("Total duration:", doubly_playlist.total_duration(), "seconds")

print("\nTesting doubly linked playlist reversal:")

print("Current song before reversing:", doubly_playlist.current_song().title)

doubly_playlist.reverse_playlist()
doubly_playlist.display_playlist()

print("Curent sng after reversing:", doubly_playlist.current_song().title)

print("\nTesting duplicate song ID in doubly linked playlist:")

try:
    doubly_playlist.add_song(song3)
except  ValueError as error:
    print("Error:", error)

print("\nTesting invalid position in doubly linked playlist:")

try:
    doubly_playlist.insert_song(-1, song4)
except IndexError as error:
    print("Error:", error)

print("\nTesting  circular linked playlist:")

circular_playlist = CircularLinkedPlaylist()

circular_playlist.add_song(song1)
circular_playlist.add_song(song2)
circular_playlist.add_song(song3)

print("Playlist size:", circular_playlist.size)
print("First song:", circular_playlist.head.song.title)
print("Last song:", circular_playlist.tail.song.title)
print("Last song points to first:", circular_playlist.tail.next == circular_playlist.head)

print("\nTesting circular playlist insertion:")

circular_playlist.insert_song(0, song4)
print("First song:", circular_playlist.head.song.title)

circular_playlist.insert_song(2, song5)

circular_playlist.insert_song(circular_playlist.size, song6)
print("Last song:", circular_playlist.tail.song.title)

print("Playlist size:", circular_playlist.size)
print("Last song points to first:", circular_playlist.tail.next == circular_playlist.head)

print("\nTesting circular playlist removal:")

print("Size before removal:", circular_playlist.size)
circular_playlist.remove_song(song2.song_id)

print("Playlist size:", circular_playlist.size)
print("Last song points to first:", circular_playlist.tail.next == circular_playlist.head)

print("\nTesting removal of first song:")

circular_playlist.remove_song(song4.song_id)

print("First song:", circular_playlist.head.song.title)
print("Playlist size:", circular_playlist.size)
print("Last song points to first:", circular_playlist.tail.next == circular_playlist.head) 

print("\nTesting removal of last song:")

circular_playlist.remove_song(song6.song_id)

print("Last song:", circular_playlist.tail.song.title)
print("Playlist size:", circular_playlist.size)
print("Last song points to first:", circular_playlist.tail.next == circular_playlist.head)

print("\nTesting removal of current song:")

print("Current song before removal:", circular_playlist.current.song.title)

circular_playlist.remove_song(circular_playlist.current.song.song_id)

print("Current song after removal:", circular_playlist.current.song.title)
print("Playlist size:", circular_playlist.size)

print("\nTesting removal from a single-song playlist:")

single_circular_playlist = CircularLinkedPlaylist()
single_circular_playlist.add_song(song1)

single_circular_playlist.remove_song(song1.song_id)

print("Playlist size:", single_circular_playlist.size)
print("Head:", single_circular_playlist.head)
print("Tail:", single_circular_playlist.tail)
print("Current:", single_circular_playlist.current)

print("\nTesting circular playlist test:")

search_results = circular_playlist.search_song("Shegye")

for song in search_results:
    print(song.title, "-", song.artist)

print("\nTesting circular playlist current song:")

print("Current song:", circular_playlist.current_song().title)

print("\nTesting circular playlist next song:")

circular_playlist.current = circular_playlist.tail

print("Current song:", circular_playlist.current_song().title)

next_result = circular_playlist.next_song()

print("After next:", next_result.title)

print("\nTesting circular playlist display:")

circular_playlist.display_playlist()

print("\nTesting circular playlist duration:")

print("Total duration:", circular_playlist.total_duration(), "seconds")

print("\nTesting circular playlist reversal:")

print("Current song before reversinr:", circular_playlist.current_song().title)

circular_playlist.reverse_playlist()
circular_playlist.display_playlist()

print("Current song after reversing:", circular_playlist.current_song().title)
print("Last song points to first:", circular_playlist.tail.next == circular_playlist.head)

print("\nTesting duplicate song ID in circular playlist:")

try:
    circular_playlist.add_song(song5)
except ValueError as error:
    print(error)

print("Print size:", circular_playlist.size)

print("\nTesting invalid position in circular position:")

try:
    circular_playlist.insert_song(-1, song1)
except IndexError as error:
    print(error)

print("Playlist size:", circular_playlist.size)

print("\nTesting empty circular playlist:")

empty_playlist = CircularLinkedPlaylist()

print("Current song:", empty_playlist.current_song())
print("Total duration:", empty_playlist.total_duration())
empty_playlist.next_song()
empty_playlist.display_playlist()
empty_playlist.remove_song(100)