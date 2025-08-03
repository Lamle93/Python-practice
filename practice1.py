#EX1:
kitchen = bath = garden = 10
areas = [kitchen, bath, garden]
print(areas)
print(type(areas))

#EX2:
kitchen = bath = garden = 10
areas = [
    ['kitchen', kitchen],
    ['bath', bath],
    ['garden', garden]
]
print(areas)
print(type(areas))

#EX3: :LIST

# số thứ tự phần tử khác số thứ tự index
areas = ['hallway', 11.25, 'kitchen', 18.0, 'bedroom', 20.0, 'bathroom', 10.25, 'living room', 9.50]

#print out the second element
print(areas[1]) #lấy index 1
#print out the last element
print(areas[-1])
#print out the area of the bedroom
print(areas[5])
#sum the kitchen and bedroom area
eat_and_sleep_area = areas[3] + areas [5]
print(eat_and_sleep_area) 

#use slicing to create  downstairs (first 6 elements)
downstairs = areas[0:6]

#use slicing to create upstairs (last 4 elements)
upstairs = areas[6:10]
upstairs = areas[-4:]

print(downstairs)
print(upstairs)


#EX4: LIST MANUPULATION - Thay đổi nội dung của 1 list

areas = ['hallway', 11.25, 'kitchen', 18.0, 'bedroom', 20.0, 'bathroom', 10.25, 'living room', 9.50]

# corect the living room area to 20.0
areas[-1] = 20.0
# chang bedroom to chill zone
areas[4] = 'chill zone'
print(areas)

#EX5: LIST CONCATENATION - Thêm phần tử vào list
# add poolhouse data ['pool_house', 10] to areas, create a new list
areas_1 = areas + ['pool_house', 10]
print(areas_1)

#EX6: DELETE ELEMENTS FROM LIST
# delete the Hallway and 11.25 from areas
del(areas[0])
del(areas[0])
print(areas)

