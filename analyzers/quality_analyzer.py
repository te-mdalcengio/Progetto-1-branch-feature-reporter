from models.tag import Tag
from models.tag_group import TagGroup


class QualityAnalyzer:
    def __init__(self, tag_groups):
        # TODO: Salva la lista di gruppi di tag da analizzare
        self._tag_groups = tag_groups

    def global_stats(self):
        # TODO: Restituisce dict con percentuali Good/Bad/Uncertain sul totale dei tag
        # {"good_pct": ..., "bad_pct": ..., "uncertain_pct": ..., "total": ...}
        # Inizializzo i contatori globali
        total_tags = 0
        total_good = 0
        total_bad = 0
        total_uncertain = 0

        # Scorro tutti i gruppi di tag
        for group in self._tag_groups:
            tags = group._tags  # lista di tag del gruppo

            # Aggiorno il totale globale dei tag
            total_tags += len(tags)

            # Analizzo ogni tag singolarmente
            for t in tags:
                if t._quality == "Good":
                    total_good += 1
                elif t._quality == "Bad":
                    total_bad += 1
                else:
                    # Tutti i valori diversi da Good e Bad
                    total_uncertain += 1

        # Se non ci sono tag evito divisione per zero
        if total_tags == 0:
            return {
                "good_pct": 0,
                "bad_pct": 0,
                "uncertain_pct": 0,
                "total": 0
            }

        # Calcolo percentuali globali
        good_pct = (total_good / total_tags) * 100
        bad_pct = (total_bad / total_tags) * 100
        uncertain_pct = (total_uncertain / total_tags) * 100

        # Ritorno statistiche aggregate globali
        return {
            "good_pct": round(good_pct),
            "bad_pct": round(bad_pct),
            "uncertain_pct": round(uncertain_pct),
            "total": total_tags
        }

    def stats_by_folder(self):
        # TODO: Restituisce lista di dict, uno per folder
        # [{"folder": "Inverters", "good_pct": ..., ...}, ...]
        # Lista finale dei risultati per ogni folder
        result = []

        # Analizzo ogni gruppo separatamente (1 gruppo = 1 folder)
        for group in self._tag_groups:
            tags = group._tags
            total = len(tags)

            # Contatori locali del gruppo
            good = 0
            bad = 0
            uncertain = 0

            # Analisi singolo tag
            for t in tags:
                if t._quality == "Good":
                    good += 1
                elif t._quality == "Bad":
                    bad += 1
                else:
                    uncertain += 1

            # Evito divisione per zero
            if total == 0:
                good_pct = bad_pct = uncertain_pct = 0
            else:
                good_pct = (good / total) * 100
                bad_pct = (bad / total) * 100
                uncertain_pct = (uncertain / total) * 100

            # Aggiungo statistiche del folder alla lista finale
            result.append({
                "folder": group._folder,  # nome del gruppo/cartella
                "good_pct": round(good_pct),
                "bad_pct": round(bad_pct),
                "uncertain_pct": round(uncertain_pct),
                "total": total
            })

        return result