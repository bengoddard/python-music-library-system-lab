class Song:
    count = 0
    genres = set()
    artists = set()
    genre_count = {}
    artist_count = {}
    def __init__(self, name, artist, genre):
        self.name = name
        self.artist = artist
        self.genre = genre
        Song.add_song_to_count()
        Song.add_to_genres(genre)
        Song.add_to_artists(artist)
        Song.add_to_genre_count(genre)
        Song.add_to_artist_count(artist)

    @classmethod
    def add_song_to_count(cls):
        cls.count += 1
        print(f"Total Songs (count): {Song.count}")
    @classmethod
    def add_to_genres(cls, genre):
        cls.genres.add(genre)
        print(f"Unique Genres: {Song.genres}")
    @classmethod
    def add_to_artists(cls, artist):
        cls.artists.add(artist)
        print(f"Unique Artists: {Song.artists}")
    @classmethod
    def add_to_genre_count(cls, genre):
        current_count = cls.genre_count.get(genre, 0)
        cls.genre_count[genre] = current_count + 1
        print(f"Genre Counts: {Song.genre_count}")
    @classmethod
    def add_to_artist_count(cls, artist):
        current_count = cls.artist_count.get(artist, 0)
        cls.artist_count[artist] = current_count + 1
        print(f"Artist Counts: {Song.artist_count}")

song_a = Song("Heat Waves", "Glass Animals", "Indie Pop")
song_b = Song("As It Was", "Harry Styles", "Pop")
song_c = Song("Heat Waves (Again)", "Glass Animals", "Indie Pop")


