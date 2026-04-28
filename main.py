# TODO: Importa le classi necessarie da models/, analyzers/, reporters/
from analyzers.naming_analyzer import NamingAnalyzer
from analyzers.quality_analyzer import QualityAnalyzer
from analyzers.type_analyzer import TypeAnalyzer

from models.tag import Tag
from models.tag_group import TagGroup
from reporters.report import Reporter
import csv
import sys
# TODO: Definisci il percorso del file CSV
CSV_PATH = r"C:\Users\matteodc\Desktop\Progetto 1\tag_analyzer\tags_export_sample.csv"

def main():
    # TODO: Leggi il file CSV e crea una lista di oggetti Tag
    listatag=[]
    try:
        with open(CSV_PATH,"r",encoding="utf-8") as file:
            listaf=csv.reader(file)
            intestazione=next(listaf)
            for riga in listaf:
                tag=Tag(
                    path=riga[0],
                    data_type=riga[1],
                    value=riga[2],
                    quality=riga[3],
                    timestamp=riga[4]
                    )
                listatag.append(tag)
            
          
    except FileNotFoundError:
        sys.exit("File dont exist")#controllo che il file esista

    
    
        
    # TODO: Raggruppa i tag per folder usando TagGroup
    listafolder=[]#creo lista con varie folder
    
    for t in listatag:
        if t.get_folder() not in listafolder:#aggiungo ogni folder alla lista folder
            listafolder.append(t.get_folder())
            
    
    lt_group=[]
    for folder in listafolder:
        tag_del_folder=[]#lista con tag per folder
        for t in listatag:
            if t.get_folder()==folder:#se la folder di un tag tra tuggi i tag è uguale a il valore della folder che stiamo controllando
                tag_del_folder.append(t)#aggiungo il tag a quella folder
    
        lt_group.append(TagGroup(folder=folder,tags=tag_del_folder))#aggiungo folder e rispettivi tag alla listatag_group
            
        
    # TODO: Esegui i tre analyzer (QualityAnalyzer, TypeAnalyzer, NamingAnalyzer)
    qa=QualityAnalyzer(lt_group)
    ta=TypeAnalyzer(listatag)
    na=NamingAnalyzer(listatag)

    # TODO: Stampa un riepilogo a terminale
    global_stats = qa.global_stats()
    print(f"Tag totali      : {global_stats['total']}")
    print(f"Qualità Good    : {global_stats['good_pct']}%")
    print(f"Qualità Bad     : {global_stats['bad_pct']}%")
    print(f"Distribuzione   : {ta.distribution()}")
    print(f"Percentuale Naming conformi :{na.compliance_percentage()} %" )
    

    # TODO: Genera il file report.json usando Reporter
    r=Reporter(tag_groups=lt_group,quality_analyzer=qa,type_analyzer=ta,naming_analyzer=na)
    
    salvataggio=r.save()

if __name__ == "__main__":
    main()