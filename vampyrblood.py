npcs = {
    "Doctor Reed": {"xp": 40, "suspicion": 25},
    "Nurse Crane": {"xp": 30, "suspicion": 15},
    "Priest Dawson": {"xp": 60, "suspicion": 35},
    "Merchant John": {"xp": 20, "suspicion": 10},
    "Guard Miller": {"xp": 50, "suspicion": 30}
}
suspiicion=0
xp=0
def show_npcs():
    print("show available targets")
    for targets, stats in npcs.items():
        print(f"{targets}:  {stats}")

def hunt_npcs():
    global suspiicion,xp

    if suspiicion>=100: 
        print("You werent careful enough, escape town")
        return
    
    name=input("Enter the name of the person you want to feed on: ")

    if name in npcs:
            xp+=npcs[name]["xp"]
            suspiicion+=npcs[name]["suspicion"]
            print(f"You have fed on the {name}, your XP:{xp}, your suspicion level: {suspiicion}")
            del npcs[name]
            
        
            if suspiicion >= 100:
                    print("\n⚠️ Your suspicion reached 100! Hunters killed you.")
                    exit()
            if not npcs:
                    print("\n🎉 You drained the entire district. Victory!")
                    exit()

    else:
        print("The person is already dead or presumed missing.")
def show_stats():
    global xp,suspiicion
    print(f"Your Current Xp:  {xp}  Your current suspicion level: {suspiicion}")

def manmenu():
    while(True):
        print("\n=== Vampyr Blood Bank ===")
        print("1. Show NPCs")
        print("2. Hunt NPC")
        print("3. show stats")
        print("4. Exit")

        choice = input("Choose an option: ")

        if choice=="1":
            show_npcs()
        elif choice=="2":
            hunt_npcs()
        elif choice=="3":
            show_stats()
        elif choice=="4":
            print("BYE BYE COUNT")
            break
        else:
            print("You have entered invalid number choose (1-3)")
manmenu()