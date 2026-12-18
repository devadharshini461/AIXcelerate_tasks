class Player():
    def __init__(self,id,name,team,role):
        self.id=id
        self.name=name
        self.team=team
        self.performances=[]
        if role.lower() in ["batter", "bowler", "all-rounder", "wicketkeeper"]:
            self.role=role
        else:
            raise ValueError("Invalid Role")

    def addplayer():
        id = input("Enter Player ID: ")
        name = input("Enter Name: ")
        team = input("Enter Team: ")
        role = input("Enter Role: ")
        if role.lower() not in ["batter", "bowler", "all-rounder", "wicketkeeper"]:
            print("Invalid Role")
            return
        with open("players.txt", "a") as file:
            file.write(f"\n{id}|{name}|{team}|{role}")
        print("Player added successfully")

    def recordperformance():
        id = input("Enter Player ID: ")
        matchno = input("Enter Match Number: ")
        runs = input("Enter Runs: ")
        balls = input("Enter Balls Faced: ")
        out = input("Out? (Y/N): ")
        overs = input("Enter Overs Bowled: ")
        runsconceded = input("Enter Runs Conceded: ")
        wickets = input("Enter Wickets: ")
        with open("innings.txt", "a") as file:
            file.write(
                f"\n{id}|{matchno}|{runs}|{balls}|{out}|"
                f"{overs}|{runsconceded}|{wickets}"
            )
        print("Performance recorded successfully")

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
        self.totalrunc=0
        totalballs=0
        for i in self.performances:
            self.totalrunc+=int(i["runs_conceded"])
            overs = i["overs"].split(".")
            if len(overs)==1:
                totalballs+=int(overs[0])*6
            else:
                totalballs += int(overs[0])*6 + int(overs[1])
        if totalballs!=0:
            economy=self.totalrunc/(totalballs/6)
        else:
            economy="N/A"
        return economy

    def profile(self):
        self.matches=len(self.performances)
        self.strikerate,self.average=self.battingavg()
        self.wickets=0
        self.high=0
        self.fifties=0
        self.hundreds=0
        self.bestbowling=0
        self.bestrunc=0
        for i in self.performances:
            self.wickets+=int(i["wickets"])
            if int(i["wickets"])>self.bestbowling:
                self.bestbowling=int(i["wickets"])
                self.bestrunc=int(i["runs_conceded"])
            elif int(i["wickets"])==self.bestbowling and int(i["runs_conceded"])<self.bestrunc and int(i["wickets"])>0:
                self.bestrunc=int(i["runs_conceded"])
            if int(i["runs"])>self.high:
                self.high=int(i["runs"])
            if int(i["runs"])>=100:
                self.hundreds+=1
            elif int(i["runs"])>=50:
                self.fifties+=1

        self.economy=self.bowlingeconomy()

    def displayprofile(self):
        print("\n")
        print(f"Name:{self.name} ({self.team},{self.role})")
        print(f"Innings:{self.matches} | Runs: {self.totalruns} | Highest:{self.high} | 50s:{self.fifties} | 100s:{self.hundreds}")
        if self.strikerate == "N/A":
            print(f"Average:{self.average} | Strike Rate:N/A")
        else:
            print(f"Average:{self.average} | Strike Rate:{self.strikerate:.2f}")

        print(f"Bowling: {self.bestbowling}/{self.bestrunc}")
        print(f"Economy: {self.economy}")

    def toprunscorers(players):
        sortedplayers = sorted(
            players,
            key=lambda p: p.totalruns,
            reverse=True
        )
        print("\nTop 5 Run Scorers")
        for p in sortedplayers[:5]:
            print(p.name, "-", p.totalruns)

    def topwickettakers(players):
        sortedplayers = sorted(
            players,
            key=lambda p: p.wickets,
            reverse=True
        )
        print("\nTop 5 Wicket Takers")
        for p in sortedplayers[:5]:
            print(p.name, "-", p.wickets)

    def teamtotals(players):
        totals = {}
        for p in players:
            if p.team not in totals:
                totals[p.team] = 0
            totals[p.team] += p.totalruns
        print("\nTeam Totals")
        for team, runs in totals.items():
            print(team, "-", runs)

def load():
    players = []

    with open("players.txt", "r") as file:
        for line in file:
            data = line.strip().split("|")
            p = Player(data[0], data[1], data[2], data[3])
            p.performance()
            p.profile()
            players.append(p)
    return players

def main():
    players=load()
    while True:
        print("\n===== CRICKET PLAYER STATISTICS =====")
        print("1. Add Player")
        print("2. Record Performance")
        print("3. Display Player Profiles")
        print("4. Top 5 Run Scorers")
        print("5. Top 5 Wicket Takers")
        print("6. Team Totals")
        print("7. Exit")
        choice = input("Enter your choice: ")
        if choice == "1":
            Player.addplayer()
        elif choice == "2":
            Player.recordperformance()
        elif choice == "3":
            for p in players:
                p.performance()
                p.profile()
                p.displayprofile()
        elif choice == "4":
            Player.toprunscorers(players)
        elif choice == "5":
            Player.topwickettakers(players)
        elif choice == "6":
            Player.teamtotals(players)
        elif choice == "7":
            print("Thank you!")
            break
        else:
            print("Invalid Choice!")
main()