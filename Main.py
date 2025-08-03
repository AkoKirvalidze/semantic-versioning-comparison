from functools import total_ordering


# I am using total ordering for compare operations
@total_ordering
class Version:
    def __init__(self, version):
        self.version = version
        self.release_parts, self.prerelease_parts = self.parse(version)

    # first, we need to get the parts from a version, though where is major, minor and patch part
    # we only need two actually main (major) and prerelease (minor and patch)
    def parse(self, version):
        self.version = version

        if "-" in self.version:
            # naming main to a variable is not a good choice since I have to run program in main thread, so I named it release insted
            release, prerelease = self.version.split("-", 1)
            prerelease_parts = prerelease.split(".")
        else:
            release = self.version
            prerelease_parts = None

        release_parts = [int(i) for i in release.split(".")]
        return release_parts, prerelease_parts

    # I will only write compare function for prerelease part of the version because python can already compare lists
    # to each other, so I will compare string part of the version
    def compare(self, other):
        prerelease_one = self.prerelease_parts
        prerelease_two = other.prerelease_parts

        if prerelease_one is None or prerelease_two is None:
            return 0  # there is no prerelease so its equal
        elif prerelease_one is None:
            return 1  # if the left argument is higher in this case prerelaese_one  because it does not have prerelase parts so it is more stable, this also works in python built-in compare operations so i am using same logic here
        elif prerelease_two is None:
            return -1

        # If both versions have prerelease parts
        for p1, p2 in zip(prerelease_one, prerelease_two):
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
        if len(prerelease_one) > len(prerelease_two):
            return 1
        elif len(prerelease_one) < len(prerelease_two):
            return -1
        return 0

    def __eq__(self, other):
        return self.release_parts == other.release_parts and self.compare(other) == 0

    def __lt__(self, other):
        if self.release_parts < other.release_parts:
            return True
        elif self.release_parts > other.release_parts:
            return False
        return self.compare(other) == -1

    def __repr__(self):
        return f"Version('{self.version}')"


def main():
    to_test = [
        ("1.1.3", "2.2.3"),
        ("1.3.0", "0.3.0"),
        ("0.3.0", "1.2.42"),
        ("1.3.42", "42.3.1"),
        ("1.0.10-alpha.beta", "1.0.0-rc.1"),
    ]

    for left, right in to_test:
        v1 = Version(left)
        v2 = Version(right)

        print(f"{v1} < {v2} is {v1 < v2}")
        print(f"{v1} > {v2} is {v1 > v2}")
        print(f"{v1} == {v2} is {v1 == v2}")
        print("-------")


if __name__ == "__main__":
    main()
