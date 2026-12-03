import itertools 
import datetime
from datetime import datetime

class Apmekletajs: #izveido klasi 
    apmekletaja_vards = ""
    apmekletaja_uzvards = ""
    apmekletaja_klase = ""

    id_iter = itertools.count()

    def __init__(self,
        apm_v = None,
        apm_uz = None,
        apm_k = None,):
            self.apmekletaja_id = next(self.id_iter) + 1
            self.apmekletaja_vards = apm_v
            self.apmekletaja_uzvards = apm_uz
            self.apmekletaja_klase = apm_k

    def info_print(self): #izvada informaciju par apmeklētāju
        print(f"informacija par klientu: {self.apmekletaja_id}, {self.apmekletaja_vards}, {self.apmekletaja_uzvards}, {self.apmekletaja_klase}")

    def Kad(self):
        curr_dat=datetime.now()
        print(str(curr_dat).split('.')[0])


    def Ieteikumi(self):
        ievad = input("Ievadiet kādu muskuļu grupu vēlaties trenēt (kājas, rokas, utt.):")
        if ievad == "rokas":
            print("asfasdf")
        elif ievad == "kājas":
            print("Varat veikt izklupienus ar hantelēm")
        else:
            print("Nepareiz ievads, Mēģiniet atkal")
            


class Izdaritais: #jauna klase
    muskulu_grupa = ""
    vingrinajumi = ""

    def __init__(self,
        m_grupa= None,
        ving= None):
            self.muskulu_grupa = m_grupa
            self.vingrinajumi = ving

    def izdarits_info(self): #izvada informāciju par klasi
          print(f"Treniņā tika izdarīts: {self.muskulu_grupa}, {self.vingrinajumi}")

class Vingrinajumi: #jauna klase
        vingrinajumi = ""
        atkartojumi = 0
        svars = 0

        def __init__(self, 
                 ving=None,
                 atk=0,
                  svars=0):
            self.vingrinajumi=ving
            self.atkartojumi=atk
            self.svars=svars

        def vingrinajuma_info(self):#izvada infromaciju par klasi
            print(f"Tika veikts: {self.vingrinajumi}, {self.atkartojumi} reizes, {self.svars} kg")


    
apm1 = Apmekletajs("Imants", "Tučs", "6.b")
#apm1.info_print()

apm1=Apmekletajs()
apm1.Kad()

apm1.Ieteikumi()

apm1I = Izdaritais("Kājas", "izklupieni ar hantelēm")
#apm1I.izdarits_info()

apm1V = Vingrinajumi("izklupieni ar hantelēm", 12, 10)
#apm1V.vingrinajuma_info()

while True:
    print("Ierakstiet: \nA-informācija par apmeklētāju, \nI-informācija par izdarīto,\nV-infromācija par izpildītiem vingrinājumiem, \nQ-Iziet")
    print("_"*40)
    izvele=input("Jūsu izvēle:").lower()
    if izvele=="a":
        apm1 = Apmekletajs("Imants", "Tučs", "6.b")
        apm1.info_print()
    elif izvele=="i":
        apm1I.izdarits_info()
    elif izvele=="v":
        apm1V.vingrinajuma_info()
    elif izvele=="q":
        break
    else:
        print("Nepareizi ierakstīti dati")