class Solution:

    def encode(self, strs: List[str]) -> str:
        out = str(len(strs)) + "/#"
        out += "/#".join(strs)
        print(out)

        return out

    def decode(self, s: str) -> List[str]:
        l = s.split("/#")
        num = int(l[0])

        return [] if num == 0 else l[1:]