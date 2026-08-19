# skills-claude

Pacotes de skills do Claude organizados por setor, com um instalador em Python.

## Uso

```bash
# ver o que existe
python3 instalar-skills.py --listar

# instalar setores no diretório do usuário (~/.claude/skills)
python3 instalar-skills.py --setor financas --setor estrategia --setor marketing \
                           --setor produtividade --setor juridico

# instalar tudo no projeto atual (./.claude/skills)
python3 instalar-skills.py --todos --projeto

# desinstalar
python3 instalar-skills.py --setor juridico --remover
```

Sem dependências externas — só a biblioteca padrão do Python 3.9+.

### Opções

| Opção | Efeito |
| --- | --- |
| `--setor NOME` | Setor a instalar. Repetível. Aceita prefixo (`financas`) e sinônimos (`legal`, `contabilidade`). |
| `--todos` | Instala todos os pacotes de `skills/`. |
| `--listar` | Lista os pacotes com descrição e sai. |
| `--destino CAMINHO` | Diretório de instalação. Padrão: `~/.claude/skills`. |
| `--projeto` | Instala em `./.claude/skills` (skill de projeto, versionável). |
| `--forcar` | Sobrescreve uma skill já instalada. |
| `--remover` | Desinstala em vez de instalar. |
| `--dry-run` | Mostra o que faria, sem escrever nada. |

## Setores

| Pasta | Cobertura |
| --- | --- |
| `estrategia-e-negocios` | Estratégia, modelagem de negócio, análise competitiva, crescimento. |
| `financas-e-contabilidade` | Contabilidade, finanças corporativas e pessoais, custos, investimento. |
| `juridico-e-compliance` | Contratos, risco legal, privacidade de dados, auditoria e normas. |
| `marketing-e-conteudo` | Copy, SEO, mídia paga, conversão, redes sociais. |
| `produtividade-e-carreira` | Produtividade pessoal, carreira, gestão de projetos e entregas. |

## Estrutura de um pacote

```
skills/<setor>/
├── SKILL.md        # roteador: frontmatter (name, description) + como escolher o módulo
├── INDICE.md       # tabela dos módulos e o critério de uso de cada um
└── modulos/
    └── <modulo>/
        ├── SKILL.md
        └── references/ scripts/ templates/   (opcional)
```

O `SKILL.md` de cada setor é um **roteador**: ele não contém o procedimento, ele
aponta para o módulo certo dentro de `modulos/`.

> **Estado atual:** os cinco pacotes contêm apenas o `SKILL.md` roteador. O
> `INDICE.md` e a pasta `modulos/` ainda não estão no repositório, então as skills
> instalam mas o roteador não tem para onde apontar. O instalador detecta isso e
> avisa a cada instalação e em `--listar`. Adicione o conteúdo dos módulos em
> `skills/<setor>/modulos/` para completar os pacotes.

## Adicionar um setor novo

Crie `skills/<nome-do-setor>/SKILL.md` com frontmatter `name` e `description` — o
instalador descobre a pasta sozinha, sem precisar editar o script. O `name` do
frontmatter deve bater com o nome da pasta.
