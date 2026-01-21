
full_name = ("Leo Messi")
len_full_name = len(full_name)
print (len_full_name)
full_name_new1 = full_name.replace("Leo", "Leonid")
index = full_name.index("")
first_name = full_name[:index]
last_name = full_name[index+1:]
random_name = full_name[1:6]
count_from_last = full_name[-4:]
single_char = full_name[3]
print (f"first name is {first_name} last name is {last_name}, random name is {random_name}")
print (full_name_new1)