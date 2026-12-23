.PHONY: pull push squash test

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

# Check that each skill has pointer files with the same name and description.
test:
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
