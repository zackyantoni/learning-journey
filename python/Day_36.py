# copy dictionary

teman_teman = {
    "cup":"ucupppp",
    "tong":"otongggg",
    "dung":"dudunggg",
    "sep":"aseppppp"
}

friends = teman_teman.copy()

print(f"teman_teman : {teman_teman}\n")
print(f"friends : {friends}\n")

teman_teman["cup"]="ucup si kerennn"
print(f"teman_teman : {teman_teman}\n")
print(f"friends : {friends}\n")

# pop dictionary # mengambil data/menstransfer
data_Asep = friends.pop("sep")
print(f"data asep = {data_Asep}\n")
print(f"friends : {friends}\n")

# pop item dictionary
data_Terakhir = friends.popitem()
print(f"data Terakhir = {data_Terakhir}\n")
print(f"friends : {friends}\n")
