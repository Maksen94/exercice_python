def convertir_note(texte) :
    try :
       return float(texte)
    except ValueError :
       return None



def moyenne(valeurs):
    notes_valides = []
    
    for i in valeurs:
        note_convertie = convertir_note(i)
        if note_convertie is not None:
            notes_valides.append(note_convertie)
    if len(notes_valides) == 0:
        return 0
        
    return sum(notes_valides) / len(notes_valides)

def mention(note) :
    if note <= 5 :
      return("très mauvais")
    elif note <= 10 :
      return("mauvais")
    elif note <= 15 :
      return("bien")
    else :
      return("excellent")

