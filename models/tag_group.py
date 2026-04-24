from tag import Tag
class TagGroup:
    def __init__(self, folder, tags):
        # TODO: Assegna folder (str) e tags (list di Tag)
        try:
            self._folder=str(folder)
            self._tags=list(tags)
        except ValueError:
            print("Errore nei valori")
        

    def get_bad_quality_tags(self):
        # TODO: Restituisce lista di Tag con quality != "Good"
        badqualitylist=[]
        ltag=self._tags
        for t in ltag:       # 👈 ciclo su tutti i Tag
            if not t.is_healthy():   # 👈 condizione
                badqualitylist.append(t)
        return badqualitylist
    
    
    def health_percentage(self):
        # TODO: Restituisce percentuale di tag Good (float, 0-100)
        # Gestisci il caso in cui tags sia vuota
        ltag=self._tags
        goodqualitylist=[]
        percentuale=0
        if ltag != []:
            
            for t in ltag:       # 👈 ciclo su tutti i Tag
                if t.is_healthy():   # 👈 condizione
                    goodqualitylist.append(t)
            percentuale=(len(goodqualitylist)*100)/len(ltag)
            return percentuale
        else:
            return 0
            

    def get_stats(self):
        # TODO: Restituisce dict con:
        # {"folder": ..., "total": ..., "good": ..., "bad": ..., "uncertain": ..., "health_pct": ...}
        d={}
        
        for l in self._tags:
            bad_tags=self.get_bad_quality_tags()
            key=l.get_folder()
            if key not in d:#imposto dizionario a valori base
                d[key]={
                    "folder":key,
                    "total":0,
                    "good":0,
                    "bad":0,
                    "uncertain":"non ho capito che dato sia",
                    "health_pct":0
                
                
            }
            d[key]["total"]+=1#aggiungo 1 per ogni ciclo 
            if l in bad_tags:#se il tag in questione è dentro lista bad quality
                d[key]["bad"]+=1#aggiungo 1
            else:
                d[key]["good"]+=1#altrimenti aggiungo 1 a good
                    
        for key in d:#dentro il dizionario creato vado a controlare ogni chiave/folder
            total=d[key]["total"]
            good=d[key]["good"]
            if total:#se il totale non è vuoto
                d[key]["health_pct"]=(good/total)*100#faccio la percentuale di good in quella cartella e la imposto nel dizionario alla chiave health_pct
            else:
                d[key]["health_pct"]=0#imposto subito percentuale 0
        return d

    def to_dict(self):
        # TODO: Restituisce dict compatibile con il formato "instances" del Flex Repeater di Ignition
        # Struttura:
        # {
        #   "path": self.folder,
        #   "tag_count": ...,
        #   "bad_quality_tags": [...],   # lista di path dei tag Bad
        #   "health_pct": ...
        # }
        dic ={}
        bad_tags=self.get_bad_quality_tags()
        bad_paths=[]
        for t in bad_tags:
            bad_paths.append(t._path)
        dic={
                "path":self._folder,
                "tag_count":len(self._tags),
                "bad_quality_tags":bad_paths,
                "health_pct":self.health_percentage(),
            }
            
        return dic     
                    
                
            
        
    