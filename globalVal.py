class gVar(object):
    _globalDict={}

    def setDict(self, key, value):
        self._globalDict[key] = value

    def getDict(self, key):
        return self._globalDict[key]

    def showDict(self):
        return self._globalDict