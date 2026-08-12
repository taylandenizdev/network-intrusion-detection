# Network Intrusion Detection Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a reproducible NSL-KDD binary classifier that labels each network connection as `Normal` or `Attack` with Random Forest and KNN, then produce evidence for the Final Medium article.

**Architecture:** Keep raw NSL-KDD files under `data/raw/`, schema and loading logic in `src/nsl_kdd/data.py`, preprocessing in `src/nsl_kdd/preprocessing.py`, model construction in `src/nsl_kdd/models.py`, and metric/plot generation in `src/nsl_kdd/evaluation.py`. A single command will load the official train/test files, fit preprocessing only on the training data, train both pipelines, and write comparable metrics and confusion matrices under `reports/`.

**Tech Stack:** Python 3.11+, pandas, NumPy, scikit-learn, Matplotlib, Seaborn, joblib, Markdown.

## Global Constraints

- Work only in `/Users/taylandnz/Desktop/TurkiyeYapayZekaAkademisi/Machine Learning/`.
- Use exactly the NSL-KDD `KDDTrain+.txt` and `KDDTest+.txt` files and preserve their train/test split.
- Map the `normal` label, with an optional trailing period removed, to `Normal`; map every other label to `Attack`.
- Do not use `difficulty_level` as a feature.
- Fit encoders, scalers, and every other preprocessing step only on training data.
- Train only Random Forest and KNN; do not add multiclass classification, SVM, live traffic capture, or deployment.
- Use `random_state=42` for Random Forest and record all model settings in the report.
- Treat `Attack` recall as the primary metric; also report precision, F1-score, accuracy, macro averages, false positives, false negatives, and confusion matrices.
- Do not present benchmark results as live production network performance.
- The user writes the implementation code; each task ends with a small real run or validation result for review.
- Initialize one local Git repository in this directory and create a checkpoint commit after every validated task.
- Do not push to a remote until the remote URL and branch choice are explicitly confirmed.
- Never commit `.venv/`, Python caches, `.DS_Store`, or raw `data/raw/*.txt` files.

---

## File Map

The implementation will create these focused files and directories:

- Create: `.gitignore` — excludes local environments, caches, macOS metadata, artifacts, and raw dataset files.
- Create: `requirements.txt` — runtime dependencies.
- Create: `data/raw/KDDTrain+.txt` — local NSL-KDD training file; do not edit it.
- Create: `data/raw/KDDTest+.txt` — local NSL-KDD test file; do not edit it.
- Create: `data/raw/SOURCE.md` — source URL, download date, file names, and checksums.
- Create: `src/nsl_kdd/__init__.py` — package marker.
- Create: `src/nsl_kdd/schema.py` — the 43 input columns and categorical/numeric column groups.
- Create: `src/nsl_kdd/data.py` — file loading, label normalization, and feature/target separation.
- Create: `src/nsl_kdd/preprocessing.py` — the `ColumnTransformer` used inside both model pipelines.
- Create: `src/nsl_kdd/models.py` — Random Forest and KNN pipeline construction.
- Create: `src/nsl_kdd/evaluation.py` — metrics, false-error counts, and confusion-matrix plotting.
- Create: `scripts/inspect_data.py` — dataset shape, schema, missingness, duplicates, and label summary.
- Create: `scripts/train_and_evaluate.py` — one reproducible training/evaluation entry point.
- Create: `reports/eda_summary.md` — observed data-quality and target-distribution results.
- Create: `reports/metrics.csv` — one row per model with measured test metrics.
- Create: `reports/figures/confusion_matrix_random_forest.png` — Random Forest confusion matrix.
- Create: `reports/figures/confusion_matrix_knn.png` — KNN confusion matrix.
- Create: `README.md` — setup, commands, scope, and interpretation rules.
- Create: `medium_draft.md` — the article draft populated only with measured results.

## Interfaces

Define these functions once and keep later tasks consistent with them:

```python
# src/nsl_kdd/data.py
def load_nsl_kdd(path: Path) -> pd.DataFrame: ...
def to_binary_target(labels: pd.Series) -> pd.Series: ...
def split_features_target(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.Series]: ...

# src/nsl_kdd/preprocessing.py
def build_preprocessor(X: pd.DataFrame) -> ColumnTransformer: ...

# src/nsl_kdd/models.py
def build_model_pipelines(preprocessor: ColumnTransformer) -> dict[str, Pipeline]: ...

# src/nsl_kdd/evaluation.py
def compute_metrics(y_true: pd.Series, y_pred: np.ndarray) -> dict[str, float]: ...
def save_confusion_matrix(y_true: pd.Series, y_pred: np.ndarray, model_name: str, output_path: Path) -> None: ...
```

The `train_and_evaluate.py` script consumes these interfaces in this order: load → split → build preprocessor → build two pipelines → fit on train → predict test → compute metrics → save reports.

## Git Checkpoint Workflow

Run these commands only from the project directory and only after the task's validation command succeeds:

```bash
git status --short
git add <explicit-task-files>
git diff --cached --check
git commit -m "<task-specific message>"
git status --short
```

Use explicit file paths in `git add`; do not use `git add .`. Do not push until a remote and branch have been explicitly chosen.

### Task 0: Initialize local Git history

**Files:**
- Create: `.gitignore`
- Track: `docs/superpowers/specs/2026-08-12-network-intrusion-detection-design.md`
- Track: `docs/superpowers/plans/2026-08-12-network-intrusion-detection.md`
- Track: `requirements.txt`
- Track: `src/nsl_kdd/__init__.py`

**Interfaces:**
- Produces the local `main` branch and the first reproducible checkpoint before implementation files are added.

- [ ] **Step 1: Create the ignore rules**

Create `.gitignore` with exactly:

```text
.venv/
__pycache__/
*.py[cod]
.pytest_cache/
.ruff_cache/
.DS_Store
artifacts/
data/raw/*.txt
```

- [ ] **Step 2: Initialize the repository**

Run:

```bash
git init -b main
git status --short --ignored
```

Expected: the repository is on branch `main`; `.venv/`, `.DS_Store`, and any raw `.txt` files are ignored.

- [ ] **Step 3: Create the initial checkpoint**

Run:

```bash
git add .gitignore requirements.txt src/nsl_kdd/__init__.py \
  docs/superpowers/specs/2026-08-12-network-intrusion-detection-design.md \
  docs/superpowers/plans/2026-08-12-network-intrusion-detection.md
git diff --cached --check
git commit -m "chore: initialize intrusion detection project"
git status --short
```

Expected: the commit succeeds and `git status --short` is empty. Do not add `.venv/` or raw dataset files.

### Task 1: Create the minimal runnable project

**Files:**
- Create: `requirements.txt`
- Create: `src/nsl_kdd/__init__.py`
- Create: `scripts/inspect_data.py`
- Create: `scripts/train_and_evaluate.py`
- Create: `README.md`
- Create: directories `data/raw/`, `reports/figures/`, and `artifacts/`

**Interfaces:**
- Produces the package path `src/nsl_kdd/` and the two command entry points used by every later task.

- [ ] **Step 1: Create the directory structure**

Run from the project directory:

```bash
mkdir -p data/raw reports/figures artifacts src/nsl_kdd scripts
```

- [ ] **Step 2: Create the isolated environment**

Run these commands from the project directory:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
```

Expected: the shell prompt shows the active `.venv` environment.

- [ ] **Step 3: Install direct dependencies and freeze the working environment**

Install only the libraries used directly by the project, then capture the complete resolved environment:

```bash
python -m pip install numpy pandas scikit-learn matplotlib seaborn joblib
python -m pip freeze > requirements.txt
```

Expected: `requirements.txt` contains pinned versions for the installed packages and their transitive dependencies. Because the environment is clean, unrelated global packages are not included.

- [ ] **Step 4: Add package markers and command help**

Create an empty `src/nsl_kdd/__init__.py`. Make both scripts expose an `argparse` help screen with these commands:

```bash
python scripts/inspect_data.py --help
python scripts/train_and_evaluate.py --help
```

Expected: both commands exit successfully and display their options; neither command should try to load data during `--help`.

- [ ] **Step 5: Add the initial README scope**

Write the project scope in `README.md` with these exact decisions: NSL-KDD, binary `Normal`/`Attack`, Random Forest + KNN, Attack recall as primary metric, and no live traffic/deployment claim.

- [ ] **Step 6: Run the first validation**

Run:

```bash
python -m compileall -q src scripts
```

Expected: exit code 0. This validates the empty package and command modules before data logic is added.

- [ ] **Step 7: Create the skeleton checkpoint**

Run:

```bash
git add requirements.txt src/nsl_kdd/__init__.py scripts/inspect_data.py scripts/train_and_evaluate.py README.md
git diff --cached --check
git commit -m "chore: add runnable project skeleton"
git status --short
```

Expected: the commit succeeds and only intentionally untracked local files, if any, remain.

### Task 2: Download and verify the NSL-KDD files

**Files:**
- Create: `data/raw/KDDTrain+.txt`
- Create: `data/raw/KDDTest+.txt`
- Create: `data/raw/SOURCE.md`
- Create: `src/nsl_kdd/schema.py`
- Modify: `scripts/inspect_data.py`

**Interfaces:**
- Produces `NSL_KDD_COLUMNS`, `NUMERIC_COLUMNS`, `CATEGORICAL_COLUMNS`, and `load_nsl_kdd(path)` for Tasks 3–5.

- [ ] **Step 1: Download the exact train and test files**

Use the NSL-KDD record at `https://zenodo.org/records/17424143` and save only these files with these exact names:

```text
data/raw/KDDTrain+.txt
data/raw/KDDTest+.txt
```

Do not use the 20-percent subset and do not rename a CSV with an unverified schema to one of these names.

- [ ] **Step 2: Record source evidence and checksums**

Write `data/raw/SOURCE.md` with the source URL, file names, download date `2026-08-12`, and the checksums shown by the Zenodo record:

```text
KDDTrain+.txt  md5 120b13c9092ab72d4902f2079143cc2c
KDDTest+.txt   md5 1e53a506c102628114ca1b1fa509b6a8
```

Verify local files with:

```bash
md5 data/raw/KDDTrain+.txt
md5 data/raw/KDDTest+.txt
```

Expected: the printed values match `SOURCE.md`. If the downloaded mirror produces different checksums, stop and record the actual source/checksum instead of silently mixing files.

- [ ] **Step 3: Define the NSL-KDD schema**

In `src/nsl_kdd/schema.py`, define the following ordered columns:

```python
NSL_KDD_COLUMNS = [
    "duration", "protocol_type", "service", "flag", "src_bytes", "dst_bytes",
    "land", "wrong_fragment", "urgent", "hot", "num_failed_logins",
    "logged_in", "num_compromised", "root_shell", "su_attempted", "num_root",
    "num_file_creations", "num_shells", "num_access_files", "num_outbound_cmds",
    "is_host_login", "is_guest_login", "count", "srv_count", "serror_rate",
    "srv_serror_rate", "rerror_rate", "srv_rerror_rate", "same_srv_rate",
    "diff_srv_rate", "srv_diff_host_rate", "dst_host_count", "dst_host_srv_count",
    "dst_host_same_srv_rate", "dst_host_diff_srv_rate",
    "dst_host_same_src_port_rate", "dst_host_srv_diff_host_rate",
    "dst_host_serror_rate", "dst_host_srv_serror_rate", "dst_host_rerror_rate",
    "dst_host_srv_rerror_rate", "label", "difficulty_level",
]
```

Define `CATEGORICAL_COLUMNS = ["protocol_type", "service", "flag"]` and define `NUMERIC_COLUMNS` as every column before `label` and `difficulty_level` that is not in `CATEGORICAL_COLUMNS`.

- [ ] **Step 4: Implement and smoke-test `load_nsl_kdd`**

Implement `load_nsl_kdd(path: Path) -> pd.DataFrame` with `header=None`, `names=NSL_KDD_COLUMNS`, and no target transformation inside the loader. The loader must raise `FileNotFoundError` when the supplied path does not exist.

Run:

```bash
python -c "from pathlib import Path; from src.nsl_kdd.data import load_nsl_kdd; print(load_nsl_kdd(Path('data/raw/KDDTrain+.txt')).shape)"
```

Expected for the full standard file: `(125973, 43)`. The test file should later report `(22544, 43)`.

- [ ] **Step 5: Make `inspect_data.py` produce the first EDA report**

Add arguments `--train`, `--test`, and `--output`. The script must write `reports/eda_summary.md` containing each file's shape, column names, data types, null counts, duplicate count, and raw label value counts.

Run:

```bash
python scripts/inspect_data.py \
  --train data/raw/KDDTrain+.txt \
  --test data/raw/KDDTest+.txt \
  --output reports/eda_summary.md
```

Expected: one report file exists, both data shapes are recorded, and the report makes the class distribution visible before modeling.

- [ ] **Step 6: Create the data-inspection checkpoint**

Run:

```bash
git add data/raw/SOURCE.md src/nsl_kdd/schema.py src/nsl_kdd/data.py scripts/inspect_data.py reports/eda_summary.md
git diff --cached --check
git commit -m "feat: add NSL-KDD data inspection"
git status --short
```

Expected: the schema and observed EDA report are committed; raw `.txt` files remain ignored.

### Task 3: Normalize the target and build leakage-safe preprocessing

**Files:**
- Modify: `src/nsl_kdd/data.py`
- Create: `src/nsl_kdd/preprocessing.py`
- Modify: `src/nsl_kdd/schema.py`
- Modify: `scripts/train_and_evaluate.py`

**Interfaces:**
- Consumes `load_nsl_kdd` and the schema constants from Task 2.
- Produces `to_binary_target`, `split_features_target`, and `build_preprocessor` with the exact signatures defined above.

- [ ] **Step 1: Implement robust binary label mapping**

Implement `to_binary_target(labels: pd.Series) -> pd.Series` with this behavior:

```python
normalized = labels.astype("string").str.strip().str.rstrip(".").str.lower()
target = normalized.where(normalized.eq("normal"), "attack")
target = target.map({"normal": "Normal", "attack": "Attack"})
```

Expected: the returned series contains exactly `Normal` and `Attack`, regardless of a trailing period in the source labels.

- [ ] **Step 2: Implement feature/target separation**

Implement `split_features_target(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.Series]` so it:

1. Calls `to_binary_target(df["label"])`.
2. Drops both `label` and `difficulty_level` from `X`.
3. Returns `X` with the 41 network features and `y` with the binary target.

Add these checks in the function or the calling script:

```python
assert "label" not in X.columns
assert "difficulty_level" not in X.columns
assert set(y.unique()) == {"Normal", "Attack"}
```

- [ ] **Step 3: Build the preprocessing transformer**

Implement `build_preprocessor(X: pd.DataFrame) -> ColumnTransformer` with:

```python
numeric_pipeline = Pipeline([
    ("scaler", StandardScaler()),
])

categorical_pipeline = Pipeline([
    ("one_hot", OneHotEncoder(handle_unknown="ignore", sparse_output=True)),
])
```

Route `NUMERIC_COLUMNS` to `numeric_pipeline` and `CATEGORICAL_COLUMNS` to `categorical_pipeline`, and set `remainder="drop"`. The transformer must not be fitted while it is being built.

- [ ] **Step 4: Verify the train-only fit rule**

In a temporary smoke check inside `scripts/train_and_evaluate.py`, load train and test separately, split both, build a fresh preprocessor from `X_train`, and use `fit_transform(X_train)` followed by `transform(X_test)`. Do not call `fit` or `fit_transform` on `X_test`.

Expected: transformed train and test matrices have the same number of columns, and the script prints the two target distributions.

- [ ] **Step 5: Run the preprocessing validation**

Run:

```bash
python -m compileall -q src scripts
python scripts/train_and_evaluate.py --help
```

Expected: exit code 0 for both commands. No model should be trained until Task 4 adds model construction.

- [ ] **Step 6: Create the preprocessing checkpoint**

Run:

```bash
git add src/nsl_kdd/data.py src/nsl_kdd/schema.py src/nsl_kdd/preprocessing.py scripts/train_and_evaluate.py
git diff --cached --check
git commit -m "feat: add leakage-safe preprocessing"
git status --short
```

Expected: the binary target mapping and train-only preprocessing changes are committed.

### Task 4: Train exactly Random Forest and KNN

**Files:**
- Create: `src/nsl_kdd/models.py`
- Modify: `scripts/train_and_evaluate.py`
- Modify: `README.md`

**Interfaces:**
- Consumes `build_preprocessor`, `split_features_target`, and the official train/test files.
- Produces `build_model_pipelines(preprocessor) -> dict[str, Pipeline]` with keys exactly `"random_forest"` and `"knn"`.

- [ ] **Step 1: Define the two model configurations**

Implement `build_model_pipelines` with these fixed starting configurations:

```python
RandomForestClassifier(
    n_estimators=200,
    random_state=42,
    n_jobs=-1,
    class_weight="balanced",
)

KNeighborsClassifier(
    n_neighbors=5,
    weights="distance",
    n_jobs=-1,
)
```

Create one `Pipeline` per model. Clone the preprocessor for each pipeline so fitting one model cannot reuse fitted state from the other. Do not add hyperparameter search.

- [ ] **Step 2: Add the training loop**

In `scripts/train_and_evaluate.py`, load `KDDTrain+.txt` and `KDDTest+.txt`, split features/targets, build the two pipelines, and run:

```python
for model_name, pipeline in pipelines.items():
    pipeline.fit(X_train, y_train)
    predictions = pipeline.predict(X_test)
    # pass model_name, y_test, and predictions to evaluation functions
```

Keep the official test set untouched until `predict`.

- [ ] **Step 3: Add command-line paths**

Support these arguments with these defaults:

```text
--train data/raw/KDDTrain+.txt
--test data/raw/KDDTest+.txt
--metrics-output reports/metrics.csv
--figures-dir reports/figures
```

- [ ] **Step 4: Run the first full training smoke test**

Run:

```bash
python scripts/train_and_evaluate.py
```

Expected: both model names appear in the terminal output, both models finish without a test-set fitting error, and the script reaches the evaluation stage for both models.

- [ ] **Step 5: Create the model checkpoint**

Run:

```bash
git add src/nsl_kdd/models.py scripts/train_and_evaluate.py README.md
git diff --cached --check
git commit -m "feat: add Random Forest and KNN pipelines"
git status --short
```

Expected: both model pipeline definitions and the training loop are committed.

### Task 5: Generate comparable metrics and confusion matrices

**Files:**
- Create: `src/nsl_kdd/evaluation.py`
- Modify: `scripts/train_and_evaluate.py`
- Create: `reports/metrics.csv`
- Create: `reports/figures/confusion_matrix_random_forest.png`
- Create: `reports/figures/confusion_matrix_knn.png`

**Interfaces:**
- Consumes `y_test` and each model's predictions.
- Produces a metrics dictionary with stable keys and one confusion matrix PNG per model.

- [ ] **Step 1: Implement `compute_metrics`**

Implement `compute_metrics(y_true, y_pred)` using `classification_report(..., output_dict=True, zero_division=0)` and `confusion_matrix(..., labels=["Normal", "Attack"])`. Return these exact keys:

```text
accuracy
precision_attack
recall_attack
f1_attack
precision_macro
recall_macro
f1_macro
true_negative
false_positive
false_negative
true_positive
```

Use the confusion matrix order `Normal`, `Attack`, then unpack it as `tn, fp, fn, tp`.

- [ ] **Step 2: Implement confusion-matrix plotting**

Implement `save_confusion_matrix` with:

- row labels `Actual: Normal`, `Actual: Attack`;
- column labels `Predicted: Normal`, `Predicted: Attack`;
- integer annotations in every cell;
- a title containing the model name;
- `tight_layout()` before saving.

- [ ] **Step 3: Write the metrics CSV**

Create a two-row DataFrame with `model` as the first column and the exact metric keys from Step 1 as the remaining columns. Save it with `index=False` to `reports/metrics.csv`.

- [ ] **Step 4: Run and inspect the evaluation output**

Run:

```bash
python scripts/train_and_evaluate.py
python -c "import pandas as pd; df = pd.read_csv('reports/metrics.csv'); print(df.to_string(index=False))"
```

Expected: exactly two rows named `random_forest` and `knn`; every rate metric is between 0 and 1; false-positive and false-negative columns are non-negative integers; both PNG files exist.

- [ ] **Step 5: Record the interpretation without inventing numbers**

Add to `README.md` a short interpretation rule: select the stronger model using Attack recall and F1-score together, then explain the false-negative trade-off. Do not write metric values in README or Medium until they have been read from `reports/metrics.csv`.

- [ ] **Step 6: Create the evaluation checkpoint**

Run:

```bash
git add src/nsl_kdd/evaluation.py scripts/train_and_evaluate.py reports/metrics.csv reports/figures/confusion_matrix_random_forest.png reports/figures/confusion_matrix_knn.png README.md
git diff --cached --check
git commit -m "feat: add intrusion detection evaluation reports"
git status --short
```

Expected: the two-model metrics table and both confusion matrices are committed.

### Task 6: Produce the Medium-ready project record

**Files:**
- Modify: `README.md`
- Create: `medium_draft.md`
- Modify: `reports/eda_summary.md`
- Use: `reports/metrics.csv`
- Use: `reports/figures/confusion_matrix_random_forest.png`
- Use: `reports/figures/confusion_matrix_knn.png`

**Interfaces:**
- Consumes only observed dataset summaries, measured metrics, generated figures, and the approved design decisions.
- Produces a reproducible README and a Turkish Medium draft with no fabricated result.

- [ ] **Step 1: Complete the README reproducibility section**

Document these commands exactly:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python scripts/inspect_data.py --train data/raw/KDDTrain+.txt --test data/raw/KDDTest+.txt --output reports/eda_summary.md
python scripts/train_and_evaluate.py
```

Also document the binary label mapping, the train-only preprocessing rule, the primary metric, and the fact that this is an offline benchmark experiment rather than a live IDS.

- [ ] **Step 2: Write the Medium draft headings**

Create `medium_draft.md` with these headings in order:

```markdown
# Ağ Trafiğinde Saldırı Tespiti: Random Forest ve KNN Karşılaştırması
## Problem ve Proje Amacı
## NSL-KDD Veri Seti
## Veri Hazırlama
## Kullanılan Modeller
## Değerlendirme Metrikleri
## Model Sonuçları
## False Positive ve False Negative Analizi
## Sınırlılıklar
## Sonuç
```

- [ ] **Step 3: Populate the measured-results section**

Copy the two rows from `reports/metrics.csv` into a Markdown table. Include the two generated confusion matrices with relative links from the draft:

```markdown
![Random Forest confusion matrix](reports/figures/confusion_matrix_random_forest.png)
![KNN confusion matrix](reports/figures/confusion_matrix_knn.png)
```

Explain which model has the higher Attack recall, which model has the stronger F1-score, and whether the difference in false negatives changes the practical choice. Use only measured values.

- [ ] **Step 4: Add limitations and conclusion**

State that NSL-KDD is a labeled benchmark dataset, that the experiment does not observe live packets, and that results cannot be presented as a production network-security guarantee. End with the chosen model and the metric-based reason for choosing it.

- [ ] **Step 5: Perform final local verification**

Run:

```bash
python -m compileall -q src scripts
python scripts/inspect_data.py --train data/raw/KDDTrain+.txt --test data/raw/KDDTest+.txt --output reports/eda_summary.md
python scripts/train_and_evaluate.py
test -s reports/metrics.csv
test -s reports/figures/confusion_matrix_random_forest.png
test -s reports/figures/confusion_matrix_knn.png
```

Expected: every command exits 0, the metrics CSV has two model rows, both figures are non-empty, and the Medium draft refers only to the final measured run.

- [ ] **Step 6: Create the Medium checkpoint**

Run:

```bash
git add README.md medium_draft.md reports/eda_summary.md reports/metrics.csv reports/figures/confusion_matrix_random_forest.png reports/figures/confusion_matrix_knn.png
git diff --cached --check
git commit -m "docs: add Final Medium project draft"
git status --short
```

Expected: the final local checkpoint contains the reproducibility instructions, measured results, figures, and Medium draft.

## Plan Self-Review

- Spec coverage: data source and schema are covered by Task 2; binary mapping and leakage prevention by Task 3; both required models by Task 4; all required metrics and confusion matrices by Task 5; Medium structure and limitations by Task 6.
- Placeholder scan: no unresolved marker or unspecified implementation step is required; every task has named files, interfaces, commands, and expected validation output.
- Type consistency: `load_nsl_kdd` feeds `split_features_target`; `build_preprocessor` feeds `build_model_pipelines`; each pipeline produces predictions consumed by `compute_metrics` and `save_confusion_matrix`.
- Scope check: the plan contains one binary tabular ML project, one article output, and a local Git history for its checkpoints; no independent subsystem requires a separate plan.
