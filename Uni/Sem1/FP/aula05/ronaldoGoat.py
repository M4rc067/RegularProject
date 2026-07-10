def allMatches(teams):
   assert len(teams) >= 2, "Requires two or more teams!"
   # Your code here...
   matches=[]
   for i in teams:
      for j in teams:
         if i != j:
            matches.append((i,j))
   return matches

def main():
    teams=["SLB","SCP","FCP"]
    matches=allMatches(teams)
    print(matches)

main()