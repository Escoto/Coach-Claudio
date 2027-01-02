.PHONY: pull push squash test skills-test library-test

pull:
	git fetch
	git pull

push:
ifndef m
	$(error Usage: make push m="commit message")
endif
	git commit -m "$(m)"
	git push

squash:
ifndef m
	$(error Usage: make squash m="commit message")
endif
	git reset --soft $$(git merge-base HEAD main)
	git commit -m "$(m)"
	git push --force

test: skills-test library-test

# Check that each skill has pointer files with the same name and description.
skills-test:
	@fail=0; \
	head_of() { awk '{ sub(/\r$$/, "") } NR > 1 && $$0 == "---" { exit } { print }' "$$1"; }; \
	for base in .claude/skills .agents/skills; do \
		for name in $$(ls skills; ls $$base); do \
			source=skills/$$name/SKILL.md; pointer=$$base/$$name/SKILL.md; \
			if [ ! -f "$$source" ] || [ ! -f "$$pointer" ]; then \
				echo "FAIL $$base/$$name: missing $$source or $$pointer"; fail=1; \
			elif [ "$$(head_of $$source)" != "$$(head_of $$pointer)" ]; then \
				echo "FAIL $$pointer: name or description is different from $$source"; fail=1; \
			elif ! grep -qF "\`$$source\`" "$$pointer"; then \
				echo "FAIL $$pointer: does not refer to $$source"; fail=1; \
			fi; \
		done; \
	done; \
	if [ $$fail -eq 0 ]; then echo "OK: skill pointers match"; else exit 1; fi

# Check that each card has a header, an index line, a place on its topic page, a row in cards-index.md and known sources.
library-test:
	@fail=0; k=coach-knowledge; count=0; \
	field() { sed -n "s/^$$1: *//p" "$$2" | head -n 1 | tr -d '\r'; }; \
	bad() { echo "FAIL $$1"; fail=1; }; \
	for card in $$k/*/cards/*/*.md $$k/safety.md; do \
		count=$$((count + 1)); \
		id=$$(field id $$card); summary=$$(field summary $$card); \
		[ -n "$$summary" ] && [ -n "$$(field also $$card)" ] || bad "$$card: summary or also is missing"; \
		grep -qF "($$id)=" $$card || bad "$$card: label ($$id)= is missing"; \
		grep -qF -- "| \`$$id\` | \`$$card\` | $$summary |" $$k/cards-index.md || bad "$$card: no matching row in $$k/cards-index.md"; \
		for src in $$(field sources $$card | tr ',' ' '); do \
			[ -f $$k/research/sources/$$src.md ] || bad "$$card: unknown source $$src"; \
		done; \
		[ $$card = $$k/safety.md ] && continue; \
		topic=$$(basename $$(dirname $$card)); name=$$(basename $$card .md); shelf=$${card%/cards/*}; \
		[ "$$id" = "$$topic.$$name" ] || bad "$$card: id must be $$topic.$$name"; \
		grep -qF -- "- [$$id](#$$id): $$summary" $$shelf/index.md || bad "$$card: no matching line in $$shelf/index.md"; \
		grep -qF "cards/$$topic/$$name.md" $$shelf/$$topic.md || bad "$$card: not included in $$shelf/$$topic.md"; \
	done; \
	rows=$$(grep -c '^| `' $$k/cards-index.md); \
	[ "$$rows" -eq "$$count" ] || bad "$$k/cards-index.md: has $$rows rows, expected $$count"; \
	if [ $$fail -eq 0 ]; then echo "OK: library cards match"; else exit 1; fi
