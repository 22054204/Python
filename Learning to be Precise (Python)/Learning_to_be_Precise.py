class Solution:
    def precise(self, a, b):
        num = a / b
        s = str(num)
        resultString = ""
        count = 0
        i = 0
        pointCame = False

        while i < len(s):
            if not pointCame and s[i] != '.':
                resultString += s[i]

            elif s[i] == '.':
                resultString += s[i]
                pointCame = True

            elif pointCame and s[i] != '.':
                resultString += s[i]
                count += 1

            i += 1

            if count == 3:
                break

        while count < 3:
            resultString += '0'
            count += 1

        x = int(resultString.replace('.', ''))

        if i < len(s) and int(s[i]) >= 5:
            x += 1

        resultString = str(x).zfill(4)

        print(resultString[:-3] + "." + resultString[-3:])