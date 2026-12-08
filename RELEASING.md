# Como publicar uma versão

1. Atualize a versão (mesmo número) em `skills/ztalk/SKILL.md` (`metadata.version`),
   `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json` e `.codex-plugin/plugin.json`.
2. Escreva a seção da versão no `CHANGELOG.md`.
3. Rode `python3 scripts/validate.py` e `python3 -m unittest discover -s scripts/tests`.
4. Faça commit, crie a tag e envie:
   `git tag v2.0.2 && git push origin main --tags`
5. O workflow Release valida, confere a tag com a versão, gera `ztalk.zip` e publica o release.
