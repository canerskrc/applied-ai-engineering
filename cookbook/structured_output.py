"""python -m cookbook.structured_output"""
from aae.structured import parse_record

if __name__ == "__main__":
    print(parse_record('{"sku":"A1","quantity":5}', {"sku":str, "quantity":int}))
