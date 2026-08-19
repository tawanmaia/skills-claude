#!/usr/bin/env python3
"""Instalador dos pacotes de skills por setor.

Copia os pacotes de `skills/<nome>/` deste repositório para um diretório de
skills do Claude Code (por padrão `~/.claude/skills`).

Exemplos:
    python3 instalar-skills.py --listar
    python3 instalar-skills.py --setor financas --setor marketing
    python3 instalar-skills.py --todos --projeto
    python3 instalar-skills.py --setor juridico --remover
"""

from __future__ import annotations

import argparse
import re
import shutil
import sys
import unicodedata
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
ORIGEM = RAIZ / "skills"
DESTINO_PADRAO = Path.home() / ".claude" / "skills"
DESTINO_PROJETO = Path.cwd() / ".claude" / "skills"

# Sinônimos que não são resolvidos pela correspondência por prefixo.
APELIDOS = {
    "financeiro": "financas-e-contabilidade",
    "contabilidade": "financas-e-contabilidade",
    "financas": "financas-e-contabilidade",
    "negocios": "estrategia-e-negocios",
    "conteudo": "marketing-e-conteudo",
    "legal": "juridico-e-compliance",
    "compliance": "juridico-e-compliance",
    "carreira": "produtividade-e-carreira",
}


def normalizar(texto: str) -> str:
    """Minúsculas, sem acento, com `_` e espaço virando `-`."""
    sem_acento = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode()
    return re.sub(r"[\s_]+", "-", sem_acento.strip().lower())


def pacotes_disponiveis() -> list[Path]:
    if not ORIGEM.is_dir():
        return []
    return sorted(p for p in ORIGEM.iterdir() if p.is_dir() and (p / "SKILL.md").is_file())


def ler_frontmatter(skill_md: Path) -> dict[str, str]:
    """Lê `name` e `description` do frontmatter YAML sem depender de PyYAML."""
    texto = skill_md.read_text(encoding="utf-8")
    if not texto.startswith("---"):
        return {}
    fim = texto.find("\n---", 3)
    if fim == -1:
        return {}
    campos: dict[str, str] = {}
    chave = None
    for linha in texto[3:fim].splitlines():
        if not linha.strip():
            continue
        casa = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", linha)
        if casa:
            chave = casa.group(1)
            campos[chave] = casa.group(2).strip()
        elif chave and linha.startswith((" ", "\t")):
            campos[chave] = f"{campos[chave]} {linha.strip()}".strip()
    return campos


def resolver_setor(pedido: str, pacotes: list[Path]) -> Path:
    """Resolve o argumento de `--setor` para um pacote em `skills/`."""
    alvo = normalizar(pedido)
    por_nome = {p.name: p for p in pacotes}

    if alvo in por_nome:
        return por_nome[alvo]
    if alvo in APELIDOS and APELIDOS[alvo] in por_nome:
        return por_nome[APELIDOS[alvo]]

    prefixo = [p for p in pacotes if p.name.startswith(f"{alvo}-") or p.name == alvo]
    if len(prefixo) == 1:
        return prefixo[0]
    if len(prefixo) > 1:
        opcoes = ", ".join(p.name for p in prefixo)
        raise SystemExit(f"erro: '{pedido}' é ambíguo — corresponde a: {opcoes}")

    disponiveis = ", ".join(p.name for p in pacotes) or "nenhum"
    raise SystemExit(f"erro: setor '{pedido}' não encontrado. Disponíveis: {disponiveis}")


def referencias_quebradas(pacote: Path) -> list[str]:
    """Caminhos citados no SKILL.md que não existem dentro do pacote.

    O SKILL.md dos pacotes de setor funciona como roteador e cita arquivos como
    `INDICE.md` e `modulos/<nome>/SKILL.md`. Se esses arquivos não vierem juntos,
    a skill instala mas não funciona — então avisamos.
    """
    texto = (pacote / "SKILL.md").read_text(encoding="utf-8")
    faltando = []
    for citado in re.findall(r"`([A-Za-z0-9_][A-Za-z0-9_./<>-]*(?:\.md|/))`", texto):
        # `modulos/<nome>/SKILL.md` vira `modulos/`: só o trecho concreto é verificável.
        if "<" in citado:
            citado = citado.split("<", 1)[0]
            if not citado.endswith("/"):
                continue
        if not (pacote / citado).exists() and citado not in faltando:
            faltando.append(citado)
    return faltando


def instalar(pacote: Path, destino: Path, forcar: bool, seco: bool) -> bool:
    alvo = destino / pacote.name
    if alvo.exists() and not forcar:
        print(f"  ~ {pacote.name}: já existe em {destino} (use --forcar para sobrescrever)")
        return False

    meta = ler_frontmatter(pacote / "SKILL.md")
    nome = meta.get("name", pacote.name)
    if nome != pacote.name:
        print(f"  ! {pacote.name}: frontmatter declara name='{nome}' — o Claude usa o nome da pasta")

    if seco:
        acao = "substituiria" if alvo.exists() else "instalaria"
        print(f"  · {pacote.name}: {acao} em {alvo}")
        return True

    if alvo.exists():
        shutil.rmtree(alvo)
    destino.mkdir(parents=True, exist_ok=True)
    shutil.copytree(pacote, alvo)

    quebradas = referencias_quebradas(pacote)
    print(f"  + {pacote.name} -> {alvo}")
    if quebradas:
        print(f"    aviso: SKILL.md cita arquivos ausentes: {', '.join(quebradas)}")
    return True


def remover(pacote: Path, destino: Path, seco: bool) -> bool:
    alvo = destino / pacote.name
    if not alvo.exists():
        print(f"  ~ {pacote.name}: não está instalado em {destino}")
        return False
    if seco:
        print(f"  · {pacote.name}: removeria {alvo}")
        return True
    shutil.rmtree(alvo)
    print(f"  - {pacote.name} removido de {destino}")
    return True


def listar(pacotes: list[Path]) -> None:
    if not pacotes:
        print(f"Nenhum pacote em {ORIGEM}")
        return
    print(f"Pacotes disponíveis em {ORIGEM}:\n")
    for pacote in pacotes:
        meta = ler_frontmatter(pacote / "SKILL.md")
        descricao = meta.get("description", "")
        resumo = descricao.split(". ")[0][:110]
        print(f"  {pacote.name}")
        print(f"    {resumo}{'…' if len(descricao) > len(resumo) else ''}")
        quebradas = referencias_quebradas(pacote)
        if quebradas:
            print(f"    incompleto — falta: {', '.join(quebradas)}")
        print()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Instala pacotes de skills por setor no diretório de skills do Claude.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__.split("Exemplos:")[-1].strip(),
    )
    parser.add_argument(
        "--setor",
        action="append",
        default=[],
        metavar="NOME",
        help="setor a instalar; repetível (aceita prefixo, ex.: 'financas')",
    )
    parser.add_argument("--todos", action="store_true", help="instala todos os pacotes")
    parser.add_argument("--listar", action="store_true", help="lista os pacotes e sai")
    parser.add_argument(
        "--destino",
        type=Path,
        metavar="CAMINHO",
        help=f"diretório de instalação (padrão: {DESTINO_PADRAO})",
    )
    parser.add_argument(
        "--projeto",
        action="store_true",
        help=f"instala em {DESTINO_PROJETO} em vez do diretório do usuário",
    )
    parser.add_argument("--forcar", action="store_true", help="sobrescreve skills já instaladas")
    parser.add_argument("--remover", action="store_true", help="desinstala em vez de instalar")
    parser.add_argument("--dry-run", action="store_true", help="mostra o que faria, sem escrever")
    args = parser.parse_args(argv)

    pacotes = pacotes_disponiveis()

    if args.listar:
        listar(pacotes)
        return 0

    if not pacotes:
        print(f"erro: nenhum pacote encontrado em {ORIGEM}", file=sys.stderr)
        return 1

    if args.destino and args.projeto:
        print("erro: use --destino ou --projeto, não os dois", file=sys.stderr)
        return 1

    if args.todos:
        selecionados = pacotes
    elif args.setor:
        vistos: dict[str, Path] = {}
        for pedido in args.setor:
            pacote = resolver_setor(pedido, pacotes)
            vistos.setdefault(pacote.name, pacote)
        selecionados = list(vistos.values())
    else:
        parser.error("informe pelo menos um --setor, ou use --todos / --listar")

    destino = args.destino or (DESTINO_PROJETO if args.projeto else DESTINO_PADRAO)
    destino = destino.expanduser().resolve()

    verbo = "Removendo" if args.remover else "Instalando"
    sufixo = " (dry-run)" if args.dry_run else ""
    print(f"{verbo} {len(selecionados)} skill(s) em {destino}{sufixo}\n")

    alterados = 0
    for pacote in selecionados:
        if args.remover:
            alterados += remover(pacote, destino, args.dry_run)
        else:
            alterados += instalar(pacote, destino, args.forcar, args.dry_run)

    print(f"\nConcluído: {alterados} de {len(selecionados)} skill(s) alterada(s).")
    if not args.remover and alterados and not args.dry_run:
        print("Reinicie a sessão do Claude Code para que as skills sejam carregadas.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
