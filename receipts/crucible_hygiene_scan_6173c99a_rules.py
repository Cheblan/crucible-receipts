    Rule(
        "internal-tracker-id",
        re.compile(r"(?<![A-Za-z0-9])(?:W(?:0[1-9]|[1-9]\d{0,2})-\d{1,3}[a-z]?|(?i:abs-\d+)|Abs\d+)(?![A-Za-z0-9])"),
        "internal agent tracker ID",
    ),
    Rule(
        "copyleft-or-proprietary-ref",
        re.compile(
            r"(?<![A-Za-z0-9])(?:"
            r"Cheblan/faf(?:[-_]archive)?"
            r"|Cheblan"
            r"|faf[-_]archive"
            r"|peonist[-_]ai(?:/halogen[-_][A-Za-z0-9]+(?:[._-][A-Za-z0-9]+)*)?"
            r"|halogen[-_]flash[-_]server"
            r")(?![A-Za-z0-9])",
            re.IGNORECASE,
        ),
        "unallowlisted copyleft or proprietary repository reference",
    ),
)

