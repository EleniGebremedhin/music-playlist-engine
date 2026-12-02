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
  