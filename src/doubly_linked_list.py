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