class Node:
    def __init__(self, song):
        self.song = song
        self.next = None

class CircularLinkedPlaylist:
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

    def insert_song(self, position, song):
        if not isinstance(position, int) or isinstance(position, bool):
            raise TypeError("Position must be an integer.")

        if position < 0 or position > self.size:
            raise IndexError("Invalide playlist position.")

        if self.head is not None:
            current_node = self.head

            while True:
                if current_node.song.song_id == song.song_id:
                    raise ValueError("A song with this ID already exists.")

                current_node = current_node.next

                if current_node == self.head:
                    break

        new_node = Node(song)

        if position == 0:
            if self.head is None:
                 self.head = new_node
                 self.current = new_node
                 new_node.next = self.head
            else:
                 new_node.next = self.head
                 self.head = new_node
                 self.tail.next = self.head
        elif position == self.size:
            new_node.next = self.head
            self.tail.next = new_node
            self.tail = new_node
        else:
            current_node = self.head

            for _ in range(position - 1):
                current_node = current_node.next

            new_node.next = current_node.next
            current_node.next = new_node

        self.size += 1

    def remove_song(self, song_id):
        if self.head is None:
            print("The playlist is empty.")
            return

        current_node = self.head
        previous_node = self.tail

        while True:
            if current_node.song.song_id == song_id:
                break

            previous_node = current_node
            current_node = current_node.next

            if current_node == self.head:
                print("Song not found.")
                return

        next_node = current_node.next

        if self.head == self.tail:
            self.head = None
            self.tail = None
            self.current = None
        else:
            previous_node.next = next_node

            if current_node == self.head:
                self.head = next_node
            if current_node == self.tail:
                self.tail = previous_node

            self.tail.next = self.head

            if current_node == self.current:
                self.current = next_node

        self.size -= 1

    def search_song(self,title):
        matches = []

        if self.head is None:
            return matches

        current_node = self.head

        while True:
            if current_node.song.title.lower() == title.lower():
                matches.append(current_node.song)

            current_node = current_node.next

            if current_node == self.head:
                break

        return matches

    def current_song(self):
        if self.current is None:
            return None

        return self.current.song

    def next_song(self):
        if self.current is None:
            print("The playlist is empty.")
            return None

        self.current = self.current.next

        return self.current_song()

    def display_playlist(self):
        if self.head is None:
            print("The playlist is empty.")
            return

        current_node = self.head

        while True:
            print(current_node.song.title)

            current_node = current_node.next

            if current_node == self.head:
                break

    def total_duration(self):
        total = 0

        if self.head is None:
            return total

        current_node = self.head

        while True:
            total += current_node.song.duration

            current_node = current_node.next

            if current_node == self.head:
                break

        return total

    def reverse_playlist(self):
        if self.head is None or self.head == self.tail:
            return
       
        previous_node = self.tail
        current_node = self.head

        while True:
            next_node = current_node.next
            current_node.next = previous_node
            previous_node = current_node
            current_node = next_node

            if current_node ==self.head:
                break

        old_head = self.head
        self.head = self.tail
        self.tail = old_head

        self.tail.next = self.head
        

        
            

