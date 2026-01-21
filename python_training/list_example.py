students = ["Efrat", "Vered", "Moka", "Raz", "Maxim"]
grade = [78, 79, 56, 89]
student_cities = ["Lod", "TLV", "Paris", "Rome", "Holon", "Jaffa"]
student_cities.append("Milano")
student_cities.insert (2, "Haifa")
student_cities [2:4]

for name in students:
    print(name)
    print(f"the len of {name} is: {len(name)}")



city_index1 = student_cities[1]
len_of_list = len(student_cities)
lod_count = student_cities.count("Lod")
is_rome = "Rome" in student_cities
is_madrid = "Madrid" in student_cities