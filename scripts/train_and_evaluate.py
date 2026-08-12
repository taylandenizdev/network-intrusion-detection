import argparse

parser = argparse.ArgumentParser()

parser.add_argument("--train")
parser.add_argument("--test")
parser.add_argument("--metrics-output")
parser.add_argument("--figures-dir")

args = parser.parse_args()

print(f"{args.train}")
print(f"{args.test}")
print(f"{args.metrics_output}")
print(f"{args.figures_dir}")
