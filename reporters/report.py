import json

class Reporter:
    def __init__(self, tag_groups, quality_analyzer, type_analyzer, naming_analyzer):
        # TODO: Salva i riferimenti agli analyzer
        pass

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
        pass

    def save(self, output_path="report.json"):
        # TODO: Salva il report su file JSON
        # Hint: json.dump() con indent=2
        pass