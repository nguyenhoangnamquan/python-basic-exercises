def menu_is_boring(meals):
    """Given a list of meals served over some period of time, return True if the
    same meal has ever been served two days in a row, and False otherwise.
    """
    i=0
    if len(meals)==0:
        return False
    else:
        for meal in meals:
            if i+1>len(meals)-1:
                return False
            elif meals[i]==meals[i+1]:
                return True
            else:
                i+=1
                if i == len(meals)-1:return False
meals=[]
print(menu_is_boring(meals))