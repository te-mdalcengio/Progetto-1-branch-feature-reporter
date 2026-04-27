from models.tag import Tag#torno indietro di una cartella con .. e poi entra su models e su tag

class NamingAnalyzer:
    def __init__(self, tags):
        # TODO: Salva la lista di tutti i Tag
        self._tags=tags
        
        

    def get_non_compliant_tags(self):
        # TODO: Restituisce lista di dict con i tag che NON rispettano la naming convention
        # [{"path": "...", "suggestion": "usa camelCase o snake_case"}, ...]
        # Usa tag.validate_name() per il check
        nonamingconv=[]
        for t  in self._tags:
            if not t.validate_name():
                nonamingconv.append({
                    "path":t._path,
                    "suggestion":"usa camelCase o snake_case"
                })
        return nonamingconv    
        

    def compliance_percentage(self):
        # TODO: Percentuale di tag con nome conforme
        if not self._tags:
            return 0
        contanoconforme=len(self.get_non_compliant_tags())
        percnoconform=(contanoconforme*100)/len(self._tags)
        compliancepercent=100-percnoconform
        return compliancepercent
            