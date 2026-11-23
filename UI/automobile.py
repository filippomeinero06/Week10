class Automobile:
    def __init__(self, t, m, c):
        self._targa = t
        self._modello = m
        self._colore = c

    def __str__(self):
        print(str(self._targa))
        print(str(self._modello))
        print(str(self._colore))

    # Serve questo metodo per poter usare Automobile como nodo di un grafo
    def __hash__(self):
        return hash(self._targa)    # Si sceglie l'attributo identificativo