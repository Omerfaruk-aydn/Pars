"""Tür farkındalıklı Türkçe metot köprüsü.

``nesne.ekle(x)`` çağrısını çalışma zamanında çözer: nesnenin kendi ``ekle``
metodu varsa o, yoksa ``append`` kullanılır.
"""

import ast

from .esleme import METOT_ESLEME

KOPRU_ADI = '__pars_metot__'


def calistir(nesne, turkce_ad, python_ad):
    """Nesnenin Türkçe metodunu, yoksa Python karşılığını döndür."""
    if hasattr(nesne, turkce_ad):
        return getattr(nesne, turkce_ad)
    return getattr(nesne, python_ad)


class _Donustur(ast.NodeTransformer):
    def visit_Call(self, node):
        self.generic_visit(node)
        func = node.func
        if isinstance(func, ast.Attribute) and func.attr in METOT_ESLEME:
            yeni = ast.Call(
                func=ast.Call(
                    func=ast.Name(id=KOPRU_ADI, ctx=ast.Load()),
                    args=[
                        func.value,
                        ast.Constant(func.attr),
                        ast.Constant(METOT_ESLEME[func.attr]),
                    ],
                    keywords=[],
                ),
                args=node.args,
                keywords=node.keywords,
            )
            return ast.copy_location(yeni, node)
        return node


def uygula(kaynak: str, mod: str = 'exec'):
    """Kaynağı AST olarak dönüştür ve derlenebilir düğüm döndür."""
    agac = ast.parse(kaynak, mode=mod)
    agac = _Donustur().visit(agac)
    ast.fix_missing_locations(agac)
    return agac
