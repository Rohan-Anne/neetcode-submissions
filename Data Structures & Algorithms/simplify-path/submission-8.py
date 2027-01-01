class Solution:
    def simplifyPath(self, path: str) -> str:
        path = path + "/"
        stack = []
        current = []
        index = 0
        while index < len(path):
            print(stack)
            if path[index] == "/":
                currentString = "".join(current)
                if currentString == "..":
                    if stack: stack.pop()
                elif currentString != "" and currentString != ".":
                    stack.append(currentString)
                while index < len(path) and path[index] == "/":
                    index += 1
                current = []
            else:
                current.append(path[index])
                index += 1
        
        simplePath = "/"
        for i in range(len(stack)):
            simplePath += stack[i]
            simplePath += "/"
        if len(simplePath) > 1 and simplePath[-1] == "/":
            simplePath = simplePath[:-1]
        return simplePath
        


        



        
        