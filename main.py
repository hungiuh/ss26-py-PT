import builtins
from abc import ABC, abstractmethod

class Champion(ABC):
    def __init__(self, champion_id: str, name: str, base_hp: int, base_atk: int):
        self.champion_id = champion_id
        self.name = name
        self.base_hp = base_hp if base_hp > 0 else 100
        self.base_atk = base_atk if base_atk > 0 else 100

    @abstractmethod
    def calculate_skill_damage(self) -> float:
        pass

    def get_combat_power(self) -> float:
        return self.base_hp + (self.calculate_skill_damage() * 1.5)

    def __add__(self, other):
        if isinstance(other, Champion):
            return self.get_combat_power() + other.get_combat_power()
        elif isinstance(other, (int, float)):
            return self.get_combat_power() + other
        return NotImplemented

    def __radd__(self, other):
        return self.__add__(other)

    def __gt__(self, other):
        if isinstance(other, Champion):
            return self.get_combat_power() > other.get_combat_power()
        return NotImplemented

class Warrior(Champion):
    def __init__(self, champion_id: str, name: str, base_hp: int, base_atk: int, shield_bonus: int):
        super().__init__(champion_id, name, base_hp, base_atk)
        self.shield_bonus = shield_bonus

    def calculate_skill_damage(self) -> float:
        return (self.base_atk * 2) + self.shield_bonus

class Mage(Champion):
    def __init__(self, champion_id: str, name: str, base_hp: int, base_atk: int, ability_power: float):
        super().__init__(champion_id, name, base_hp, base_atk)
        self.ability_power = ability_power

    def calculate_skill_damage(self) -> float:
        return self.base_atk * self.ability_power

class AutoBattlerManager:
    def __init__(self):
        self.champion_pool = {}
        self._initialize_pool()

    def _initialize_pool(self):
        w1 = Warrior("WAR01", "Rikkei Knight", 1200, 300, 150)
        w2 = Warrior("WAR02", "Steel Guardian", 1500, 250, 200)
        m1 = Mage("MAG01", "Rikkei Wizard", 800, 500, 1.33333333) 
        
        for c in [w1, w2, m1]:
            self.champion_pool[c.champion_id] = c

    def display_champions(self):
        print("--- DANH SÁCH QUÂN CỜ TRONG BỂ TƯỚNG ---")
        print(f"{'Mã':<7}| {'Tên tướng':<20} | {'Hệ':<8} | {'HP':<5} | {'ATK':<5} | {'Chỉ số riêng':<17} | {'Chiến lực'}")
        print("-" * 85)
        for c in self.champion_pool.values():
            if isinstance(c, Warrior):
                specific_stat = f"Armor: {c.shield_bonus}"
                system_name = "Warrior"
            elif isinstance(c, Mage):
                specific_stat = f"AP: {c.ability_power:.1f}"
                if "MAG01" in c.champion_id:
                    specific_stat = "Mana: 250"
                system_name = "Mage"
            else:
                specific_stat = "N/A"
                system_name = "Unknown"
                
            print(f"{c.champion_id:<7}| {c.name:<20} | {system_name:<8} | {c.base_hp:<5} | {c.base_atk:<5} | {specific_stat:<17} | {int(c.get_combat_power())}")
        print("-" * 85)

    def add_champion(self):
        print("=== THÊM TƯỚNG MỚI ===")
        print("1 - Warrior")
        print("2 - Mage")
        try:
            choice = int(input("Chọn hệ tướng (1-2): "))
            if choice not in [1, 2]:
                print("Lựa chọn hệ tướng không hợp lệ.")
                return

            champ_id = input("Nhập mã tướng: ").strip()
            if champ_id in self.champion_pool:
                print("Lỗi: Mã tướng đã tồn tại!")
                return
            
            name = input("Nhập tên tướng: ").strip()
            
            hp = int(input("Nhập HP: "))
            atk = int(input("Nhập ATK: "))

            if choice == 1:
                armor = int(input("Nhập Armor: "))
                new_champ = Warrior(champ_id, name, hp, atk, armor)
                self.champion_pool[champ_id] = new_champ
                print("Thêm tướng Warrior thành công!")
            else:
                ap = float(input("Nhập Ability Power (Hệ số sức mạnh phép thuật): "))
                new_champ = Mage(champ_id, name, hp, atk, ap)
                self.champion_pool[champ_id] = new_champ
                print("Thêm tướng Mage thành công!")
                
            print(f"Mã: {new_champ.champion_id} | Tên: {new_champ.name} | Chiến lực: {int(new_champ.get_combat_power())}")
        
        except ValueError:
            print("Lỗi: Vui lòng nhập đúng định dạng số cho phép thuật hoặc chỉ số!")

    def compare_champions(self):
        print("--- SO SÁNH SỨC MẠNH 2 QUÂN CỜ ---")
        id1 = input("Nhập mã tướng thứ nhất: ").strip()
        id2 = input("Nhập mã tướng thứ hai: ").strip()

        champ1 = self.champion_pool.get(id1)
        champ2 = self.champion_pool.get(id2)

        if not champ1:
             print(f"Mã tướng {id1} không hợp lệ, bỏ qua!")
             return
        if not champ2:
             print(f"Mã tướng {id2} không hợp lệ, bỏ qua!")
             return

        print("Thông tin so sánh:")
        print(f"{champ1.champion_id} - {champ1.name} | Hệ: {champ1.__class__.__name__} | Chiến lực: {int(champ1.get_combat_power())}")
        print(f"{champ2.champion_id} - {champ2.name} | Hệ: {champ2.__class__.__name__} | Chiến lực: {int(champ2.get_combat_power())}")
        
        if champ1 > champ2:
            print(f"Kết quả: {champ1.champion_id} - {champ1.name} mạnh hơn {champ2.champion_id} - {champ2.name}.")
        elif champ2 > champ1:
             print(f"Kết quả: {champ2.champion_id} - {champ2.name} mạnh hơn {champ1.champion_id} - {champ1.name}.")
        else:
             print("Kết quả: Hai quân cờ có sức mạnh ngang nhau.")

    def calculate_lineup_power(self):
        print("--- TÍNH TỔNG CHIẾN LỰC ĐỘI HÌNH RA SÂN ---")
        input_ids = input("Nhập danh sách mã tướng, cách nhau bằng dấu phẩy: ").strip()
        if not input_ids:
            return
            
        ids = [i.strip() for i in input_ids.split(',')]
        lineup = []
        
        for cid in ids:
            if cid in self.champion_pool:
                lineup.append(self.champion_pool[cid])
            else:
                print(f"Mã tướng {cid} không hợp lệ, bỏ qua!")

        if not lineup:
            print("Không có đội hình nào hợp lệ.")
            return

        print("Danh sách đội hình:")
        for idx, c in enumerate(lineup, 1):
            print(f"{idx}. {c.champion_id} - {c.name} | Chiến lực: {int(c.get_combat_power())}")

        total_power = sum(lineup)
        print(f"Tổng chiến lực đội hình: {int(total_power)}")

    def run(self):
        while True:
            print("="*40)
            print(" Rikkei RPG - Auto-Battler Manager ")
            print("="*40)
            print("1. Hiển thị bể tướng hiện có")
            print("2. Thêm quân cờ mới")
            print("3. So sánh 2 quân cờ")
            print("4. Tính tổng chiến lực Đội Hình Ra Sân")
            print("5. Thoát chương trình")
            
            try:
                choice = input("Chọn chức năng (1-5): ").strip()
                if choice == '1':
                    self.display_champions()
                elif choice == '2':
                    self.add_champion()
                elif choice == '3':
                    self.compare_champions()
                elif choice == '4':
                    self.calculate_lineup_power()
                elif choice == '5':
                    print("Cảm ơn bạn đã sử dụng Rikkei RPG - Auto-Battler Manager!")
                    break
                else:
                    print("Lựa chọn không hợp lệ. Vui lòng chọn lại!")
            except Exception as e:
                 print(f"Đã xảy ra lỗi không mong muốn: {e}")

if __name__ == "__main__":
    app = AutoBattlerManager()
    app.run()
