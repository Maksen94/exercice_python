from exercice_base_python.exercie_5.outils import convertir_note, mention, moyenne

notes_brutes = ["12.5", "15", "abc", "9", "18.5"]
for note in notes_brutes : 
    print(convertir_note(note))

print(f"moyenne = ",moyenne(notes_brutes))
print(f"Mention : ", mention(moyenne(notes_brutes)))