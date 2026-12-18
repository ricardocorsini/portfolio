# Ricardo Corsini

Currículo e portfólio profissional em [português](https://ricardocorsini.vercel.app/) e [inglês](https://ricardocorsini.vercel.app/en/). Cada idioma tem um currículo em PDF com links de contato, projetos e produção acadêmica.

## Atualizar o conteúdo

- Edite as informações profissionais e traduções em `src/content.py`.
- Os modelos das páginas e dos PDFs ficam em `src/site.py` e `src/resume.py`.
- Estilos, scripts, imagens e fontes ficam em `dist/`. O processo de publicação gera o HTML e os PDFs nessa mesma pasta.

## Executar localmente

Com Python 3.12 e Node.js disponíveis, execute os comandos na raiz do projeto.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python build.py
python -m http.server 8000 --directory dist
```

Abra [localhost:8000](http://localhost:8000/). A geração valida as páginas, os links dos PDFs, os limites de impressão em A4 e a sintaxe dos scripts.

## Publicação na Vercel

O arquivo `vercel.json` define o comando `bash scripts/build-vercel.sh` e a saída estática em `dist/`. A partir do código da branch `master`, a Vercel instala as dependências, gera os arquivos nos dois idiomas e executa os testes antes de publicar.

Para usar outro domínio, defina `PORTFOLIO_URL` com a URL pública da página inicial antes de gerar os arquivos. A opção `PORTFOLIO_PUBLIC=0` omite o link de retorno ao site nos PDFs.

## Créditos

Retrato de Ricardo Corsini. Ilustrações do [OpenStruct](https://github.com/ricardocorsini/openstruct-front), captura do [ArmaduraStruct](https://github.com/ricardocorsini/armadura-struct) e identidade e captura do [Struct Launcher](https://github.com/ricardocorsini/launcher-struct). Fontes Inter e DM Sans sob SIL Open Font License, com avisos de licença em `dist/fonts/`.
