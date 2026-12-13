# GNU Make 3.81 or later. A selector is a second goal, e.g. make lab paper-bridge.
.DEFAULT_GOAL := cs
PYTHON ?= .venv/bin/python
LANG_CODE ?= cs
export LANG_CODE PAGES
ART_FLAGS := $(if $(filter 1,$(VECTOR)),--vector)

# A newly installed BasicTeX may not be on the current shell's PATH yet.
ifneq ($(wildcard /Library/TeX/texbin/xelatex),)
export PATH := $(PATH):/Library/TeX/texbin
endif

.PHONY: install lint test cs en book chapter lab list model render illustrated
install:
ifeq ($(OS),Windows_NT)
	@echo Skipping installation on Windows.
else
	@sh tools/install.sh
endif

test:
	@"$(PYTHON)" -m pytest -q

lint:
	@git ls-files --cached --others --exclude-standard -z | xargs -0 pre-commit run --files

cs en:
	@"$(PYTHON)" tools/build.py book --language $@ --pages "$$PAGES" $(ART_FLAGS)

book list illustrated:
	@"$(PYTHON)" tools/build.py $@ --language "$$LANG_CODE" --pages "$$PAGES" $(ART_FLAGS)

ifneq ($(filter chapter lab model render,$(firstword $(MAKECMDGOALS))),)
ifneq ($(words $(MAKECMDGOALS)),2)
$(error Choose one name after chapter, lab, model or render. See make list)
endif
export SELECTOR := $(word 2,$(MAKECMDGOALS))
ifneq ($(filter install lint test cs en book chapter lab list model render illustrated,$(SELECTOR)),)
$(error Reserved name. See make list)
endif
.PHONY: $(SELECTOR)
$(SELECTOR): ; @:
chapter lab model render:
	@"$(PYTHON)" tools/build.py $@ "$$SELECTOR" --language "$$LANG_CODE" --pages "$$PAGES" $(ART_FLAGS)
else ifneq ($(filter chapter lab model render,$(MAKECMDGOALS)),)
$(error Use one selection per invocation)
endif
