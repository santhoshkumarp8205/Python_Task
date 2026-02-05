"""
A music app stores the last 5 songs played by a user. How would you store these songs and print
them one by one?
"""
songs = []

while True:
    song = input("enter your song name: ")
    songs.append(song)
    if len(songs) == 5:
        break
for i,n in enumerate(songs):
    print(i+1,n)



