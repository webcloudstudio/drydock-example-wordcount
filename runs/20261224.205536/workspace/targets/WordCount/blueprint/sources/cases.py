ENTRY = "wordcount.py"
MULTI = b"one two\nthree  four\n\nfive\n"


def baseline(o):
    def case(cid, stdin, code, stdout, args=()):
        o.expect(cid, list(args), cwd=o.scratch(cid), stdin=stdin, code=code, stdout=stdout)

    case("B01", b"", 0, b"0\n")
    case("B02", b" \t\n\n  \r\n\x0b\x0c", 0, b"0\n")
    case("B03", MULTI, 0, b"5\n")
    case("B04", b"alpha beta", 0, b"2\n")
    case("B05", "café naïve ☕\n".encode(), 0, b"3\n")
    case("B06", b"ok \xff\xfe", 3, b"")
    case("B07", b"x", 2, b"", args=["extra"])
    case("B08", "a b c d e\x1cf\x85g\n".encode(), 0, b"3\n")
