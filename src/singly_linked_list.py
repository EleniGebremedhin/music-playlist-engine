class Node:
    def __init__(self, song):
        self.song = song
        self.next = None

class SinglyLinkedPlaylist:
    def __init__(self):
        self.head = None
        self.tail = None
        self.current = None
        self.size = 0
    def add_song(self, song):
        # check wthether the song ID already exists
        current_node = self.head
        while  current_node is not None:
            if current_node.song.song_id == song.song_id:
                raise ValueError("A song with this ID already exists.")
            
            current_node = current_node.next
        # creat a new Node
        new_node = Node(song)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
            self.current = new_node
        else:
            self.tail.next =new_node
            self.tail = new_node
        self.size += 1

    def insert_song(self, position, song):
        # Check whether the position is valid
        if not isinstance(position, int) or isinstance(position, bool):
            raise TypeError("Postion must be an integer.")
        if position < 0 or position > self.size:
            raise IndexError("Invalid playlist position.")
        # Check for duplicate song 
        current_node = self.head

        while current_node is not None:
            if current_node.song.song_id == song.song_id:
                raise ValueError("A song with this ID already exists.")
            current_node = current_node.next
        # Creat a new node 
        new_node = Node(song)

        # Insert at the beginning
        if position == 0:
            new_node.next = self.head
            self.head = new_node

            if self.tail is None:
                self.tail = new_node
                self.current = new_node

        # Insert at the end
        elif position == self.size:
            self.tail.next = new_node
            self.tail = new_node

        # Insert in the middle
        else:
            current_node = self.head
            for i in range(position -1):
                current_node = current_node.next
            new_node.next = current_node.next
            current_node.next = new_node

        self.size += 1

    def remove_song(self, song_id):
        # Check if the playlist is empty
        if self.head is None:
            print("The playlist is empty.")
            return

        current_node = self.head
        previous_node = None

        # Find the song
        while current_node is not None:
            if current_node.song.song_id == song_id:
                break
            previous_node = current_node
            current_node = current_node.next

        # If th song was not found
        if current_node is None:
            print("Song not found.")
            return

        # Save next and previous nodes 
        next_node = current_node.next
        # If the first song is being removed
        if previous_node is None:
            self.head = next_node
        else:
            previous_node.next = next_node

        # If the last song is being removed
        if current_node == self.tail:
            self.tail = previous_node

        # Update the current song if necessary
        if current_node == self.current:
            if next_node is not None:
                self.current = next_node
            else:
                self.current = previous_node

        # Clear references if the playlist becams empty
        if self.head is None:
            self.tail = None
            self.current = None

        self.size -= 1

    def search_song(self, title):
            matches = []
            current_node = self.head
    
            while current_node is not None:
                if current_node.song.title.lower() == title.lower():
                    matches.append(current_node.song)
    
                current_node = current_node.next
    
            return matches
    
    def current_song(self):
        if self.current is None:
            return None
        return self.current.song

    def next_song(self):
        if self.current is None:
            print("The playlist is empty.")
            return None
        if self.current.next is None:
            print("This is the end of the playlist.")
            return self.current.song
        self.current = self.current.next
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
        previous_node = None
        current_node = self.head
        self.tail = self.head
        while current_node is not None:
            next_node = current_node.next
            current_node.next = previous_node
            previous_node = current_node
            current_node = next_node
        self.head = previous_node
    


  