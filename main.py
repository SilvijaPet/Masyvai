import random

print("============================ 1 uzduotis =======================")
# Sugeneruokite masyvą iš 30 elementų (indeksai nuo 0 iki 29), kurių reikšmės yra atsitiktiniai skaičiai nuo 5 iki 25.

nums = [random.randint(5,25) for n in range(30)]
print(nums)

print("============================ 2 uzduotis =======================")
# Naudodamiesi 1 uždavinio masyvu:
# a Suskaičiuokite kiek masyve yra reikšmių didesnių už 10;
# b Raskite didžiausią masyvo reikšmę;
# c Suskaičiuokite visų reikšmių sumą;
# d Sukurkite naują masyvą, kurio reikšmės yra 1 uždavinio masyvo reikšmes minus tos reikšmės indeksas;
# Papildykite masyvą papildomais 10 elementų su reikšmėmis nuo 5 iki 25, kad bendras masyvas padidėtų iki indekso 39;
# Iš masyvo elementų sukurkite du naujus masyvus. Vienas turi būti sudarytas iš neporinių indekso reikšmių, o kitas iš porinių;
# Masyvo elementus su poriniais indeksais padarykite lygius 0 jeigu jie didesni už 15;
# Suraskite pirmą (mažiausią) indeksą, kurio elemento reikšmė didesnė už 10;

count = 0

for n in nums:
    if n > 10:
        count += 1
print("Reikšmių, kai n > 10:",count)

print("Didžiausia masyvo reikšmė:",max(nums))

print("Visų reikšmių suma:", sum(nums))

new_nums = [number - index for index, number in enumerate(nums)]
print("Naujas masyvas:", new_nums)

new_nums.extend([random.randint(5, 25) for skaicius in range(10)])
print("Papildytas new_nums:", new_nums)

poriniai = []
neporiniai = []

for index, skaicius in enumerate(new_nums):
    if index % 2 == 0:
        poriniai.append(skaicius)
    if index % 2 != 0:
        neporiniai.append(skaicius)

print("Tik poriniius indeksus turinčios reikšmes:",poriniai, sep=" ")
print("Tik neporinius indeksus turinčios reikšmės:",neporiniai, sep=" ")


# Masyvo elementus su poriniais indeksais padarykite lygius 0 jeigu jie didesni už 15;

for index in range(len(poriniai)):
    if poriniai[index] > 15:
        poriniai[index] = 0

print("Pakeiteme reikšmes masyve su porinemis reiksmemis",poriniai, sep=" ")

# Suraskite pirmą (mažiausią) indeksą, kurio elemento reikšmė didesnė už 10;

for index, value in enumerate(poriniai):
    if value > 10:
        print("Pirmas indeksas:", index)
        break
else:
    print("Nėra reikšmių didesnių už 10")

print("============================ 3 uzduotis =======================")
# Sugeneruokite masyvą, kurio reikšmės atsitiktinės raidės A, B, C ir D, o ilgis 200.
# Suskaičiuokite kiek yra kiekvienos raidės.

letters = ["A","B", "C", "D"]
countA = 0
countB = 0
countC = 0
countD = 0

print(len(letters))
random_letters = [letters[random.randint(0, len(letters)-1)] for _ in range(200)]
print(random_letters)

for i in random_letters:
    if i == "A":
        countA += 1
    if i == "B":
        countB += 1
    if i == "C":
        countC += 1
    if i == "D":
        countD += 1
print("A:",countA,"B:",countB,"C:", countC, "D:", countD)

# counts = Counter(random_letters)
# print(counts)

print("============================ 4 uzduotis =======================")
# Išrūšiuokite 3 uždavinio masyvą pagal abecėlę.

copy_random_letters = random_letters.copy()
copy_random_letters.sort()
print(copy_random_letters)

print("============================ 5 uzduotis =======================")
# Sugeneruokite 3 masyvus pagal 3 uždavinio sąlygą.
# Sudėkite masyvus, sudėdami atitinkamas reikšmes. (turi gautis masyvas, kurio elementai, kaip pvz atrodo taip: “AAB”, “CBC”, “DDA”, 200 reikšmių). Paskaičiuokite kiek skirtingų reikšmių kombinacijų gavote.

letters = ["A","B", "C", "D"]

random_letters1 = [letters[random.randint(0, len(letters)-1)] for _ in range(200)]
random_letters2 = [letters[random.randint(0, len(letters)-1)] for _ in range(200)]
random_letters3 = [letters[random.randint(0, len(letters)-1)] for _ in range(200)]

combined_list = []
unique_list = []
count = 0

for i in range(200):
    combined = random_letters1[i] + random_letters2[i] + random_letters3[i]
    combined_list.append(combined)

for c in combined_list:
    if c not in unique_list:
        count += 1
        unique_list.append(c)

print(combined_list)
print("Unikalių kombinacijų kiekis:", count)

print("============================ 6 uzduotis =======================")
# Sugeneruokite du masyvus, kurių reikšmės yra atsitiktiniai skaičiai nuo 100 iki 999.
# Masyvų ilgiai 100. Masyvų reikšmės turi būti unikalios savo masyve (t.y. neturi kartotis).

population = list(range(100,1000))

list1 = random.sample(population, 100)
list2 = random.sample(population, 100)

print(list1)
print(list2)

print("============================ 7 uzduotis =======================")
# Sugeneruokite masyvą, kuris būtų sudarytas iš reikšmių, kurios yra pirmame 6 uždavinio masyve, bet nėra antrame 6 uždavinio masyve.

array_6 = []

for i in list1:
    if i not in list2:
        array_6.append(i)
print(array_6)

print("============================ 8 uzduotis =======================")
# Sugeneruokite masyvą iš elementų, kurie kartojasi abiejuose 6 uždavinio masyvuose.

array_6_2 = []

for i in list1:
    if i in list2:
        array_6_2.append(i)
print(array_6_2)

print("============================ 9 uzduotis =======================")
# Sugeneruokite 10 skaičių masyvą pagal taisyklę:
# Du pirmi skaičiai- atsitiktiniai nuo 5 iki 25.
# Trečias, pirmo ir antro suma.
# Ketvirtas- antro ir trečio suma.
# Penktas trečio ir ketvirto suma ir t.t.

list_9 = [random.randint(5, 25), random.randint(5, 25)]

for i in range(2,10):
    next_value = list_9[i-2] + list_9[i-1]
    list_9.append(next_value)

print(list_9)

print("============================ 10 uzduotis =======================")
# Sugeneruokite 101 elemento masyvą su atsitiktiniais skaičiais nuo 0 iki 300.
# Reikšmes kurios tame masyve yra ne unikalios pergeneruokite iš naujo taip, kad visos reikšmės masyve būtų unikalios.
# Išrūšiuokite masyvą taip, kad jo didžiausia reikšmė būtų masyvo viduryje, o einant nuo jos link masyvo pradžios ir pabaigos reikšmės mažėtų.
# Paskaičiuokite pirmos ir antros masyvo dalies sumas (neskaičiuojant vidurinės).
# Jeigu sumų skirtumas (modulis, absoliutus dydis) yra didesnis nei | 60 | rūšiavimą kartokite.
# (Kad sumos nesiskirtų viena nuo kitos daugiau nei per 60)


list_10 = [random.randint(0,300) for _ in range(0,101)]
print(list_10)




