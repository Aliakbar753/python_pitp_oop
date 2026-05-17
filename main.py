import Animal as a
import Dog as d
import Horse as h

animal = a.Animal("anu","ror")
dog = d.Dog("puppy","german")
horse = h.Horse("altulkeli", "turkish")

list = [animal, dog, horse]

for i in list:
    i.make_sound()