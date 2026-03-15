import random

nor = ["a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z"]
enc = []

def generateRandomList() :
    # Generate a random index list
    randomIndexList = []
    for _ in range(len(nor)) :
        randomInt = random.randint(0 , len(nor) - 1)
        while randomInt in randomIndexList :
            randomInt = random.randint(0 , len(nor) - 1)

        randomIndexList.append(randomInt)

    # Generate enc list
    for randomIndex in randomIndexList :
        enc.append(nor[randomIndex])

    return enc
generateRandomList()


def generateConfigDict() :
    configDict = {}

    # fill configDict
    for norChar,encChar in zip(nor,enc) :
        configDict[norChar] = encChar

    return configDict


def importDataToFile() :
    generateConfigDict()
    configDict = generateConfigDict()

    # fill the config.txt file
    with open("config.txt", "w", encoding="utf-8") as f :
        for key in configDict :
            f.write(f"{key} = {configDict[key]}\n")


def encMessage() :
    encmessage = ""
    normessage = (input("message : ")).lower()
    importDataToFile()
    configDict = generateConfigDict()
    
    for char in normessage :
        for key,value in configDict.items() :
            if char == " " :
                encmessage += " "
                break
            if char == key :
                encmessage += value
    
    print(encmessage)
    return encmessage


def exportFileToData() :
    exportedConfigDict = {}

    with open("config.txt", "r", encoding="utf-8") as f :
        for line in f :
            line = line.strip()
            
            exportedConfigDict[line[0]] = line[-1]
        return exportedConfigDict
exportFileToData()


def decMessage() :
    normessage = ""
    encmessage = (input("encryped message : ")).lower()
    exportFileToData()
    ConfigDict = exportFileToData()
    
    for char in encmessage :
        for key,value in ConfigDict.items() :
            if char == " " :
                normessage += " "
                break
            if char == value :
                normessage += key
    
    print(normessage)
    return normessage


# ====== Hundle modes ======
print("1-encrypt a message mode\n2-decrypt a message mode")
mode = int(input("chose you mode : "))

if mode == 1 :
    encMessage()
elif mode == 2 :
    decMessage()
else :
    exit()
# ====== /Hundle modes ======