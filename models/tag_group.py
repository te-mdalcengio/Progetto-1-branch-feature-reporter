from models.tag import Tag
class TagGroup:
    def __init__(self, folder, tags):
        # TODO: Assegna folder (str) e tags (list di Tag)
        
            self._folder=str(folder)
            self._tags=list(tags)
        
        

    def get_bad_quality_tags(self):
        # TODO: Restituisce lista di Tag con quality != "Good"
        badqualitylist=[]
        ltag=self._tags
        for t in ltag:       # 👈 ciclo su tutti i Tag
            if t._quality=="Bad":   # 👈 condizione
                badqualitylist.append(t)
        return badqualitylist
    
    
    def health_percentage(self):
        # TODO: Restituisce percentuale di tag Good (float, 0-100)
        # Gestisci il caso in cui tags sia vuota, sei zbby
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
    """def bad_percentage(self):#trovo percentuale qualità ==bad
        ltag=self._tags
        badqualitylist=[]
        percentuale=0 
        if ltag!=[]:
            for t in ltag:
                if t._quality=="Bad":
                    
                    
                    badqualitylist.append(t)
            percentuale=(len(badqualitylist)*100)/len(ltag)
            return percentuale 
        return 0 
"""
    def get_stats(self):
        # TODO: Restituisce dict con:
        good = 0
        bad = 0
        uncertain = 0
        total=0

        for t in self._tags:
            if t._quality == "Good":
                good += 1
            elif t._quality == "Bad":
                bad += 1
            else:
                uncertain += 1
            total+=1

        if total:
            health_pct = (good / total) * 100
        else:
            health_pct = 0

        return {
            "folder": self._folder,
            "total": total,
            "good": good,
            "bad": bad,
            "uncertain": uncertain,
            "health_pct": health_pct
        }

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
                    
                
            
        
    