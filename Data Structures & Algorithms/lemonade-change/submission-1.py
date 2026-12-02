class Solution:
    def lemonadeChange(self, bills: List[int]) -> bool:
        m = {"five": 0, "10": 0, "20": 0}
        
        for i in bills:
            if i == 5:
                m["five"] += 1
                continue
            elif i == 10:
                if m["five"] > 0:
                    m["five"] -= 1
                    m["10"] += 1
                else:
                    return False
            elif i == 20:
                if m["10"] > 0 and m["five"] > 0:
                    m["10"] -= 1
                    m["five"] -= 1
                    m["20"] += 1
                elif m["10"] <= 0 and m["five"] >= 3:
                    m["five"] -= 3
                    m["20"] += 1
                else:
                    return False
        return True

        