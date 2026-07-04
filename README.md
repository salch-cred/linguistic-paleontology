# Linguistic Paleontology

An innovative natural language processing utility that treats timeline text corpora as geological strata containing fossilized language data.

## Features
- **Fossilization Index**: Identifies words transitioning to archaisms.
- **Linguistic Speciation**: Detects when sub-dialects or technical jargon diverge into distinct branches.
- **Extinction Rate Modeling**: Evaluates structural linguistic changes using biological birth-death metrics.

## Usage
```bash
python examples/analyze_word_fossils.py
```


## FastAPI API Service
The project includes a FastAPI server wrapper. 

### Running the API
```bash
uvicorn src.api:app --host 0.0.0.0 --port 8000
```
- **Interactive docs**: Navigate to `/docs` for swagger documentation.
- **POST `/analyze`**: Pass word frequency timelines to estimate extinction probabilities.
