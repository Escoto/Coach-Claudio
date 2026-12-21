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

test:
	python3 -B -m unittest -v
