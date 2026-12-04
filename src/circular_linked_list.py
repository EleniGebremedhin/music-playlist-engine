class Node:
    def __init__(self, song):
        self.song = song
        self.next = None

class CirculaLinkedPlaylist:
    def __init__(self):
        self.head = None
        self.tail = None
        self.current = None
        self.size = 0

    def add_song(self, song):
        current_node = self.head

        if self.head is not None:
            while True:
                if current_node.song.song_id == song.song_id:
                    raise ValueError("A song with this ID already exists.")

                current_node = current_node.next

                if current_node == self.head:
                    break
        new_node = Node(song)

        if current_node is None:
            self.head = new_node
            self.tail = new_node
            self.current = new_node
            new_node.next = self.head
        else:
            self.tail.next = new_node
            self.tail = new_node
            self.tail.next = self.head

        self.size += 1
