class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
    #  Understand: 
    # Given a string magazine we want to see if ransomNote can be form using letters from magazine
    # Match: HashMaps
    # Plan:
    # Put the values of magazine in a hashMap with the count then loop through ransomNote and if the value of 
    # the letter in the hashMap is zero then it returns false


        magazineHash = {}

        for i in magazine:
            if i not in magazineHash:
                magazineHash[i] = 1
            else:
                magazineHash[i] += 1

        for i in ransomNote:
            if i not in magazineHash or magazineHash[i] == 0:
                return False
            magazineHash[i] -= 1

        return True