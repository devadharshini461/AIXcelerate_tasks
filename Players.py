class Player():
    def __init__(self,id,name,team,role):
        self.id=id
        self.name=name
        self.team=team
        self.performances=[]
        if role in ["Batter", "Bowler", "All-rounder", "Wicketkeeper"]:
            self.role=role
        else:
            raise ValueError("Invalid Role")

    def performance(self):
        with open("innings.txt","r") as file:
            for line in file:
                data=(line.strip()).split("|")
                if self.id==data[0]:
                    record={
                        "matchno":data[1],
                        "runs":data[2],
                        "balls":data[3],
                        "out_status":data[4],
                        "overs":data[5],
                        "runs_conceded":data[6],
                        "wickets":data[7]
                    }
                    self.performances.append(record)

    def battingavg(self):
        #Avg batting word documnet la formula specific panirukanga 
        batavg=0
        self.totalruns=0
        totalballs=0
        strikerate=0
        num_out=0
        for i in self.performances:
            self.totalruns+=int(i["runs"])
            totalballs+=int(i["balls"])
            if i["out_status"].lower()=="y":
                num_out+=1
        if num_out==0:
            batavg="N/A"
        else:
            batavg=self.totalruns/num_out
        if totalballs!=0:
            strikerate=(self.totalruns/totalballs)*100
        else:
            strikerate="N/A"
        return strikerate,batavg

    def bowlingeconomy(self):
        totalrunc=0
        totalballs=0
        for i in self.performances:
            totalrunc+=int(i["runs_conceded"])
            totalballs+=(int(i["overs"])*6)+(float(i["overs"])-int(i["overs"]))*10
        if totalballs!=0:
            economy=totalrunc/(totalballs/6)
        else:
            economy="N/A"
        return economy

    def profile(self):
        self.matches=len(self.performances)
        runs=self.totalruns
        self.wickets=0
        self.high=0
        self.fifties=0
        self.hundreds=0
        for i in self.performances:
            self.wickets+=int(i["wickets"])
            if int(i["runs"])>self.high:
                self.high=int(i["runs"])
            if int(i["runs"])>=100:
                self.hundreds+=1
            elif int(i["runs"])>=50:
                self.fifties+=1
        self.strikerate,self.average=self.battingavg()
        self.economy=self.bowlingeconomy()






players = []

with open("players.txt", "r") as file:
    for line in file:
        data = line.strip().split("|")
        p = Player(data[0], data[1], data[2], data[3])
        p.performance()
        players.append(p)

