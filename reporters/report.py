import json
from analyzers.naming_analyzer import NamingAnalyzer
from analyzers.quality_analyzer import QualityAnalyzer
from analyzers.type_analyzer import TypeAnalyzer

from models.tag import Tag
from models.tag_group import TagGroup

class Reporter:
    def __init__(self, tag_groups: TagGroup, quality_analyzer: QualityAnalyzer, type_analyzer: TypeAnalyzer, naming_analyzer: NamingAnalyzer):
        # TODO: Salva i riferimenti agli analyzer
        self._tag_groups=tag_groups
        self._quality_analyzer=quality_analyzer
        self._type_analyzer=type_analyzer
        self._naming_analyzer=naming_analyzer
        

    def build_report(self):
        # TODO: Costruisce il dict del report con struttura:
        # {
        #   "summary": {
        #     "total_tags": ...,
        #     "good_quality_pct": ...,
        #     "by_type": {...}
        #   },
        #   "folders": [...],
        #   "warnings": [...]
        # }
        global_stats=self._quality_analyzer.global_stats()#Restituisce dict con percentuali Good/Bad/Uncertain sul totale dei tag
        
        by_type=self._type_analyzer.distribution()#Restituisce dict con conteggio per data_type
        
        summary={
            "total_tags":global_stats["total"],
            "good_quality_pct":round(global_stats["good_pct"],1),
            "by_type":by_type
            
        }
        folders=[]
        for t in self._tag_groups:
            folders.append(t.to_dict())#Restituisce dict compatibile con il formato "instances" del Flex Repeater di Ignition e lo aggiunge alla lista

        warnings = []
        non_compliant = self._naming_analyzer.get_non_compliant_tags()#restituisce una lista con tag che hanno nome che non rispetta camelCase e snake_case
        for t in non_compliant:
            division_path = t["path"].split("/")#divido il path con split
            tag_name = division_path[-1]#mi prendo ultimo valore del path esempio PowerOutput in path "Inverters/INV_01/PowerOutput"
            warnings.append(f"Tag '{tag_name}' non rispetta naming convention")

        return {
            "summary": summary,
            "folders": folders,
            "warnings": warnings,
        }
        
      
        
    def save(self, output_path="report.json"):
        # TODO: Salva il report su file JSON
        # Hint: json.dump() con indent=2
        report=self.build_report()#restituisco oggetto python da serializzare
        with open(output_path,"w",encoding="utf-8") as file:#apro file report.json in scrittura
            json.dump(report,file,indent=2,ensure_ascii=False) #scrivo nel file aperto con identazione 2