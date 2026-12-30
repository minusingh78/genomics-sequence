dna =input ("write your dna sequence :") .upper()
print(dna)
print(len(dna))
print(dna.count("A"))
print(dna.count("G"))
print(dna.count("C"))
print(dna.count("T"))
gc=dna.count("G") + dna .count("C")
gc_percent= gc/len(dna)*100
print("GC Content :" ,gc_percent, "%")                                                                                                                                                                                                                         
at =dna.count("A")+ dna.count("T")
at_percent =at/len(dna)*100
print( "AT Content:" ,at_percent, ("%"))
print("Start codon is ATG:" , "ATG"in dna)
print ("ATG Come:",dna.count("ATG"))
print("stop codon TAA :", "TAA" in dna )   
complement= dna.replace( "A" , "t") . replace("T" ,"a").replace("G", "c") .replace ("C" ,"G") . upper( )
reverse_complement= complement   [: : -1] 
print("Reverse_Complement:", reverse_complement)  
rna = dna.replace("T" , "U")
print("RNA Sequence :" , rna)
tm = 2 *at + 4 *gc
print ("melting temperature :" ,tm)
