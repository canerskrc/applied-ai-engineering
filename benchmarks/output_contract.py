import json
from aae.structured import parse_record


def run():
    inputs = [('{"id":"a","count":2}', True), ('{"id":"a"}', False),
              ('{"id":"a","count":true}', False), ('not json', False),
              ('{"id":"a","count":2,"extra":0}', False)]
    results = []
    for raw, expected in inputs:
        try:
            parse_record(raw, {"id": str, "count": int})
            accepted = True
        except ValueError:
            accepted = False
        results.append({"input": raw, "expected": expected, "accepted": accepted})
    return results


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
