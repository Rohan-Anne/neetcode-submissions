class Solution:
    def lemonadeChange(self, bills: List[int]) -> bool:
        billsDict = dict()
        billsDict["5"] = 0
        billsDict["10"] = 0
        for i in range(len(bills)):
            if bills[i] == 5:
                billsDict["5"] += 1
            elif bills[i] == 10:
                billsDict["10"] += 1
                if billsDict["5"] <= 0:
                    return False
                else:
                    billsDict["5"] -= 1
            else:
                if billsDict["10"] >= 1 and billsDict["5"] >= 1:
                    billsDict["10"] -= 1
                    billsDict["5"] -= 1
                elif billsDict["5"] >= 3:
                    billsDict["5"] -= 3
                else:
                    return False
        return True



        