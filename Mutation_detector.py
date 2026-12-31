dna1 = input (" Enter your first DNA sequence :") .upper ()
dna2 = input (" Enter your second DNA sequence :") .upper()
if len(dna1) != len(dna2) :
    print("sequence must be of equal length")
else :
    mutations = 0

    for i in range(len(dna1)):
        if dna1[i] != dna2[i] :
         mutations = mutations + 1
         print("Mutations at position" , i + 1, " :" ,dna1[i], " ->" , dna2[i])

    similarity =round((len(dna1) - mutations) /len(dna1) *100 ,2)

    print("Total mutation :" , mutations)
    print(" Similarity :" , similarity , "%")