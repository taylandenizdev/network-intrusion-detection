import argparse
from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parent.parent

columns = [
    "duration", "protocol_type", "service", "flag", "src_bytes", "dst_bytes",
    "land", "wrong_fragment", "urgent", "hot", "num_failed_logins",
    "logged_in", "num_compromised", "root_shell", "su_attempted", "num_root",
    "num_file_creations", "num_shells", "num_access_files", "num_outbound_cmds",
    "is_host_login", "is_guest_login", "count", "srv_count", "serror_rate",
    "srv_serror_rate", "rerror_rate", "srv_rerror_rate", "same_srv_rate",
    "diff_srv_rate", "srv_diff_host_rate", "dst_host_count", "dst_host_srv_count",
    "dst_host_same_srv_rate", "dst_host_diff_srv_rate",
    "dst_host_same_src_port_rate", "dst_host_srv_diff_host_rate",
    "dst_host_serror_rate", "dst_host_srv_serror_rate",
    "dst_host_rerror_rate", "dst_host_srv_rerror_rate",
    "label", "difficulty_level",
]

def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--train-input",
        default=PROJECT_ROOT / "data" / "raw" / "KDDTrain+.txt",
        type=Path,
    )
    parser.add_argument(
        "--test-input",
        default=PROJECT_ROOT / "data" / "raw" / "KDDTest+.txt",
        type=Path,
    )
    parser.add_argument(
        "--output-dir",
        default=PROJECT_ROOT / "data" / "processed",
        type=Path,
    )
    return parser.parse_args()


def convert_file(input_path: Path, output_path: Path) -> pd.DataFrame:
    dataframe = pd.read_csv(
        input_path,
        sep="\t",
        header=None,
        names=columns,
    )
    dataframe.to_csv(output_path, index=False)
    return dataframe


def main() -> None:
    args = parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)

    train_df = convert_file(
        args.train_input,
        args.output_dir / "train.csv",
    )
    test_df = convert_file(
        args.test_input,
        args.output_dir / "test.csv",
    )

    print(f"Train shape: {train_df.shape}")
    print(f"Test shape: {test_df.shape}")


if __name__ == "__main__":
    main()
