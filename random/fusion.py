def fusion(lsta,lstb):
    '''
    si lsta et lstb sont triées dans l'ordere croissant alors la fonction
    retourne une fusion triée des listes
    '''
    i = 0
    j = 0 
    reponse = []
    while i < len(lsta) and j < len(lstb):
        if lsta[i]<= lstb[j]:
            reponse.append(lsta[i])
            i += 1
        else:
            response.append(lstb[j])
            j += 1
    if i == len(lsta):
        while j <len(lstb):
            response.append(lstb[j])
    else:
        while j== len(lstb):
            response.append(lsta[i])
    return response     


liste1 =[1,4,5,9]
liste2 = [2,9,10]
fusion(liste1, liste2)


