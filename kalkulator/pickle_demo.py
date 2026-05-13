import pickle

lista = [1, 2, 3]
slownik = {"a": 10, "b": 20}
tekst = "Hello world"
liczba = 123.45

class Osoba:
    def __init__(self, imie):
        self.imie = imie

    def __repr__(self):
        return f"Osoba(imie={self.imie})"

osoba = Osoba("Monika")

with open("dane.pkl", "wb") as f:
    pickle.dump(lista, f)
    pickle.dump(slownik, f)
    pickle.dump(tekst, f)
    pickle.dump(liczba, f)
    pickle.dump(osoba, f)

with open("dane.pkl", "rb") as f:
    print(pickle.load(f))
    print(pickle.load(f))
    print(pickle.load(f))
    print(pickle.load(f))
    print(pickle.load(f))
