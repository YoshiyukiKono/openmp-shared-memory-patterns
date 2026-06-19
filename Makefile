PYTHON ?= python3
VENV ?= .venv
PIP := $(VENV)/bin/pip
PY := $(VENV)/bin/python

LLVM_PREFIX := $(shell brew --prefix llvm 2>/dev/null)
CC ?= $(LLVM_PREFIX)/bin/clang
OMP_CFLAGS ?= -O2 -Xpreprocessor -fopenmp -I$(LLVM_PREFIX)/include
OMP_LDFLAGS ?= -L$(LLVM_PREFIX)/lib -lomp
BIN := examples/c-openmp/bin

.PHONY: setup clean \
	python-baseline numba-baseline numba-parallel numba-monte-carlo numba-nbody \
	openmp-hello openmp-race openmp-critical openmp-reduction openmp-schedule openmp-false-sharing \
	docker-build docker-run-all

setup:
	$(PYTHON) -m venv $(VENV)
	$(PIP) install --upgrade pip
	$(PIP) install -r requirements.txt

python-baseline:
	$(PY) examples/python/01_python_baseline.py

numba-baseline:
	$(PY) examples/python/02_numba_baseline.py

numba-parallel:
	$(PY) examples/python/03_numba_parallel_sum.py

numba-monte-carlo:
	$(PY) examples/python/04_numba_monte_carlo_pi.py

numba-nbody:
	$(PY) examples/python/05_numba_nbody.py

$(BIN):
	mkdir -p $(BIN)

$(BIN)/%.out: examples/c-openmp/%.c | $(BIN)
	$(CC) $(OMP_CFLAGS) $< -o $@ $(OMP_LDFLAGS)

openmp-hello: $(BIN)/01_hello_openmp.out
	OMP_NUM_THREADS=4 ./$(BIN)/01_hello_openmp.out

openmp-race: $(BIN)/02_race_condition.out
	OMP_NUM_THREADS=4 ./$(BIN)/02_race_condition.out

openmp-critical: $(BIN)/03_critical_section.out
	OMP_NUM_THREADS=4 ./$(BIN)/03_critical_section.out

openmp-reduction: $(BIN)/04_reduction.out
	OMP_NUM_THREADS=4 ./$(BIN)/04_reduction.out

openmp-schedule: $(BIN)/05_schedule.out
	OMP_NUM_THREADS=4 ./$(BIN)/05_schedule.out

openmp-false-sharing: $(BIN)/06_false_sharing.out
	OMP_NUM_THREADS=4 ./$(BIN)/06_false_sharing.out

docker-build:
	docker build -t openmp-shared-memory-patterns -f docker/Dockerfile .

docker-run-all:
	docker run --rm openmp-shared-memory-patterns make run-all-inside

run-all-inside:
	python3 examples/python/01_python_baseline.py
	python3 examples/python/02_numba_baseline.py
	python3 examples/python/03_numba_parallel_sum.py
	python3 examples/python/04_numba_monte_carlo_pi.py
	python3 examples/python/05_numba_nbody.py
	gcc -O2 -fopenmp examples/c-openmp/01_hello_openmp.c -o /tmp/hello && OMP_NUM_THREADS=4 /tmp/hello
	gcc -O2 -fopenmp examples/c-openmp/02_race_condition.c -o /tmp/race && OMP_NUM_THREADS=4 /tmp/race
	gcc -O2 -fopenmp examples/c-openmp/03_critical_section.c -o /tmp/critical && OMP_NUM_THREADS=4 /tmp/critical
	gcc -O2 -fopenmp examples/c-openmp/04_reduction.c -o /tmp/reduction && OMP_NUM_THREADS=4 /tmp/reduction
	gcc -O2 -fopenmp examples/c-openmp/05_schedule.c -o /tmp/schedule && OMP_NUM_THREADS=4 /tmp/schedule
	gcc -O2 -fopenmp examples/c-openmp/06_false_sharing.c -o /tmp/false_sharing && OMP_NUM_THREADS=4 /tmp/false_sharing

clean:
	rm -rf $(BIN) .venv
