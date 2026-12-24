# GNU Make 3.81 or later. A selector is a second goal, e.g. make lab paper-bridge.
.DEFAULT_GOAL := cs
PYTHON ?= .venv/bin/python
LANG_CODE ?= cs
export LANG_CODE PAGES
SELECT_TARGETS := chapter lab model render fingerprint
ART_FLAGS := $(if $(filter 1,$(VECTOR)),--vector)

# A newly installed BasicTeX may not be on the current shell's PATH yet.
ifneq ($(wildcard /Library/TeX/texbin/xelatex),)
export PATH := $(PATH):/Library/TeX/texbin
endif

.PHONY: install lint test ubuntu docs docs-serve cs en book list illustrated translation $(SELECT_TARGETS)
install:
ifeq ($(OS),Windows_NT)
	@echo Skipping installation on Windows.
else
	@sh tools/install.sh
endif

test:
	@"$(PYTHON)" -m pytest -q

# Typeset labs as the hosted build does, e.g. make ubuntu LABS="paper-bridge cable-car". Needs Docker.
ubuntu:
	@sh tools/ubuntu/check.sh $(LABS)

lint:
	@"$(PYTHON)" -m pre_commit run --all-files --show-diff-on-failure
	@if test -n "$$(git ls-files --others --exclude-standard | head -n 1)"; then \
		git ls-files --others --exclude-standard -z | xargs -0 "$(PYTHON)" -m pre_commit run --files; \
	fi

docs:
	@PYTHONPATH=tools "$(PYTHON)" -m mkdocs build --strict

docs-serve:
	@PYTHONPATH=tools "$(PYTHON)" -m mkdocs serve --watch-theme --watch docs/langs --watch templates/style.yaml --watch content/langs --watch content/chapters --watch content/project.yaml

cs en:
	@"$(PYTHON)" tools/build.py book --language $@ --pages "$$PAGES" $(ART_FLAGS)

book illustrated:
	@"$(PYTHON)" tools/build.py $@ --language "$$LANG_CODE" --pages "$$PAGES" $(ART_FLAGS)

list:
	@"$(PYTHON)" tools/build.py list $(if $(filter json,$(FORMAT)),--json)

translation:
	@"$(PYTHON)" tools/build.py translation --language "$$LANG_CODE"

ifneq ($(filter $(SELECT_TARGETS),$(firstword $(MAKECMDGOALS))),)
ifneq ($(words $(MAKECMDGOALS)),2)
$(error Choose one name after $(firstword $(MAKECMDGOALS)). See make list)
endif
export SELECTOR := $(word 2,$(MAKECMDGOALS))
ifneq ($(filter install lint test ubuntu docs docs-serve cs en book list illustrated translation $(SELECT_TARGETS),$(SELECTOR)),)
$(error Reserved name. See make list)
endif
.PHONY: $(SELECTOR)
$(SELECTOR): ; @:
$(SELECT_TARGETS):
	@"$(PYTHON)" tools/build.py $@ "$$SELECTOR" --language "$$LANG_CODE" --pages "$$PAGES" $(ART_FLAGS)
else ifneq ($(filter $(SELECT_TARGETS),$(MAKECMDGOALS)),)
$(error Use one selection per invocation)
endif
