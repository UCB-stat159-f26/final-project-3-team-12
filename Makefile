ENV_NAME = stat159-final
NOTEBOOKS = $(wildcard notebooks/*.ipynb)

.PHONY: all env test

all:
	conda run -n $(ENV_NAME) jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.kernel_name=$(ENV_NAME) $(NOTEBOOKS)

env:
	conda env update -n $(ENV_NAME) -f environment.yml || conda env create -n $(ENV_NAME) -f environment.yml
	conda run -n $(ENV_NAME) python -m ipykernel install --user --name $(ENV_NAME) --display-name "Python ($(ENV_NAME))"

test:
	conda run -n $(ENV_NAME) python -m pytest tests -q