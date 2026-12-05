# Music Playlist Engine

## Project Description

This project is a Music Playlist Engine developed using Python. It demonstrates how linked lists can be used to organize and manage songs in a playlist.

The project implements three types of linked lists: singly linked, doubly linked, and circular linked lists.

## Data Structures

- **Singly Linked List:** Each song node points to the next song.
- **Doubly Linked List:** Each song node points to both the next and previous songs.
- **Circular Linked List:** The last song points back to the first song.

## Features

- Add and insert songs.
- Remove songs using their IDs.
- Search songs by title.
- Navigate through the playlist.
- Display all songs.
- Calculate total playlist duration.
- Reverse the playlist.
- Validate song information and prevent duplicate IDs.

## Project Structure

```text
Music-Playlist-Engine/
│
├── src/
│   ├── song.py
│   ├── singly_linked_list.py
│   ├── doubly_linked_list.py
│   └── circular_linked_list.py
│
├── tests/
│   ├── __init__.py
│   └── test_playlist.py
│
├── main.py
└── README.md
```

## How to Run

Make sure Python is installed.

Run the demonstration:

```bash
py main.py
```

Run the tests:

```bash
py -m tests.test_playlist
```

## Technologies Used

- Python
- Git and GitHub
- Visual Studio Code
