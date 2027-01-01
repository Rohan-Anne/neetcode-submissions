class Solution:
    def simplifyPath(self, path: str) -> str:
        stack = []
        currentString = "" 
        index = 0
        while index < len(path):
            print(stack)
            if path[index] == "/":
                if currentString == "..":
                    if stack: stack.pop()
                elif currentString != "" and currentString != ".":
                    stack.append(currentString)
                while index < len(path) and path[index] == "/":
                    index += 1
                currentString = ""
            else:
                currentString += path[index]
                index += 1
        if currentString == "..":
            if stack: stack.pop()
        elif currentString != "" and currentString != ".":
            stack.append(currentString)

        simplePath = "/"
        for i in range(len(stack)):
            simplePath += stack[i]
            simplePath += "/"
        if len(simplePath) > 1 and simplePath[-1] == "/":
            simplePath = simplePath[:-1]
        return simplePath
        


        



        
        