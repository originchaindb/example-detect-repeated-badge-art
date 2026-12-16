# Detect repeated badge art

**Mint collecting** · [Watch the animated Workbench lesson](https://originchaindb.com/university/#3504) · [Market Store](https://originchaindb.com/university/animated/market-store/index.html#detect-repeated-badge-art)

**Are these two files really identical?** A collector has two editions with the same badge picture. Similarity helps find possible copies. An exact file check answers a narrower question.

Imagine two photographs that look alike. A file fingerprint changes if even a few bytes change. Our project compares that fingerprint alongside a vector score.

## Get the project

Use Python 3.12. The included sample is fictional. You can start with the offline preview without credentials.

```sh
git clone https://github.com/originchaindb/example-detect-repeated-badge-art.git
cd example-detect-repeated-badge-art
python3 -m venv .venv
source .venv/bin/activate
python run.py --check
```

On Windows activate the environment with `.venv\Scripts\Activate.ps1`. The preview uses SQLite in memory. For the actual OriginChainDB exercise, continue below.

## Sample data

The editable input is [sample.json](sample.json). Each row has a unique `id`.

| id | design | edition |
| --- | --- | --- |
| First | Star | Early |
| Second | Star | Late |
| Third | Moon | Late |

## Connect OriginChainDB

1. Create or choose a **development** database in [OriginChainDB](https://originchaindb.com/). Open **Connect** and copy its complete HTTPS database URL. Use a database access token that can create, insert into and read the sample table. Leave production data out of the exercise.
2. In a Bash or Zsh terminal, install the [Python SDK](https://github.com/originchaindb/originchaindb-python) and set the connection for this session. Paste the token at the hidden prompt. Keep it out of files and source control.

```sh
python -m pip install -r requirements.txt
export OC_URL='https://replace-with-the-database-address-from-Connect'
printf 'Database token > '
read -rs OC_TOKEN
echo
export OC_TOKEN
python run.py --live --load --check
```

3. The first load creates `unishop.medals` and inserts the sample. Rerun with `python run.py --live --check` to read it without loading again. If a load fails partway, inspect that table first and start the exercise in a fresh sandbox. The script never drops an existing table.
4. To follow along in Workbench instead, open SQL and run [workbench.sql](workbench.sql) one statement at a time. Skip CREATE and INSERT if the sample already exists.

## Read the results

### 1. Inspect the data

```sql
SELECT id, design, edition
FROM unishop.medals
ORDER BY id;
```

Check the edition labels. First and Second share a star design even though they represent different editions.

### 2. Answer the question

```sql
SELECT design, COUNT(*) AS copies
FROM unishop.medals
GROUP BY design HAVING COUNT(*) > 1;
```

Group by design. Star has two records. The Python check tests the files themselves and keeps both catalogue entries.

```json
[
  {
    "design": "Star",
    "copies": 2
  }
]
```

[expected.json](expected.json) contains both results captured on OriginChainDB. The check compares row values and counts without requiring a particular display order.

## Take it further

First and Second are different catalogue editions with identical picture bytes. Hashing is a second, exact test after candidate retrieval.

![First](images/First.png) ![Second](images/Second.png) ![Third](images/Third.png)

The sample images are original synthetic drawings. The script encodes the three bundled pictures and writes a vector per picture to the practice table. Use only a disposable development database.

Install local inference with `python -m pip install -r model-requirements.txt`. On first use, the project downloads pinned public ONNX weights from Hugging Face. Computation runs locally on the CPU without a model API key. The sample database receives the records and, for image search, the derived vectors. Treat generated language as a draft and compare it to the original source. See the [CLIP model](https://huggingface.co/Xenova/clip-vit-base-patch32) and [FLAN-T5 model](https://huggingface.co/Xenova/flan-t5-small) for model details.

After the connected sample run, leave the environment variables set and run `python explore.py`.

## Try a change

Save a copy in another format. The pixels may look unchanged even when the file fingerprint changes.

Edit a local copy of `sample.json` and run `python run.py`. Leave off `--check` when you change the input. For a new connected run, use a fresh development database. Clear the terminal variables when you finish with `unset OC_TOKEN OC_URL`.
