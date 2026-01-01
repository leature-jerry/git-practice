def to_lines(items):
    return [i["title"] for i in items]

def to_csv(items):
    return ",".join(to_lines(items))
