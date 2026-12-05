from src.song import Song
from src.singly_linked_list import SinglyLinkedPlaylist
from src.doubly_linked_list import DoublyLinkedPlaylist
from src.circular_linked_list import CircularLinkedPlaylist
from contextlib import redirect_stdout
from io import StringIO

song1 = Song(101, "Merkeb", "Tedros Kasahun", "Ethiorica", 263)
song2 = Song(102, "Dastal", "Tedros Kasahun", "Ethiorica", 270)
song3 = Song(103, "Zetsedal", "Tedros Kasahun", "Ethiorica", 320)

def test_singly_add_song():
    playlist = SinglyLinkedPlaylist()

    playlist.add_song(song1)
    playlist.add_song(song2)
    playlist.add_song(song3)

    assert playlist.size == 3
    assert playlist.head.song.title == "Merkeb"
    assert playlist.tail.song.title == "Zetsedal"
    assert playlist.tail.next is None

def test_singly_insert_song():
    playlist = SinglyLinkedPlaylist()

    playlist.add_song(song1)
    playlist.add_song(song3)
    playlist.insert_song(1, song2)

    assert playlist.size == 3
    assert playlist.head.song.title == "Merkeb"
    assert playlist.head.next.song.title == "Dastal"
    assert playlist.tail.song.title == "Zetsedal"

def test_singly_remove_song():
    playlist = SinglyLinkedPlaylist()

    playlist.add_song(song1)
    playlist.add_song(song2)
    playlist.add_song(song3)

    playlist.remove_song(102)

    assert playlist.size == 2
    assert playlist.head.song.title == "Merkeb"
    assert playlist.head.next.song.title == "Zetsedal"
    assert playlist.tail.song.title == "Zetsedal"

def test_singly_search_song():
    playlist = SinglyLinkedPlaylist()

    playlist.add_song(song1)
    playlist.add_song(song2)
    playlist.add_song(song3)

    result = playlist.search_song("dastal")

    assert len(result) == 1
    assert result[0].title == "Dastal"

def test_singly_navigation():
    playlist = SinglyLinkedPlaylist()

    playlist.add_song(song1)
    playlist.add_song(song2)
    playlist.add_song(song3)

    assert playlist.current_song().title == "Merkeb"

    playlist.next_song()
    assert playlist.current_song().title == "Dastal"

    playlist.next_song()
    assert playlist.current_song().title == "Zetsedal"

def test_singly_navigation_boundary():
    playlist = SinglyLinkedPlaylist()

    playlist.add_song(song1)
    playlist.add_song(song2)
    playlist.add_song(song3)

    playlist.next_song()
    playlist.next_song()

    playlist.next_song()

    assert playlist.current_song().title == "Zetsedal"

def test_singly_total_duration():
    playlist = SinglyLinkedPlaylist()

    playlist.add_song(song1)
    playlist.add_song(song2)
    playlist.add_song(song3)

    assert playlist.total_duration() == 853

def test_singly_reverse_playlist():
    playlist = SinglyLinkedPlaylist()

    playlist.add_song(song1)
    playlist.add_song(song2)
    playlist.add_song(song3)

    playlist.reverse_playlist()

    assert playlist.current_song().title == "Merkeb"
    assert playlist.head.song.title == "Zetsedal"
    assert playlist.head.next.song.title == "Dastal"
    assert playlist.tail.song.title == "Merkeb"
    assert playlist.tail.next is None

def test_doubly_add_song():
    playlist = DoublyLinkedPlaylist()

    playlist.add_song(song1)
    playlist.add_song(song2)
    playlist.add_song(song3)

    assert playlist.size == 3
    assert playlist.head.song.title == "Merkeb"
    assert playlist.tail.song.title == "Zetsedal"
    assert playlist.head.previous is None
    assert playlist.tail.next is None
    assert playlist.head.next.previous == playlist.head

def test_doubly_insert_song():
    playlist = DoublyLinkedPlaylist()

    playlist.add_song(song1)
    playlist.add_song(song3)
    playlist.insert_song(1, song2)

    assert playlist.size == 3
    assert playlist.head.song.title == "Merkeb"
    assert playlist.head.next.song.title == "Dastal"
    assert playlist.tail.song.title == "Zetsedal"
    assert playlist.head.next.previous == playlist.head
    assert playlist.tail.previous.song.title == "Dastal"

def test_doubly_remove_song():
    playlist = DoublyLinkedPlaylist()

    playlist.add_song(song1)
    playlist.add_song(song2)
    playlist.add_song(song3)

    playlist.remove_song(102)

    assert playlist.size == 2
    assert playlist.head.song.title == "Merkeb"
    assert playlist.tail.song.title == "Zetsedal"
    assert playlist.head.next.previous == playlist.head
    assert playlist.tail.previous.song.title == "Merkeb"

def test_doubly_search_song():
    playlist = DoublyLinkedPlaylist()

    playlist.add_song(song1)
    playlist.add_song(song2)
    playlist.add_song(song3)

    result = playlist.search_song("dastal")

    assert len(result) == 1
    assert result[0].title == "Dastal"

def test_doubly_navigation():
    playlist = DoublyLinkedPlaylist()

    playlist.add_song(song1)
    playlist.add_song(song2)
    playlist.add_song(song3)

    assert playlist.current_song().title == "Merkeb"

    playlist.next_song()
    assert playlist.current_song().title == "Dastal"

    playlist.previous_song()
    assert playlist.current_song().title == "Merkeb"

def test_doubly_navigation_boundary():
    playlist = DoublyLinkedPlaylist()

    playlist.add_song(song1)
    playlist.add_song(song2)
    playlist.add_song(song3)

    playlist.previous_song()
    assert playlist.current_song().title == "Merkeb"

    playlist.next_song()
    playlist.next_song()

    assert playlist.current_song().title == "Zetsedal"

    playlist.next_song()
    assert playlist.current_song().title == "Zetsedal"

def test_doubly_total_duration():
    playlist = DoublyLinkedPlaylist()

    playlist.add_song(song1)
    playlist.add_song(song2)
    playlist.add_song(song3)

    assert playlist.total_duration() == 853

def test_doubly_reverse_playlist():
    playlist = DoublyLinkedPlaylist()

    playlist.add_song(song1)
    playlist.add_song(song2)
    playlist.add_song(song3)

    playlist.reverse_playlist()

    assert playlist.current_song().title == "Merkeb"
    assert playlist.head.song.title == "Zetsedal"
    assert playlist.head.next.song.title == "Dastal"
    assert playlist.tail.song.title == "Merkeb"
    assert playlist.head.previous is None
    assert playlist.tail.next is None
    assert playlist.head.next.previous == playlist.head
    assert playlist.tail.previous.song.title == "Dastal"

def test_circular_add_song():
    playlist = CircularLinkedPlaylist()

    playlist.add_song(song1)
    playlist.add_song(song2)
    playlist.add_song(song3)

    assert playlist.size == 3
    assert playlist.head.song.title == "Merkeb"
    assert playlist.tail.song.title == "Zetsedal"
    assert playlist.tail.next == playlist.head

def test_circular_insert_song():
    playlist = CircularLinkedPlaylist()

    playlist.add_song(song1)
    playlist.add_song(song3)
    playlist.insert_song(1, song2)

    assert playlist.size == 3
    assert playlist.head.song.title == "Merkeb"
    assert playlist.head.next.song.title == "Dastal"
    assert playlist.tail.song.title == "Zetsedal"
    assert playlist.tail.next == playlist.head

def test_circular_remove_song():
    playlist = CircularLinkedPlaylist()

    playlist.add_song(song1)
    playlist.add_song(song2)
    playlist.add_song(song3)

    playlist.remove_song(102)

    assert playlist.size == 2
    assert playlist.head.song.title == "Merkeb"
    assert playlist.tail.song.title == "Zetsedal"
    assert playlist.tail.next == playlist.head
    assert playlist.head.next == playlist.tail

def test_circular_search_song():
    playlist = CircularLinkedPlaylist()

    playlist.add_song(song1)
    playlist.add_song(song2)
    playlist.add_song(song3)

    result = playlist.search_song("dastal")

    assert len(result) == 1
    assert result[0].title == "Dastal"

def test_circular_navigation():
    playlist = CircularLinkedPlaylist()

    playlist.add_song(song1)
    playlist.add_song(song2)
    playlist.add_song(song3)

    assert playlist.current_song().title == "Merkeb"

    playlist.next_song()
    assert playlist.current_song().title == "Dastal"

    playlist.next_song()
    assert playlist.current_song().title == "Zetsedal"

    playlist.next_song()
    assert playlist.current_song().title == "Merkeb"

def test_circular_display_once():
    playlist = CircularLinkedPlaylist()

    playlist.add_song(song1)
    playlist.add_song(song2)
    playlist.add_song(song3)

    output = StringIO()

    with redirect_stdout(output):
        playlist.display_playlist()

    result = output.getvalue()

    assert result.count("Merkeb") == 1
    assert result.count("Dastal") == 1
    assert result.count("Zetsedal") == 1

def test_circular_total_duration():
    playlist = CircularLinkedPlaylist()

    playlist.add_song(song1)
    playlist.add_song(song2)
    playlist.add_song(song3)

    assert playlist.total_duration() == 853

def test_circular_reverse_playlist():
    playlist = CircularLinkedPlaylist()

    playlist.add_song(song1)
    playlist.add_song(song2)
    playlist.add_song(song3)

    playlist.reverse_playlist()

    assert playlist.head.song.title == "Zetsedal"
    assert playlist.head.next.song.title == "Dastal"
    assert playlist.tail.song.title == "Merkeb"
    assert playlist.tail.next == playlist.head
    assert playlist.current_song().title == "Merkeb"

def test_circular_remove_current_song():
    playlist = CircularLinkedPlaylist()

    playlist.add_song(song1)
    playlist.add_song(song2)
    playlist.add_song(song3)

    playlist.remove_song(101)

    assert playlist.size == 2
    assert playlist.current_song().title == "Dastal"
    assert playlist.head.song.title == "Dastal"
    assert playlist.tail.next == playlist.head

def test_circular_remove_only_song():
    playlist = CircularLinkedPlaylist()

    playlist.add_song(song1)
    playlist.remove_song(101)

    assert playlist.size == 0
    assert playlist.head is None
    assert playlist.tail is None
    assert playlist.current is None

def test_circular_duplicate_song_id():
    playlist = CircularLinkedPlaylist()

    playlist.add_song(song1)
    playlist.add_song(song2)

    try:
        playlist.add_song(Song(101, "Enchewet", "Tamrat Desta", "Deju", 200))
    except ValueError:
        pass
    else:
        raise AssertionError("Duplicate song ID was accepted.")

    assert playlist.size == 2
    assert playlist.head.song.title == "Merkeb"
    assert playlist.tail.song.title == "Dastal"

def test_circular_invalid_position():
    playlist = CircularLinkedPlaylist()

    playlist.add_song(song1)
    playlist.add_song(song2)

    try:
        playlist.insert_song(-1, song3)
    except IndexError:
        pass
    else:
        raise AssertionError("Invalid position was accepted.")

    assert playlist.size == 2
    assert playlist.head.song.title == "Merkeb"
    assert playlist.tail.song.title == "Dastal"

def test_circular_empty_playlist():
    playlist = CircularLinkedPlaylist()

    assert playlist.size == 0
    assert playlist.head is None
    assert playlist.tail is None
    assert playlist.current_song() is None
    assert playlist.total_duration() == 0

    playlist.next_song()
    playlist.display_playlist()
    playlist.remove_song(101)

    assert playlist.size == 0

def test_singly_remove_current_song():
    playlist = SinglyLinkedPlaylist()

    playlist.add_song(song1)
    playlist.add_song(song2)
    playlist.add_song(song3)

    playlist.remove_song(101)

    assert playlist.size == 2
    assert playlist.current_song().title == "Dastal"
    assert playlist.head.song.title == "Dastal"
    assert playlist.tail.song.title == "Zetsedal"

def test_singly_remove_only_song():
    playlist = SinglyLinkedPlaylist()

    playlist.add_song(song1)
    playlist.remove_song(101)

    assert playlist.size == 0
    assert playlist.head is None
    assert playlist.tail is None
    assert playlist.current is None

def test_singly_duplicate_song_id():
    playlist = SinglyLinkedPlaylist()

    playlist.add_song(song1)
    playlist.add_song(song2)

    try:
        playlist.add_song(Song(101, "New Title", "Artist", "Album", 200))
    except ValueError:
        pass
    else:
        raise AssertionError("Duplicate song ID was accepted.")

    assert playlist.size == 2

def test_singly_invalid_position():
    playlist = SinglyLinkedPlaylist()

    playlist.add_song(song1)
    playlist.add_song(song2)

    try:
        playlist.insert_song(-1, song3)
    except IndexError:
        pass
    else:
        raise AssertionError("Invalid position was accepted.")

    assert playlist.size == 2
    assert playlist.head.song.title == "Merkeb"
    assert playlist.tail.song.title == "Dastal"

def test_singly_empty_playlist():
    playlist = SinglyLinkedPlaylist()

    assert playlist.size == 0
    assert playlist.head is None
    assert playlist.tail is None
    assert playlist.current_song() is None
    assert playlist.total_duration() == 0

    playlist.next_song()
    playlist.display_playlist()
    playlist.remove_song(101)

    assert playlist.size == 0

def test_doubly_remove_current_song():
    playlist = DoublyLinkedPlaylist()

    playlist.add_song(song1)
    playlist.add_song(song2)
    playlist.add_song(song3)

    playlist.remove_song(101)

    assert playlist.size == 2
    assert playlist.current_song().title == "Dastal"
    assert playlist.head.song.title == "Dastal"
    assert playlist.tail.song.title == "Zetsedal"
    assert playlist.head.previous is None
    assert playlist.tail.next is None

def test_doubly_remove_only_song():
    playlist = DoublyLinkedPlaylist()

    playlist.add_song(song1)
    playlist.remove_song(101)

    assert playlist.size == 0
    assert playlist.head is None
    assert playlist.tail is None
    assert playlist.current is None

def test_doubly_duplicate_song_id():
    playlist = DoublyLinkedPlaylist()

    playlist.add_song(song1)
    playlist.add_song(song2)

    try:
        playlist.add_song(Song(101, "New Title", "Artist", "Album", 200))
    except ValueError:
        pass
    else:
        raise AssertionError("Duplicate song ID was accepted.")

    assert playlist.size == 2

def test_doubly_invalid_position():
    playlist = DoublyLinkedPlaylist()

    playlist.add_song(song1)
    playlist.add_song(song2)

    try:
        playlist.insert_song(-1, song3)
    except IndexError:
        pass
    else:
        raise AssertionError("Invalid position was accepted.")

    assert playlist.size == 2
    assert playlist.head.song.title == "Merkeb"
    assert playlist.tail.song.title == "Dastal"

def test_doubly_empty_playlist():
    playlist = DoublyLinkedPlaylist()

    assert playlist.size == 0
    assert playlist.head is None
    assert playlist.tail is None
    assert playlist.current_song() is None
    assert playlist.total_duration() == 0

    playlist.next_song()
    playlist.previous_song()
    playlist.display_playlist()
    playlist.remove_song(101)

    assert playlist.size == 0

test_singly_add_song()
print("Singly linked add song test passed!")

test_singly_insert_song()
print("Singly linked insert song test passed!")

test_singly_remove_song()
print("Singly linked remove song test passed!")

test_singly_search_song()
print("Singly linked search song test passed!")

test_singly_navigation()
print("Singly linked navigation test passed!")

test_singly_navigation_boundary()
print("Singly linked navigation boundary test passed!")

test_singly_total_duration()
print("Singly linked total duration test passed!")

test_singly_reverse_playlist()
print("Singly linked reverse playlist test passed!")

test_doubly_add_song()
print("Doubly linked add song test passed!")

test_doubly_insert_song()
print("Doubly linked insert song test passed!")

test_doubly_remove_song()
print("Doubly linked remove song test passed!")

test_doubly_search_song()
print("Doubly linked search song test passed!")

test_doubly_navigation()
print("Doubly linked navigation test passed!")

test_doubly_navigation_boundary()
print("Doubly linked navigation boundary test passed!")

test_doubly_total_duration()
print("Doubly linked total duration test passed!")

test_doubly_reverse_playlist()
print("Doubly linked reverse playlist test passed!")

test_circular_add_song()
print("Circular linked add song test passed!")

test_circular_insert_song()
print("Circular linked insert song test passed!")

test_circular_remove_song()
print("Circular linked remove song test passed!")

test_circular_search_song()
print("Circular linked search song test passed!")

test_circular_navigation()
print("Circular linked navigation test passed!")

test_circular_display_once()
print("Circular linked display test passed!")

test_circular_total_duration()
print("Circular linked total duration test passed!")

test_circular_reverse_playlist()
print("Circular linked reverse playlist test passed!")

test_circular_remove_current_song()
print("Circular linked remove current song test passed!")

test_circular_remove_only_song()
print("Circular linked remove only song test passed!")

test_circular_duplicate_song_id()
print("Circular linked duplicate song ID test passed!")

test_circular_invalid_position()
print("Circular linked invalid position test passed!")

test_circular_empty_playlist()
print("Circular linked empty playlist test passed!")

test_singly_remove_current_song()
print("Singly linked remove current song test passed!")

test_singly_remove_only_song()
print("Singly linked remove only song test passed!")

test_singly_duplicate_song_id()
print("Singly linked duplicate song ID test passed!")

test_singly_invalid_position()
print("Singly linked invalid position test passed!")

test_singly_empty_playlist()
print("Singly linked empty playlist test passed!")

test_doubly_remove_current_song()
print("Doubly linked remove current song test passed!")

test_doubly_remove_only_song()
print("Doubly linked remove only song test passed!")

test_doubly_duplicate_song_id()
print("Doubly linked duplicate song ID test passed!")

test_doubly_invalid_position()
print("Doubly linked invalid position test passed!")

test_doubly_empty_playlist()
print("Doubly linked empty playlist test passed!")