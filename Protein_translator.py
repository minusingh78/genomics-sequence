dna = input ("Enter DNA sequence :") .upper ( ).strip()
rna = dna.replace ("T" , "U")
print("DNA :" , dna)
print("RNA :" , rna)
groups = {
    "phenylalanine" : "UUU UUC" ,
    "leucine" :  "UUA UUG CUU CUC CUA CUG" ,
    "isoleucine" : "AUU AUC AUA" ,
    "methionine(start)" : "AUG"   ,
    "valine" : "GUU GUC GUA GUG" ,
    "serine"  : "UCU UCC UCA UCG AGU AGC" ,
    "froline"  : "CCU CCC CCA CCG"  ,
    "threonine" : "ACU ACC ACA ACG"   ,
    "alanine"   : "GCU GCC GCA GCG"  ,
    "tryosine" : " UAU UAC" ,
    'histadine'  : "CAU CAC"  ,
    "GLUTAMINE" : "CAA CAG" ,
    "aspargine" : "AAU AAC"   ,
      "LYSINE" : "AAA AAG" ,
      "aspartic acid" : "GAU GAC" ,
      "Glutamic acid": "GAA GAG",
      "cysteine": " UGU UGC ",
      "trptophan" : "UGG",
      "arginine": "CGU CGC CGA CGG AGA AGG",
      "glycine" : "GGU GGC GGA GGG",
      "stop" : "UAA UAG UGA "
}

codon_table = {}
for amino_acid , codons in groups.items():
    for codon in codons.split():
         codon_table[codon] = amino_acid
protein =[]


for i in range (0 ,len(rna) - 2,3 ) :
  codon = rna[i :i +3]
  amino_acid = codon_table.get(codon , "unknown")
  print(codon,"-" ,amino_acid )
  protein.append (amino_acid)
print()
print ("protein :" ," -" .join(protein)) 



