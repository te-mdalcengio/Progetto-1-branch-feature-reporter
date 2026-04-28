import re

class Tag:
    def __init__(self, path, data_type, value, quality, timestamp):
        # TODO: Assegna gli attributi
        self._path=path
        self._data_type=data_type
        self._value=value
        self._quality=quality
        self._timestamp=timestamp
        

    def is_healthy(self):
        # TODO: Restituisce True se quality == "Good"
        if self._quality=="Good":
            return True
        else:
            return False

    def get_folder(self):
        # TODO: Restituisce il primo livello del path (es. "Inverters")
        p=self._path
        listap=p.split("/")
        firtslevelpath=listap[0]
        return firtslevelpath
        

    @property
    def folder(self):
        # TODO: Alias per get_folder()
        p=self._path
        listap=p.split("/")
        firtslevelpath=listap[0]
        return firtslevelpath

    @property
    def device_name(self):
        # TODO: Restituisce il secondo livello del path (es. "INV_01")
        # Hint: path.split("/")
        p=self._path
        listap=p.split("/")
        secondlevelpath=listap[1]
        return secondlevelpath
    
    def validate_name(self):
        # TODO: Restituisce True se il nome del tag (ultimo segmento del path)
        # rispetta camelCase o snake_case
        # Hint: usa re.match()
        p = self._path
        listap = p.split("/")
        lastlevelpath = listap[-1]

        pathnamecamelCase = r'^[a-zA-Z]+(?:[A-Z][a-z0-9]*)*$'
        pathnamesnake_case = r'^[a-zA-Z]+(?:_[a-z0-9]+)*$'

        if re.match(pathnamecamelCase, lastlevelpath) or re.match(pathnamesnake_case, lastlevelpath):
            return True
        else:
            return False

        

    def __repr__(self):
        # TODO: Stringa leggibile per debug
        # Es: Tag(path="Inverters/INV_01/PowerOutput", quality="Good")
        return f'path="{self._path}",quality="{self._quality}"'