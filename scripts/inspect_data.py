import argparse

parser = argparse.ArgumentParser()

parser.add_argument("--train")
parser.add_argument("--test")
parser.add_argument("--output")

args = parser.parse_args()

print(f"{args.train}")
print(f"{args.test}")
print(f"{args.output}")
