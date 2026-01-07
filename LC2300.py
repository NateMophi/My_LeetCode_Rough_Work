def successfulPairs(spells, potions, success):
    mappings = {}
    edge=[]
    for i in spells:
        count = 0
        for j in potions:
            if i*j >=success:  
                count+=1
            mappings[i]=count

    # return list(mappings.values())
    return mappings
print(successfulPairs([20,26,38,23,23,20,14,30],[24,1,7,26,19,17,7],510)) 


        