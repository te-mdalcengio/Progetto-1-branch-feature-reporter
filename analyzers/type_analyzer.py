from models.tag import Tag
from models.tag_group import TagGroup

class TypeAnalyzer:
    def __init__(self, tags):
        # TODO: Salva la lista di tutti i Tag (non raggruppati)
        self._tags=tags

    def distribution(self):
        # TODO: Restituisce dict con conteggio per data_type
        # {"Float": 20, "Bool": 8, "Int": 6, "String": 3}
        cont_float=0
        cont_bool=0
        cont_int=0
        cont_string=0
        for t in self._tags:
            if t._data_type=="Float":
                cont_float+=1
            elif t._data_type=="Bool":
                cont_bool+=1
            elif t._data_type=="Int":
                cont_int+=1
            elif t._data_type=="String":
                cont_string+=1
        return{
        "Float":cont_float,
        "Bool":cont_bool,
        "Int":cont_int,
        "String":cont_string
        }
        
    def distribution_pct(self):
        # TODO: Come distribution() ma con percentuali invece di conteggi
       
        
        dist = self.distribution()#chiamo il metodo per per avere tutti i cont
        total = len(self._tags)#calcolo il totale

        if total == 0:#se totale =0 ritorno percentuale del valore della chiave esempio float =0%
            result = {}
            for key in dist:
                result[key] = "0 %"
            return result

        result = {}

        for key in dist:
            valore = dist[key]
            percentuale = round((valore * 100) / total)#se non è 0 allora calcolo percentuale e arrotodno 
            result[key] = f"{percentuale} %"

        return result
        