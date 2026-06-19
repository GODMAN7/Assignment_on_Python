songs = [("Fire", "Theophilus Sunday", 375, "Gospel"),
    ("Heart's Cry", "Theophilus Sunday", 340, "Gospel"),
    ("Mercy", "Dunsin Oyekan", 440, "Gospel"),
    ("Elohim", "Dunsin Oyekan", 365, "Gospel"),
    ("Amen", "Dunsin Oyekan", 170, "Gospel"),
    ("Awesome God", "Rich Mullins", 185, "Contemporary Christian"),
    ("Sometimes By Step", "Rich Mullins", 293, "Contemporary Christian"),
    ("Hold Me Jesus", "Rich Mullins", 182, "Contemporary Christian"),
    ("What A Beautiful Name", "Hillsong Worship", 238, "Contemporary Worship"),
    ("Mighty To Save", "Hillsong Worship", 410, "Contemporary Worship")]

total_seconds = 0
for song in songs:
 total_seconds += song[2]

hours = total_seconds // 3600
minutes = (total_seconds % 3600) // 60
seconds = total_seconds % 60
print(f"total duration = {hours:02d},{minutes:02d},{seconds:02d}")

genres = set()
for song in songs:
  genres.add(song[3])
  print("unique song genres", genres)
  print("number of unique song genres", len(genres))

longest = songs[0]
shortest = songs[0]
for song in songs:
    if song[2] > longest[2]:
        longest = song
    if song[2] < shortest[2]:
        shortest = song
print("Longest track:", longest)
print("Shortest track:", shortest)

print("Songs over 3 minutes:")
for song in songs:
    if song[2] > 180:
        print(" -", song[0], f"({song[2]}s)")

artists = []
for song in songs:
    artists.append(song[1])
unique_artists = set(artists)

print("Songs per artist:")
for artist in unique_artists:
    count = artists.count(artist)
    print(f" - {artist}: {count}")