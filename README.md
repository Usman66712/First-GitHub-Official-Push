# First-GitHub-Official-Push
Vampyr Blood Bank

A simple text-based Python game inspired by Vampyr-like mechanics, where you play as a vampire hunting NPCs for blood while balancing XP gain and suspicion levels. Feed wisely—too much suspicion, and hunters will kill you.

🎮 Features

🧛 Hunt NPCs for XP while risking suspicion.

⚖️ Balance between power and stealth—reaching 100 suspicion means game over.

👥 Unique NPCs with different XP and suspicion values.

🏆 Win condition: drain the entire district of NPCs.

📜 Game Rules

Choose NPCs to hunt from the available list.

Each NPC adds to your XP and suspicion.

If suspicion ≥ 100, hunters find and kill you.

If all NPCs are drained, you achieve victory.

🖥️ Example Gameplay
=== Vampyr Blood Bank ===
1. Show NPCs
2. Hunt NPC
3. Show Stats
4. Exit
Choose an option: 1

show available targets
Doctor Reed: {'xp': 40, 'suspicion': 25}
Nurse Crane: {'xp': 30, 'suspicion': 15}
...

Choose an option: 2
Enter the name of the person you want to feed on: Nurse Crane
You have fed on the Nurse Crane, your XP:30, your suspicion level:15

🚀 How to Run

Clone this repo:

git clone https://github.com/yourusername/vampyr-blood-bank.git
cd vampyr-blood-bank


Run the script:

python vampyr.py

🛠️ Future Improvements

Add random events (hunters ambushing you, NPCs hiding, etc.).

Introduce different districts with unique NPCs.

Save/load game feature.

Add a stealth mechanic (reduce suspicion).

📜 License

This project is licensed under the MIT License.