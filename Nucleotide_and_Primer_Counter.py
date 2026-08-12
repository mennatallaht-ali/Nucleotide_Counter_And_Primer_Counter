Raw_Sequence = input("Please enter your sequence: ")

# Clean up the sequence
dna_sequence = Raw_Sequence.strip().upper()

#Check if the inserted sequence is valid
is_valid = True

# We check every single letter in the sequence one by one 
for base in dna_sequence:
    #If the letter is NOT one of hte accepted bases 
    if base not in "ATCG":
        is_valid = False
        break

# If the sequence is valid, run the rest of the analysis
if is_valid == False:
    print("You have inserted an invalid sequence")
else:
    print(f"\nAnalyzing sequence of length {len(dna_sequence)}")

    #Counting each nucleotide 
    A_count = dna_sequence.count("A")
    T_count = dna_sequence.count("T")
    G_count = dna_sequence.count("G")
    C_count = dna_sequence.count("C")
    
    #Producing the results
    print(" ---- Nucleotide count successful ----")
    print(f" Number of Adenosine Bases (A) : {A_count}")
    print(f" Number of Adenosine Bases (G) : {G_count}")
    print(f" Number of Adenosine Bases (T) : {T_count}")
    print(f" Number of Adenosine Bases (C) : {C_count}")

    if len(dna_sequence) >= 20:
        forward_primer = dna_sequence[0:20]
        print(f"\nSuggested Forward Primer (first 20 bp): {forward_primer}")

        #Calculate Tm specifically for the primer
        Primer_A = forward_primer.count("A")
        Primer_T = forward_primer.count("T")
        Primer_G = forward_primer.count("G")
        Primer_C = forward_primer.count("C")

        # The Wallace Rule equation 
        tm = 2 * (Primer_A + Primer_T) + 4 * (Primer_C + Primer_G)
        print(f"Primer Melting Temperature (Tm): {tm}°C")

        #Calculate the GC content 
        gc_content = (Primer_C + Primer_G)
        print(f"GC content of the primer: {gc_content}")

        primer_length = len(forward_primer)
        gc_content_percent = (gc_content / primer_length) * 100

        gc_content_percent_rounded = round(gc_content_percent, 1)
        print(f"Primer GC Content: {gc_content_percent_rounded}%")

        # check if GC content is suitable
        if gc_content_percent_rounded < 40.0 or gc_content_percent_rounded > 60:
            print(" WARNING: GC content is outside the ideal 40 - 60% range. PCR efficiency may be reduced ")
        else:
            print(" STATUS: GC content is within the optimal range")
    
    else:
        print("Sequence is too short to generate a 20 bp primer.")