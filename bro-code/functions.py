def greet(first_name, last_name):
    print(f"Hi {first_name} {last_name}")
    print("Welcome aboard")


greet("jaki", "antoni")


def salam(nama):
    print(f"hi {nama}")


def salam_sapa(nama):
    return f"Hi {nama}"


pesan = salam_sapa("jaki")
print(pesan)
