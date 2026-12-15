class UndergroundSystem:
    def __init__(self):
        self.currStationT = {}
        self.station2Station = dict()

    def checkIn(self, id: int, stationName: str, t: int) -> None:
        
        self.currStationT[id] = [stationName, t]
        
    def checkOut(self, id: int, stationName: str, t: int) -> None:
        inStation, inT = self.currStationT[id]
        if inStation not in self.station2Station:
            self.station2Station[inStation] = dict()
        if stationName not in self.station2Station[inStation]:
            self.station2Station[inStation][stationName] = [0, 0]

        # update avg
        avg, visit = self.station2Station[inStation][stationName]
        self.station2Station[inStation][stationName] = [(avg * visit + (t - inT)) / (visit + 1), visit + 1]

        # reset inStation
        self.currStationT[id] = None

    def getAverageTime(self, startStation: str, endStation: str) -> float:
        if startStation in self.station2Station and endStation in self.station2Station[startStation]:
            return self.station2Station[startStation][endStation][0]
        else:
            return None    
