sample_dict={
    "name":"pullkit",
    "age":23,
    "city":"Agra"

}
print(sample_dict)

print(sample_dict["name"])

sample_list=["name","pullkit","age",23,"city","Agra"]
print(sample_list[0])

print(sample_dict.keys())
print(sample_dict.values())

for i in sample_dict.keys():
    print(i,sample_dict[i])


print(len(sample_list))
print(sample_list)
print(len(sample_dict))

for i in sample_list:
    print(i)  

for i in range(0,(len(sample_list))):
    print(i, sample_list[i])

print("pullkit" not in sample_list)
print("country"in sample_dict)
print("city"in sample_dict)

sample_dict["profession"]="software engineer"
print(sample_dict)
del(sample_dict["city"])
print(sample_dict)

#Changing Value from one element to another
sample_dict["city"]="Agra"
print(sample_dict)

sample_dict["city"]="Bangalore"
print(sample_dict)