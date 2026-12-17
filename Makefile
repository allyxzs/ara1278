.PHONY: test demo grafico serve assets check clean
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1278 demo
grafico:
	./bin/ara1278 grafico assets/grafico.svg
serve:
	./bin/ara1278 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1278 grafico /tmp/ara1278-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1278-grafico-check.svg
	./bin/ara1278 demo > /dev/null
	./bin/ara1278 automate exemplo/alunos.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
