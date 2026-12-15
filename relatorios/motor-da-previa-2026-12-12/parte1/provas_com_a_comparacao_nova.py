"""Confere a resposta proposta na pergunta 1, SEM mudar nenhum teste: roda as provas antigas trocando, so nesta rodada,
o desenho com que elas comparam a tela (o pequeno, a 110) pela pagina do PDF diminuida ao mesmo tamanho.
Uso: python provas_com_a_comparacao_nova.py"""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
ARQUIVOS = ("test_decisoes_filtro_automatico", "test_decisoes_gravuras_cinza", "test_decisoes_respeitar_gravuras",
            "test_decisoes_gravura_a_mao")


class Trocar:
    def pytest_collection_modifyitems(self, items):
        from core.motor_da_pagina import diminuir
        for modulo in {i.module for i in items}:
            original = modulo._desenho

            def do_pdf(*a, _original=original, **k):
                if k.get("dpi", a[-1] if a else None) != 110:
                    return _original(*a, **k)
                if "dpi" in k:
                    return diminuir(_original(*a, **{**k, "dpi": 300}), 300, 110)
                return diminuir(_original(*a[:-1], 300, **k), 300, 110)
            modulo._desenho = do_pdf


sys.exit(pytest.main(["-q", "--tb=line", "-p", "no:cacheprovider", *(f"tests/{a}.py" for a in ARQUIVOS)], plugins=[Trocar()]))
