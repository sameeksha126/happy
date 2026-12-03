def summarise(*score, **meta):
    avg = sum(score) / len(score)
    return{"average":avg, "details":meta}
print(summarise(50,60,80,subject="meta",term=1))
