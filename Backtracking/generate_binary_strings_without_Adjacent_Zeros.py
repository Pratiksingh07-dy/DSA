
def validStrings(n: int) -> list[str]:
    result = []

    def backtrack(s):
        if len(s) == n:
            result.append(s)
            return

        # Add 1 (always allowed)
        backtrack(s + "1")

        # Add 0 only if previous character is not 0
        if not s or s[-1] != "0":
            backtrack(s + "0")

    backtrack("")
    return result


n = int(input("Enter n: "))

ans = validStrings(n)

print("Valid Binary Strings:")
print(ans)
