#file ko information 
# f =  open("test.txt","")
# print(f.name)
# f.close()

# with open("test.txt","r") as f:
#     f_contents = f.readlines()
#     print(f_contents)

# with open('test.txt',"r") as f:
#     sizze_to_read = 50
#     f_contents = f.read(sizze_to_read)
#     while len(f_contents > 0):
#         print(f_contents,end='')
#         f_contents = f.read(sizze_to_read)
#     for line in f:
#         print(line,end='')


#dump -> dict lai json ma convert garxa 
#load -> json lai dict ma convert garxa 

# import json 
# people_data= {
#     "people":[
#         {
#          "name":"Swastika Bhandari",
#             "phone":"977-9763788041",
#             "email":"swastika0bhandari@gmail.com",
#             "has_license": True
#         },
#         {
#             "name":"Bijaya Bhandari",
#             "phone":"977-9086546778",
#             "email":"bijayabaulai@gmail.com",
#             "has_license": False
#     }
#     ]
# }
# # convert python dictionary into JSON string 
# people_string = json.dumps(people_data,indent = 4)
# #convert JSON back into python dict 
# print(people_string)
# print(type(people_string))
# data = json.loads(people_string)
# print(type(data))
# print(data)

#practise from corey schafer
