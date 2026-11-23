import networkx as nx
from database.DAO import DAO

class Model:
    def __init__(self):
        self.lista_luoghi = None
        self.dizionario_luoghi = {}

        self.grafo = nx.Graph() # Mi creo il grafo vuoto

    def get_luoghi(self):
        # Legge i luoghi dal DAO, se non già letti
        if self.lista_luoghi is None:
            self.lista_luoghi = DAO.read_all_luoghi()

        # Mi costruisco anche il dizionario, non si sa mai
        for luogo in self.lista_luoghi:
            self.dizionario_luoghi[luogo.id] = luogo

        return self.lista_luoghi


    def crea_grafo(self):
        nodi = self.get_luoghi()
        '''Modo 1'''
        # self.grafo.add_nodes_from(nodi)

        '''Modo 2'''
        for n in nodi:
            self.grafo.add_node(n)

        # Aggiungo i lati con 600x600 query (LENTISSIMO)
        '''
        for u in nodi:
            for v in nodi:
                if len(DAO.check_if_u_and_v_connected(u.id, v.id)) > 0:
                    # Aggiungi un arco tra u e v
                    # print(f"Esiste arco tra {u.id} e {v.id}")
                    self.grafo.add_edge(u, v)
                else:   # E' un grafo semplice (da testo), i nodi sono collegati da 0 o 1 archi
                    pass

        '''

        # Aggiungo i lati con 600 query per estrarre i vicini
        '''
        for u in nodi:
            # La query mi restituisce gli id dei nodi vicini
            id_vicini = DAO.read_all_vicini(u.id)

            for id_v in id_vicini:
                v = self.dizionario_luoghi[id_v]    # Ottengo il vicino
                self.grafo.add_edge(u, v)
        '''

        # Aggiungo i lati con una query soltanto, con la quale ottengo tutti i sentieri in un colpo solo
        sentieri = DAO.read_all_sentieri()
        for sentiero in sentieri:
            # Per poter costruire il lato mi servono dei luogi, u e v, li ottengo dal dizionario dei luoghi per id
            u = self.dizionario_luoghi[sentiero.id_luogo_1]
            v = self.dizionario_luoghi[sentiero.id_luogo_2]
            self.grafo.add_edge(u, v)



        print(self.grafo)
