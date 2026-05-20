# Personal Cookbook — build tasks
# Run `make build` to regenerate both the PDF and the randomizer.

.PHONY: build pdf html fonts install clean

build: pdf html ## Regenerate both outputs from recipes.json

pdf: ## Build dist/cookbook.pdf
	python3 build/build_pdf.py

html: ## Build randomizer.html
	python3 build/build_html.py

fonts: ## Download the bundled fonts (one-time; needs internet)
	python3 build/fetch_fonts.py

install: ## Install the Python dependencies
	pip3 install weasyprint jinja2

clean: ## Remove generated outputs
	rm -f dist/cookbook.pdf randomizer.html
	find . -name __pycache__ -type d -exec rm -rf {} +
