# GC64WMA
# Rockbands 15 1/2
# in this mystery geocache, band covers shall be mapped to bands which were found in the geocaches with the names Rockband".
# To get the coordinates, the cover number as shown in the geocaching listing has to be multiplied with the number of the rockbands-GC.
# the sum of these 15 numbers give X, which leads to the final coordinate with a certain formula.

import itertools

# some of the rockbands are known
known_pairs = 1*5 + 2*12 + 3*7 + 4*4 + 6*6 + 7*13 + 8*9 + 9*10 + 10*14 + 13*1 + 14*3 + 15*8

# some are not known, and all permutations are possible
# these are the left over numbers, create all permutations of it:
gc      = list(itertools.permutations([5,11,12]))
picture = list(itertools.permutations([2,11,15]))

list_of_coordinates = []

# go through all permutations and calculate X
for i in gc:
    for j in picture:
        Y = [m*n for m,n in zip(i,j)]
        X = sum(Y) + known_pairs
        N = X-254
        E = X-836
        # in case the coordinate makes sense, add it to a list
        if (N>=0 and N<1000 and E>=0 and E<1000):
            new_coordinate = f'N48 06.{N} E11 21.{E}'
            if new_coordinate not in list_of_coordinates:
                list_of_coordinates.append(new_coordinate)

print(len(list_of_coordinates))
print(list_of_coordinates)