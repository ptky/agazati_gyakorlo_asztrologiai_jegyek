tarolo = {

}

def beolvas():
    with open("kinai_jegyek.txt","r",encoding="utf8") as f:
        all_lines = f.readlines()
        return all_lines
    
all_lines = beolvas()

def taroloba_rak(all_lines=all_lines):
    for i in range(len(all_lines)):
            line = all_lines[i].strip()
            splitted = line.split("/")
            tarolo[f"{str(i+1)}"] = splitted[1]

def megkeres(szam:int):
     taroloba_rak()
     cel = szam%12
     print(f"A megadott évszámhoz tartozó asztrológiai állat: {tarolo[f"{cel}"]}")