class SongNode:
    def __init__(self, title, artist):
        self.title = title
        self.artist = artist
        self.prev = None
        self.next = None


class Playlist:
    def __init__(self):
        self.head = None
        self.current = None

    def add_song(self, title, artist):
        new_song = SongNode(title, artist)

        if not self.head:
            self.head = new_song
            self.head.next = self.head
            self.head.prev = self.head
            self.current = self.head
            return

        tail = self.head.prev

        tail.next = new_song
        new_song.prev = tail
        new_song.next = self.head
        self.head.prev = new_song

    def remove_song(self, title):
        if not self.head:
            return

        temp = self.head
        while True:
            if temp.title == title:
                if temp.next == temp:
                    self.head = None
                    self.current = None
                    return

                temp.prev.next = temp.next
                temp.next.prev = temp.prev

                if temp == self.head:
                    self.head = temp.next

                if temp == self.current:
                    self.current = temp.next

                return

            temp = temp.next
            if temp == self.head:
                break

    def show_playlist(self):
        if not self.head:
            print("Playlist kosong")
            return

        temp = self.head
        i = 1
        while True:
            print(f"{i}. {temp.title} - {temp.artist}")
            temp = temp.next
            i += 1
            if temp == self.head:
                break

    def play_current(self):
        if self.current:
            print(f"Now Playing: {self.current.title} - {self.current.artist}")

    def next_song(self):
        if self.current:
            self.current = self.current.next
            self.play_current()

    def prev_song(self):
        if self.current:
            self.current = self.current.prev
            self.play_current()


# Testing
playlist = Playlist()

playlist.add_song("Song A", "Artist X")
playlist.add_song("Song B", "Artist Y")
playlist.add_song("Song C", "Artist Z")

playlist.show_playlist()

playlist.play_current()
playlist.next_song()
playlist.next_song()
playlist.next_song()  # loop

playlist.prev_song()

playlist.remove_song("Song B")
print("\nSetelah hapus Song B:")
playlist.show_playlist()

# tambahan : playlist,shuffle,sorting,simpan,load,playback
import random
import json

class SongNode:
    def __init__(self, title, artist):
        self.title = title
        self.artist = artist
        self.prev = None
        self.next = None


class Playlist:
    def __init__(self):
        self.head = None
        self.current = None

    # ========================
    # BASIC OPERATIONS
    # ========================
    def add_song(self, title, artist):
        new_song = SongNode(title, artist)

        if not self.head:
            self.head = new_song
            self.head.next = self.head
            self.head.prev = self.head
            self.current = self.head
            return

        tail = self.head.prev

        tail.next = new_song
        new_song.prev = tail
        new_song.next = self.head
        self.head.prev = new_song

    def remove_song(self, title):
        if not self.head:
            return

        temp = self.head
        while True:
            if temp.title == title:
                if temp.next == temp:
                    self.head = None
                    self.current = None
                    return

                temp.prev.next = temp.next
                temp.next.prev = temp.prev

                if temp == self.head:
                    self.head = temp.next

                if temp == self.current:
                    self.current = temp.next

                return

            temp = temp.next
            if temp == self.head:
                break

    def show_playlist(self):
        if not self.head:
            print("Playlist kosong")
            return

        temp = self.head
        i = 1
        while True:
            print(f"{i}. {temp.title} - {temp.artist}")
            temp = temp.next
            i += 1
            if temp == self.head:
                break

    def play_current(self):
        if self.current:
            print(f"Now Playing: {self.current.title} - {self.current.artist}")

    def next_song(self):
        if self.current:
            self.current = self.current.next
            self.play_current()

    def prev_song(self):
        if self.current:
            self.current = self.current.prev
            self.play_current()

    # ========================
    # HELPER: Convert to List
    # ========================
    def to_list(self):
        songs = []
        if not self.head:
            return songs

        temp = self.head
        while True:
            songs.append({"title": temp.title, "artist": temp.artist})
            temp = temp.next
            if temp == self.head:
                break

        return songs

    def rebuild_from_list(self, song_list):
        self.head = None
        self.current = None
        for song in song_list:
            self.add_song(song["title"], song["artist"])

    # ========================
    # SHUFFLE
    # ========================
    def shuffle_playlist(self):
        songs = self.to_list()
        random.shuffle(songs)
        self.rebuild_from_list(songs)
        print("Playlist telah di-shuffle.")

    # ========================
    # SORTING (by title)
    # ========================
    def sort_playlist(self):
        songs = self.to_list()
        songs.sort(key=lambda x: x["title"].lower())
        self.rebuild_from_list(songs)
        print("Playlist telah diurutkan berdasarkan judul lagu.")

    # ========================
    # SAVE & LOAD
    # ========================
    def save_to_file(self, filename="playlist.json"):
        songs = self.to_list()
        with open(filename, "w") as f:
            json.dump(songs, f, indent=4)
        print(f"Playlist disimpan ke {filename}")

    def load_from_file(self, filename="playlist.json"):
        try:
            with open(filename, "r") as f:
                songs = json.load(f)
                self.rebuild_from_list(songs)
                print(f"Playlist berhasil dimuat dari {filename}")
        except FileNotFoundError:
            print("File tidak ditemukan!")


# ========================
# TESTING PROGRAM
# ========================
if __name__ == "__main__":
    playlist = Playlist()

    playlist.add_song("Song C", "Artist Z")
    playlist.add_song("Song A", "Artist X")
    playlist.add_song("Song B", "Artist Y")

    print("\n=== Playlist Awal ===")
    playlist.show_playlist()

    print("\n=== Shuffle ===")
    playlist.shuffle_playlist()
    playlist.show_playlist()

    print("\n=== Sorting ===")
    playlist.sort_playlist()
    playlist.show_playlist()

    print("\n=== Simpan ke File ===")
    playlist.save_to_file()

    print("\n=== Load dari File ===")
    new_playlist = Playlist()
    new_playlist.load_from_file()
    new_playlist.show_playlist()

    print("\n=== Playback ===")
    new_playlist.play_current()
    new_playlist.next_song()
    new_playlist.prev_song()

# Playlist Gui (spotify Sederhana) - Python Tkinter
import tkinter as tk
from tkinter import filedialog
import json

class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Simple Playlist")

        self.playlist = Playlist()

        # Input
        self.title_entry = tk.Entry(root)
        self.title_entry.pack()

        self.artist_entry = tk.Entry(root)
        self.artist_entry.pack()

        tk.Button(root, text="Add Song", command=self.add_song).pack()
        tk.Button(root, text="Remove Song", command=self.remove_song).pack()

        # Listbox
        self.listbox = tk.Listbox(root, width=40)
        self.listbox.pack(pady=10)

        # Controls
        tk.Button(root, text="Prev", command=self.prev_song).pack(side=tk.LEFT, padx=5)
        tk.Button(root, text="Play", command=self.play).pack(side=tk.LEFT)
        tk.Button(root, text="Next", command=self.next_song).pack(side=tk.LEFT, padx=5)

        tk.Button(root, text="Shuffle", command=self.shuffle).pack(side=tk.LEFT, padx=5)
        tk.Button(root, text="Sort", command=self.sort).pack(side=tk.LEFT)

        tk.Button(root, text="Save", command=self.save).pack(side=tk.LEFT, padx=5)
        tk.Button(root, text="Load", command=self.load).pack(side=tk.LEFT)

        # Now Playing
        self.now_playing = tk.Label(root, text="Now Playing: -")
        self.now_playing.pack(pady=10)

    def refresh(self):
        self.listbox.delete(0, tk.END)
        for song in self.playlist.to_list():
            self.listbox.insert(tk.END, f"{song['title']} - {song['artist']}")

    def add_song(self):
        t = self.title_entry.get()
        a = self.artist_entry.get()
        if t and a:
            self.playlist.add_song(t, a)
            self.refresh()

    def remove_song(self):
        selected = self.listbox.get(tk.ACTIVE)
        if selected:
            title = selected.split(" - ")[0]
            self.playlist.remove_song(title)
            self.refresh()

    def play(self):
        if self.playlist.current:
            s = self.playlist.current
            self.now_playing.config(text=f"Now Playing: {s.title} - {s.artist}")

    def next_song(self):
        self.playlist.next_song()
        self.play()

    def prev_song(self):
        self.playlist.prev_song()
        self.play()

    def shuffle(self):
        self.playlist.shuffle_playlist()   
        self.refresh()

    def sort(self):
        self.playlist.sort_playlist()      
        self.refresh()

    def save(self):
        file = filedialog.asksaveasfilename(defaultextension=".json")
        if file:
            with open(file, "w") as f:
                json.dump(self.playlist.to_list(), f)

    def load(self):
        file = filedialog.askopenfilename(filetypes=[("JSON", "*.json")])
        if file:
            with open(file, "r") as f:
                songs = json.load(f)
                self.playlist.rebuild_from_list(songs)  
                self.refresh()


if __name__ == "__main__":
    root = tk.Tk()
    app = App(root)
    root.mainloop()


    # output :

# 1. Song A - Artist X
# 2. Song B - Artist Y
# 3. Song C - Artist Z
# Now Playing: Song A - Artist X
# Now Playing: Song B - Artist Y
# Now Playing: Song C - Artist Z
# Now Playing: Song A - Artist X
# Now Playing: Song C - Artist Z

# Setelah hapus Song B:
# 1. Song A - Artist X
# 2. Song C - Artist Z

# === Playlist Awal ===
# 1. Song C - Artist Z
# 2. Song A - Artist X
# 3. Song B - Artist Y

# === Shuffle ===
# Playlist telah di-shuffle.
# 1. Song A - Artist X
# 2. Song B - Artist Y
# 3. Song C - Artist Z

# === Sorting ===
# Playlist telah diurutkan berdasarkan judul lagu.
# 1. Song A - Artist X
# 2. Song B - Artist Y
# 3. Song C - Artist Z

# === Simpan ke File ===
# Playlist disimpan ke playlist.json

# === Load dari File ===
# Playlist berhasil dimuat dari playlist.json
# 1. Song A - Artist X
# 2. Song B - Artist Y
# 3. Song C - Artist Z

# === Playback ===
# Now Playing: Song A - Artist X
# Now Playing: Song B - Artist Y
# Now Playing: Song A - Artist X

# Playlist telah di-shuffle.
# Playlist telah diurutkan berdasarkan judul lagu.