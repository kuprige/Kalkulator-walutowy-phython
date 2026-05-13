Plik CSV generowany jest w osobnym skrypcie, ponieważ aplikacja Flask nie powinna tworzyć plików przy każdym odświeżeniu strony



Odpowiedzi na pytania z zadania
1.Czy można „zapiklować” więcej niż jeden obiekt bez opakowywania ich w kontener?
Tak.  
Można wykonać wiele wywołań pickle.dump() do tego samego pliku.
Każde wywołanie zapisuje jeden obiekt, a pickle.load() odczytuje je w tej samej kolejności.

2.Czy mogę „zapiklować” instancję klasy?
Tak.  
Pickle potrafi serializować instancje klas, o ile klasa jest zdefiniowana na najwyższym poziomie modułu i Python może ją zaimportować podczas odczytu.

3.Czy używanie pickle jest zawsze bezpieczne? 
Nie.
Pickle nie jest bezpieczny.
Pliki .pkl mogą zawierać dowolny kod, który zostanie wykonany podczas pickle.load().
Dlatego:
nie wolno odczytywać pickle z nieznanych źródeł,
pickle nie nadaje się do wymiany danych między użytkownikami,jest przeznaczony wyłącznie do zaufanych środowisk.