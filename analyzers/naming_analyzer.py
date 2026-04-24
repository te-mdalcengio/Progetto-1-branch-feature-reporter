from ..models.tag import Tag #torno indietro di una cartella con .. e poi entra su models e su tag

class NamingAnalyzer:
    def __init__(self, tags):
        # TODO: Salva la lista di tutti i Tag
        self._tags=tags
        
        pass

    def get_non_compliant_tags(self):
        # TODO: Restituisce lista di dict con i tag che NON rispettano la naming convention
        # [{"path": "...", "suggestion": "usa camelCase o snake_case"}, ...]
        # Usa tag.validate_name() per il check
        
        pass

    def compliance_percentage(self):
        # TODO: Percentuale di tag con nome conforme
        pass