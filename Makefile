.PHONY: build test demo grafico serve clean

build:
	chmod +x bin/ara366
	./bin/ara366 --version

test: build
	./bin/ara366 test
	sh tests/testes.sh

demo: build
	./bin/ara366 demo

grafico: build
	./bin/ara366 grafico > assets/grafico.svg

serve: build
	./bin/ara366 serve

clean:
	rm -rf build
