import time
from performance import encontrar_duplicados, filtrar_clientes_vip


def test_encontrar_duplicados_corretude():
    """Garante que a lógica funcional básica está correta."""
    assert encontrar_duplicados([1, 2, 3, 2, 4, 1, 5]) == [1, 2]
    assert encontrar_duplicados([10, 20, 30]) == []
    assert encontrar_duplicados([]) == []


def test_filtrar_clientes_vip_corretude():
    """Garante que o filtro de clientes VIP retorna os IDs esperados."""
    todos = [101, 102, 103, 104, 105]
    vips = [102, 105, 999]
    assert filtrar_clientes_vip(todos, vips) == [102, 105]


def test_eficiencia_encontrar_duplicados_grande_volume():
    """
    Requisito Não-Funcional (ISO/IEC 25010 - Eficiência de Desempenho):
    Processar 15.000 itens deve levar menos de 0.10 segundo.
    Em O(N^2) este teste FALHA; após refatorar para O(N) com `set`, ele PASSA.
    """
    dados = list(range(15_000)) + [7, 77, 777]

    inicio = time.perf_counter()
    resultado = encontrar_duplicados(dados)
    duracao = time.perf_counter() - inicio

    assert resultado == [7, 77, 777]
    assert duracao < 0.10, (
        f"Lento demais! Levou {duracao:.3f}s (limite: 0.10s). "
        "Dica: refatore de O(N^2) para O(N) usando estruturas de conjunto (set)."
    )


def test_eficiencia_filtrar_clientes_vip_grande_volume():
    """
    Processar 20.000 clientes contra 10.000 VIPs deve levar menos de 0.10 segundo.
    """
    todos = list(range(20_000))
    vips = list(range(0, 20_000, 2))

    inicio = time.perf_counter()
    resultado = filtrar_clientes_vip(todos, vips)
    duracao = time.perf_counter() - inicio

    assert len(resultado) == 10_000
    assert duracao < 0.10, (
        f"Lento demais! Levou {duracao:.3f}s (limite: 0.10s). "
        "Dica: converta `ids_vip` para `set` antes do laço."
    )
