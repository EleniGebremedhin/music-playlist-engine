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
