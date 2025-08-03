class Version:
    def __init__(self, version):
        self.version = version
        self.release_parts, self.prerelease_parts = self.parse(version)

    # first, we need to get the parts from a version, though where is major, minor and patch part
    # we only need two parts: main part (major) and prerelease (minor and patch)
    def parse(self, version):
        self.version = version

        if "-" in self.version:
            # naming main to a variable is not a good choice in python, so I named it release insted
            release, prerelease = self.version.split("-", 1)
            prerelease_parts = prerelease.split(".")
        else:
            release = self.version
            prerelease_parts = None

        release_parts = [int(i) for i in release.split(".")]
        return release_parts, prerelease_parts

    # So here I will not use python built in compare methods, and I only use this function just for fun :)
    def compare(self, other):
        pre_one = self.prerelease_parts
        pre_two = other.prerelease_parts

        # First, I compare main release parts
        if self.release_parts > other.release_parts:
            return 1
        elif self.release_parts < other.release_parts:
            return -1

        # naming main to a variable is not a good choice since I have to run program in main thread, so I named it release insted
        if pre_one is None or pre_two is None:
            return 0  # there is no prerelease so its equal
        elif pre_one is None:
            return 1  # if the left argument is higher in this case prerelaese_one  because it does not have prerelase parts so it is more stable, this also works in python built-in compare operations so i am using same logic here
        elif pre_two is None:
            return -1

        # If both versions have prerelease parts
        for p1, p2 in zip(pre_one, pre_two):
            if p1.isdigit() and p2.isdigit():
                if int(p1) > int(p2):
                    return 1
                elif int(p1) < int(p2):
                    return -1
            elif p1.isdigit():
                return -1
            elif p2.isdigit():
                return 1
            else:
                if p1 > p2:
                    return 1
                elif p1 < p2:
                    return -1

        # If we reached here, compare by length (e.g., 1.0.0-alpha vs 1.0.0-alpha.1)
        if len(pre_one) > len(pre_two):
            return 1
        elif len(pre_one) < len(pre_two):
            return -1
        return 0


def main():
    tests = [
        ("1.0.0", "2.0.0", -1),
        ("1.0.0", "1.42.0", -1),
        ("1.2.0", "1.2.42", -1),
        ("1.1.0-alpha", "1.2.0-alpha.1", -1),
        ("1.2.1", "1.0.10-alpha.beta", 1),
        ("1.0.0", "1.0.0", 0),
    ]

    for v1_str, v2_str, expected in tests:
        v1 = Version(v1_str)
        v2 = Version(v2_str)
        result = v1.compare(v2)
        status = "PASS" if result == expected else f"FAIL (got {result})"
        print(f"Compare({v1_str}, {v2_str}) = {expected} → {status}")


if __name__ == "__main__":
    main()
