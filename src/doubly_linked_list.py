class Node:
    def __init__(self, song):
        self.song = song
        self.next = None
        self.previous = None

class DoublyLinkedPlaylist: 
    def __init__(self):
        self.head = None
        self.tail = None
        self.current = None
        self.size = 0

    def add_song(self, song): 
        current_node = self.head
        while current_node is not None:
            if current_node.song.song_id == song.song_id:
                raise ValueError("A song with this ID already exists.")
            current_node = current_node.next
        new_node = Node(song)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
            self.current = new_node
        else:
            new_node.previous = self.tail
            self.tail.next = new_node
            self.tail = new_node
        self.size += 1

    def insert_song(self, position, song):
        if not isinstance(position, int) or isinstance(position, bool) :
            raise TypeError("Position must be an integer.")
        if position < 0 or position > self.size:
            raise IndexError("Invalid playlist position.")
        
        current_node = self.head
        
        while current_node is not None:
            if current_node.song.song_id == song.song_id:
                raise ValueError("A song with this ID already exists.")
            current_node = current_node.next

        new_node = Node(song)

        if position == 0:
            new_node.next = self.head
            if self.head is not None:
                self.head.previous = new_node
            else:
                self.tail = new_node

            self.head = new_node
            if self.current is None:
                self.current = new_node

        elif position == self.size:
            new_node.previous = self.tail
            self.tail.next = new_node
            self.tail = new_node

        else:
            current_node = self.head
            for _ in range(position):
                current_node = current_node.next
            previous_node = current_node.previous
            
            new_node.previous = previous_node
            new_node.next = current_node
           
            previous_node.next = new_node
            current_node.previous = new_node
        self.size += 1

    def remove_song(self, song_id):
        if self.head is None:
            print("The playlist is empty.")
            return

        current_node = self.head

        while current_node is not None:
            if current_node.song.song_id == song_id:
                break
            current_node = current_node.next
        if current_node is None:
            print("song not found")
            return
        next_node = current_node.next
        previous_node = current_node.previous

        if previous_node is None:
            self.head =  next_node
        else:
            previous_node.next = next_node

        if next_node is None:
            self.tail = previous_node
        else:
            next_node.previous = previous_node

        if current_node == self.current:
            if next_node is not None:
                self.current = next_node
            else:
                self.current = previous_node

        if self.head is None:
            self.tail = None
            self.current = None

        self.size -= 1

    def current_song(self):
        if self.current is None:
            return None
        return self.current.song

    def search_song(self, title):
        matches  = []
        current_node = self.head

        while current_node is not None:
            if current_node.song.title.lower() == title.lower():
                matches.append(current_node.song)

            current_node = current_node.next

        return matches

    def next_song(self):
        if self.current is None:
            print("The playlist is empty.")
            return None

        if self.current.next is None:
            print("You are at the end of the playlist.")
            return self.current.song

        self.current = self.current.next

        return self.current.song

    def previous_song(self):
        if self.current is None:
            print("The playlist is empty.")
            return None

        if self.current.previous is None:
            print("You are at the Beginning of the playlist.")
            return self.current.song

        self.current = self.current.previous

        return self.current.song

    def display_playlist(self):
        if self.head is None:
            print("The playlist is empty.")
            return

        current_node = self.head

        while current_node is not None:
            print(current_node.song.title)
            current_node = current_node.next

    def total_duration(self):
        total = 0
        current_node = self.head

        while current_node is not None:
            total += current_node.song.duration
            current_node = current_node.next

        return total

    def reverse_playlist(self):
        current_node = self.head

        while current_node is not None:
            next_node = current_node.next

            current_node.next = current_node.previous
            current_node.previous = next_node

            current_node = next_node
        old_head = self.head
        self.head = self.tail
        self.tail = old_head
