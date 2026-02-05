# PARENT CLASS
class Hero:
    def _init_(self, nama, hp, attack_power):
        self.nama = nama
        self.__hp = hp          # private attribute
        self.attack_power = attack_power

    # GETTER
    def get_hp(self):
        return self.__hp

    # SETTER
    def set_hp(self, nilai_baru):
        if nilai_baru < 0:
            self.__hp = 0
        elif nilai_baru > 1000:
            print("Cheat terdeteksi! HP dimaksimalkan ke 1000.")
            self.__hp = 1000
        else:
            self.__hp = nilai_baru

    def info(self):
        print(f"{self.nama} | HP: {self.get_hp()} | ATK: {self.attack_power}")

    def serang(self, lawan):
        print(f"{self.nama} menyerang {lawan.nama} dengan tangan kosong.")
        lawan.diserang(self.attack_power)

    def diserang(self, damage):
        sisa_hp = self.get_hp() - damage
        self.set_hp(sisa_hp)
        print(f"{self.nama} terkena {damage} damage | HP tersisa: {self.get_hp()}")

# CHILD CLASS : MAGE
class Mage(Hero):
    def _init_(self, nama, hp, attack_power, mana):
        super()._init_(nama, hp, attack_power)
        self.mana = mana

    def serang(self, lawan):
        if self.mana >= 20:
            print(f"{self.nama} (Mage) menembakkan Fireball!")
            self.mana -= 20
            lawan.diserang(self.attack_power * 2)
        else:
            print(f"{self.nama} gagal menyerang! Mana tidak cukup.")

# CHILD CLASS : ARCHER
class Archer(Hero):
    def serang(self, lawan):
        print(f"{self.nama} (Archer) memanah dari jauh!")
        lawan.diserang(self.attack_power)

# CHILD CLASS : FIGHTER
class Fighter(Hero):
    def serang(self, lawan):
        print(f"{self.nama} (Fighter) menebas dengan pedang!")
        lawan.diserang(self.attack_power + 10)

# MAIN PROGRAM
pasukan = [
    Mage("Eudora", 80, 30, 100),
    Archer("Miya", 100, 20),
    Fighter("Zilong", 120, 25),
    Mage("Gord", 70, 35, 40)
]

print("\n--- PERANG DIMULAI ---")
for i in range(len(pasukan) - 1):
    penyerang = pasukan[i]
    target = pasukan[i + 1]
    penyerang.serang(target)
    print()