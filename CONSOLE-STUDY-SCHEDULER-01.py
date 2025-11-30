subjects = []
Completed_subjects = []

def Add_Subjects():
    try:
     print("\n°‧ 𓆝 𓆟 𓆞 ·。Add Subject°‧ 𓆝 𓆟 𓆞 ·。")
     name = input("⤷ 𝙴𝚗𝚝𝚎𝚛 𝚊 𝚜𝚞𝚋𝚓𝚎𝚌𝚝: ")
     if not name:
         print("\nSubject field cannot be empty.")
         return 
     hours = int(input("⤷ 𝙴𝚗𝚝𝚎𝚛 𝚗𝚞𝚖𝚋𝚎𝚛 𝚘𝚏 𝚑𝚘𝚞𝚛𝚜: "))
     progress = input("⤷ 𝙲𝚞𝚛𝚛𝚎𝚗𝚝 𝚙𝚛𝚘𝚐𝚛𝚎𝚜𝚜? (𝚃𝚢𝚙𝚎 𝙽/𝙰): ")
     if progress == "N/A":
      subjects.append({"Name": name,
                     "Hours": hours,
                     "Progress": progress  
                     })
      print(f"\n𝙰𝚕𝚛𝚒𝚐𝚑𝚝𝚢! 𝚂𝚞𝚌𝚌𝚎𝚜𝚜𝚏𝚞𝚕𝚕𝚢 𝚊𝚍𝚍𝚎𝚍 {name}!")
     else:
         print("Invalid input. Try again.")
    except ValueError:
        print("Invalid input. Try again.")


def View_Schedule():
    print("\n°❀⋆.ೃ࿔*:･°❀⋆.ೃ࿔*𝚅𝚒𝚎𝚠 𝚂𝚌𝚑𝚎𝚍𝚞𝚕𝚎°❀⋆.ೃ࿔*:･°❀⋆.ೃ࿔*")
    if not subjects and not Completed_subjects:
        print("╭──────────────────────────────────────────╮")
        print("|          𝙽𝚘 𝚠𝚘𝚛𝚔𝚜 𝚊𝚝 𝚝𝚑𝚎 𝚖𝚘𝚖𝚎𝚗𝚝...       |")
        print("╰──────────────────────────────────────────╯")

    if subjects:
        print("\n         *ੈ✩‧₊˚༺𓆩༒︎𓆩𝚃𝙾 𝙵𝙸𝙽𝙸𝚂𝙷𓆪༒︎𓆪༻*ੈ✩‧₊˚")
        print("╭──────────────────────────────────────────╮")
        print(f"{'𝚂𝚞𝚋𝚓𝚎𝚌𝚝𝚜':<15}{'𝙷𝚘𝚞𝚛𝚜':<10}{'𝙿𝚛𝚘𝚐𝚛𝚎𝚜𝚜':<10}")
        print("────────────────────────────────────────────")
        for s in subjects:
            print(f"{s['Name']:<15}{s['Hours']:<10}{s['Progress']}")
        print("╰──────────────────────────────────────────╯")

    if Completed_subjects:
        print("\n         *ੈ✩‧₊˚༺𓆩༒︎𓆩𝙲𝙾𝙼𝙿𝙻𝙴𝚃𝙴𝙳𓆪༒︎𓆪༻*ੈ✩‧₊˚")
        print("╭──────────────────────────────────────────╮")
        print(f"|{'𝚂𝚞𝚋𝚓𝚎𝚌𝚝𝚜':<15}{'𝙷𝚘𝚞𝚛𝚜':<10}{'𝙿𝚛𝚘𝚐𝚛𝚎𝚜𝚜':<10}       |")
        print("────────────────────────────────────────────")
        for t in Completed_subjects:
            print(f"{t['Name']:<15}{t['Hours']:<10}{t['Progress']:<10}")
        print("╰──────────────────────────────────────────╯")

def Edit_Remove_Subjects():
    print("\n⋆｡˚ ☁︎ ˚｡⋆｡˚☽˚｡⋆ 𝙴𝚍𝚒𝚝/𝚁𝚎𝚖𝚘𝚟𝚎 𝚂𝚞𝚋𝚓𝚎𝚌𝚝 ⋆｡˚ ☁︎ ˚｡⋆｡˚☽˚｡⋆")
    if not subjects:
        print("╭──────────────────────────────────────────╮")
        print("|       𝙽𝚘 𝚜𝚞𝚋𝚓𝚎𝚌𝚝 𝚝𝚘 𝚎𝚍𝚒𝚝 𝚘𝚛 𝚛𝚎𝚖𝚘𝚟𝚎.      |")
        print("╰──────────────────────────────────────────╯")
        return
    
    for i, s in enumerate(subjects,start=1):
        print(f"|[{i}] {s['Name']} | Hours: {s['Hours']} | Progress: {s['Progress']} |")


    try:
        choice = int(input("𝙴𝚗𝚝𝚎𝚛 𝚊 𝚌𝚑𝚘𝚒𝚌𝚎: "))
        if 1 <= choice <= len(subjects):
            action = input("𝚃𝚢𝚙𝚎 '𝙴' 𝚝𝚘 𝚎𝚍𝚒𝚝 𝚘𝚛 '𝚁' 𝚝𝚘 𝚛𝚎𝚖𝚘𝚟𝚎: ")
            if action == "E" or action == "e":
                new_name = input("𝙴𝚗𝚝𝚎𝚛 𝚊 𝚗𝚎𝚠 𝚜𝚞𝚋𝚓𝚎𝚌𝚝 𝚗𝚊𝚖𝚎: ")
                new_hour = int(input("𝙴𝚗𝚝𝚎𝚛 𝚊 𝚗𝚎𝚠 𝚑𝚘𝚞𝚛: "))
                subjects[choice - 1]['Name'] = new_name
                subjects[choice - 1]['Hours'] = new_hour
                print(f"\n𝚂𝚞𝚌𝚌𝚎𝚜𝚜𝚏𝚞𝚕𝚕𝚢 𝚎𝚍𝚒𝚝𝚎𝚍 𝚝𝚘 {new_name}!")
            elif action == "R" or action == "r":
                remove = subjects.pop(choice - 1)
                print(f"\n𝚂𝚞𝚌𝚌𝚎𝚜𝚜𝚏𝚞𝚕𝚕𝚢 𝚛𝚎𝚖𝚘𝚟𝚎𝚍 {remove['Name']}")
            else:
                print("\nInvalid option.")
        else:
            print("\nInvalid subject number.")
    except ValueError:
        print("\nInvalid number.")        

def Mark_Subject_Progress():
    print("\n-ˋˏ ༻❁✿❀༺ ˎˊ- 𝙼𝚊𝚛𝚔 𝚂𝚌𝚑𝚎𝚍𝚞𝚕𝚎 𝙿𝚛𝚘𝚐𝚛𝚎𝚜𝚜 -ˋˏ ༻❁✿❀༺ ˎˊ-")
    if not subjects:
        print("╭──────────────────────────────────────────╮")
        print("|            𝙽𝚘 𝚜𝚞𝚋𝚓𝚎𝚌𝚝 𝚝𝚘 𝚖𝚊𝚛𝚔.           |")
        print("╰──────────────────────────────────────────╯")
        return
    
    for i, s in enumerate(subjects,start=1):
        print(f"| [{i}] {s['Name']} | Current Progress: {s['Progress']} |")


    try:
        choice = int(input("\n𝙴𝚗𝚝𝚎𝚛 𝚊 𝚜𝚞𝚋𝚓𝚎𝚌𝚝 𝚗𝚞𝚖𝚋𝚎𝚛 𝚝𝚘 𝚖𝚊𝚛𝚔: "))
        if 1 <= choice <= len(subjects):
            mark = input("𝙼𝚊𝚛𝚔 𝚊𝚜 𝚍𝚘𝚗𝚎? 𝚃𝚢𝚙𝚎 𝙽𝙾,𝙲𝙾𝙼𝙿𝙻𝙴𝚃𝙴𝙳 𝚘𝚛 𝙾𝙽-𝙶𝙾𝙸𝙽𝙶 𝚝𝚘 𝚙𝚛𝚘𝚌𝚎𝚎𝚍: ")

            if mark == "COMPLETED":
                Completed = subjects.pop(choice - 1)
                Completed['Progress'] = "COMPLETED"
                Completed_subjects.append(Completed)
                print(f"\n𝚂𝚞𝚌𝚌𝚎𝚜𝚜𝚏𝚞𝚕𝚕𝚢 𝚖𝚊𝚛𝚔𝚎𝚍 {Completed['Name']} 𝚊𝚜 𝙲𝙾𝙼𝙿𝙻𝙴𝚃𝙴𝙳!")
                
            elif mark == "ON-GOING":
                subjects[choice - 1]['Progress'] = "ON-GOING"
                print(f"\n𝚂𝚞𝚌𝚌𝚎𝚜𝚜𝚏𝚞𝚕𝚕𝚢 𝚌𝚑𝚊𝚗𝚐𝚎𝚍 {subjects[choice - 1]['Name']} 𝚊𝚜 𝙾𝙽-𝙶𝙾𝙸𝙽𝙶!")

            elif mark == "NO":
                print("\nNo changes made.")
            else:
                print("\nInvalid. Type NO or COMPLETED.")
        else:
            print("\nInvalid subject number.")
    except ValueError:
        print("\nInvalid. Please enter a number in range.")

def main():
    while True:
        print("═══════════════════════════      ༺𓆩༒︎𓆪༻STUDY SCHEDULER༺𓆩༒︎𓆪༻     ════════════════════════════════")
        print("|𝙷𝚎𝚕𝚕𝚘, 𝚜𝚝𝚞𝚍𝚎𝚗𝚝! 🎓  𝚆𝚎𝚕𝚌𝚘𝚖𝚎 𝚝𝚘 𝚢𝚘𝚞𝚛 𝚙𝚎𝚛𝚜𝚘𝚗𝚊𝚕 𝚜𝚝𝚞𝚍𝚢 𝚜𝚌𝚑𝚎𝚍𝚞𝚕𝚎𝚛 📚 . 𝙷𝚘𝚠 𝚌𝚊𝚗 𝚒 𝚊𝚜𝚜𝚒𝚜𝚝 𝚢𝚘𝚞 𝚝𝚘𝚍𝚊𝚢?|")
        print("═══════════════════════════════════════════════════════════════════════════════════════════════")
        print("[1] 📄  𝙰𝚍𝚍 𝚂𝚞𝚋𝚓𝚎𝚌𝚝")
        print("[2] 👁️   𝚅𝚒𝚎𝚠 𝚂𝚌𝚑𝚎𝚍𝚞𝚕𝚎")
        print("[3] 🗑️   𝙴𝚍𝚒𝚝/𝚁𝚎𝚖𝚘𝚟𝚎 𝚂𝚞𝚋𝚓𝚎𝚌𝚝/𝚜")
        print("[4] 📌  𝙼𝚊𝚛𝚔 𝚂𝚞𝚋𝚓𝚎𝚌𝚝 𝙿𝚛𝚘𝚐𝚛𝚎𝚜𝚜")
        print("[5] 🛑  𝙴𝚡𝚒𝚝")


        try:
            Option = int(input("⤷ 𝙴𝚗𝚝𝚎𝚛 𝚊𝚗 𝚘𝚙𝚝𝚒𝚘𝚗: "))
        except ValueError:
            print("\nOut of range. Try again.")
            continue

        if Option == 1:
            Add_Subjects()
        elif Option == 2:
            View_Schedule()
        elif Option == 3:
            Edit_Remove_Subjects()
        elif Option == 4:
            Mark_Subject_Progress()
        elif Option == 5:
            print("\n✦•┈๑⋆⁺₊⋆ ☀︎ ⋆⁺₊⋆⋆⁺₊⋆ ☀︎ ⋆⁺₊⋆⋆⁺₊⋆ ☀︎ ⋆⁺₊⋆๑┈•✦")
            print("༺｡° .ᘛ𓆩           𝙱𝚢𝚎-𝚋𝚢𝚎!         𓆪ᘚ. °｡༻")
            print("✦•┈๑⋆⁺₊⋆ ☀︎ ⋆⁺₊⋆⋆⁺₊⋆ ☀︎ ⋆⁺₊⋆⋆⁺₊⋆ ☀︎ ⋆⁺₊⋆๑┈•✦")
            break
        else:
            print("\nInvalid Option. Try again.")
main()