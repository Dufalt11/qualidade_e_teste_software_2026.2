# 🧪 Lab 01 — Do Zero ao Primeiro Teste & Qualidade de Software

**Aula 01 (27/11/2026)** | **Nível:** Iniciante (passo a passo completo)

Este laboratório está dividido em **2 partes**:
1. **Parte 1 (Obrigatória — Primeiros Passos):** Você vai criar um código simples em Python, instalar a biblioteca de testes (`pytest`), escrever seu primeiro teste e aprender **como e quando rodar** no terminal.
2. **Parte 2 (Desafio de Qualidade):** Depois de dominar o básico, vamos usar o `pytest` para medir performance no arquivo `performance.py`.

---

## 🟢 PARTE 1 — Seu Primeiro Teste Automatizado (Do Zero!)

### 🤔 O que é um teste automatizado?
Em vez de ficar rodando seu código manualmente e digitando valores no `input()` toda hora para ver se funciona, nós escrevemos um **pequeno script em Python** que testa nossas funções automaticamente em milissegundos e avisa no terminal se passou (**verde / PASSED**) ou falhou (**vermelho / FAILED**).

---

### Passo 1: Instalar a biblioteca de testes (`pytest`)
Abra o terminal no VS Code (`Ctrl + '` ou menu **Terminal → Novo Terminal**) e digite:

```bash
pip install pytest
```

Para confirmar que a instalação deu certo, rode:

```bash
pytest --version
```
> Se aparecer algo como `pytest 8.x.x`, está tudo pronto!

---

### Passo 2: Criar o seu código Python
Dentro desta pasta (`lab01_qualidade/`), crie um arquivo novo chamado **`calculadora.py`** e digite o código abaixo:

```python
def somar(a, b):
    return a + b


def eh_maior_de_idade(idade):
    return idade >= 18
```

Salve o arquivo (`Ctrl + S`).

---

### Passo 3: Criar o arquivo de testes
Agora, crie um segundo arquivo dentro de `lab01_qualidade/` chamado **`test_calculadora.py`**.

> ⚠️ **Regra de Ouro do `pytest`:**
> - O nome do arquivo **PRECISA** começar com `test_` (ex: `test_calculadora.py`).
> - O nome de cada função de teste **PRECISA** começar com `test_` (ex: `def test_somar():`).
> - Usamos a palavra **`assert`** para dizer: *"eu garanto que isso aqui precisa ser verdade"*.

Digite o código abaixo em **`test_calculadora.py`**:

```python
from calculadora import somar, eh_maior_de_idade


def test_somar_dois_numeros():
    resultado = somar(2, 3)
    assert resultado == 5


def test_maior_de_idade():
    assert eh_maior_de_idade(18) is True
    assert eh_maior_de_idade(15) is False
```

Salve o arquivo (`Ctrl + S`).

---

### Passo 4: Rodar o teste no terminal (e entender a saída)
No terminal, execute:

```bash
pytest lab01_qualidade/test_calculadora.py -v
```

Você verá uma saída parecida com esta:

```text
lab01_qualidade/test_calculadora.py::test_somar_dois_numeros PASSED   [ 50%]
lab01_qualidade/test_calculadora.py::test_maior_de_idade PASSED       [100%]

========================= 2 passed in 0.02s =========================
```

- **`PASSED` (verde):** O código se comportou exatamente como o `assert` esperava!
- **`FAILED` (vermelho):** Algum `assert` falhou — o `pytest` mostra exatamente qual linha quebrou e qual valor veio errado.
- **`-v` (verbose):** Mostra o nome de cada teste executado, um por linha.

---

### Passo 5: Quebrar de propósito (para perder o medo do vermelho!)
1. Volte em `calculadora.py` e troque `return a + b` por `return a - b` (simulando um bug).
2. Salve e rode o teste novamente no terminal:
   ```bash
   pytest lab01_qualidade/test_calculadora.py -v
   ```
3. Veja o `pytest` apontar o erro automaticamente (`AssertionError: assert -1 == 5`).
4. Corrija de volta para `return a + b`, salve e rode de novo até voltar a ficar **100% verde (`PASSED`)**!

---

### ⏱️ Afinal, QUANDO devo rodar os testes?
No dia a dia de quem programa profissionalmente, você roda o `pytest`:
1. **Assim que cria uma função nova** — para provar que ela funciona.
2. **Toda vez que altera ou refatora um código** — para ter certeza de que não quebrou nada que já funcionava.
3. **Sempre antes de fazer `git commit` / `git push`** — para não subir código quebrado para o time.
4. **Automaticamente no GitHub Actions** (vamos ver na Aula 05!) — toda vez que alguém envia código para o repositório.

### ⭐ Desafio Rápido da Parte 1
Crie mais uma função em `calculadora.py` chamada `dividir(a, b)` (ou `multiplicar(a, b)`) e escreva pelo menos **1 função de teste** para ela em `test_calculadora.py`. Rode o `pytest` e veja aparecer **3 passed**!

---

## 📝 Exercícios de Fixação (Antes da Parte 2)

Ainda quer praticar mais um pouco antes de mexer no `performance.py`? Abra o arquivo **[`exercicios_fixacao_codigo.md`](./exercicios_fixacao_codigo.md)** nesta mesma pasta e faça os **3 exercícios simples de fixação** (Par/Ímpar, Média Escolar e Texto/Saudação) para dominar o `pytest` no terminal!

---

## 🔵 PARTE 2 — Desafio de Qualidade: Eficiência ($O(N^2) \rightarrow O(N)$)

Agora que você já sabe rodar o `pytest`, vamos ver que **qualidade de software vai além de "dar o resultado certo"** (ISO/IEC 25010 — Eficiência de Desempenho).

O arquivo `performance.py` já está pronto nesta pasta. Ele funciona para listas pequenas, mas trava com 15.000 itens!

1. Execute o arquivo diretamente para sentir a lentidão:
   ```bash
   python lab01_qualidade/performance.py
   ```
2. Rode os testes prontos de performance:
   ```bash
   pytest lab01_qualidade/test_performance.py -v
   ```
   Observe que os **2 testes de corretude passam**, mas os **2 testes de velocidade falham**.
3. Abra `performance.py` e refatore `encontrar_duplicados` e `filtrar_clientes_vip` usando `set` (conjunto) para transformar $O(N^2)$ em $O(N)$.
4. Rode novamente `pytest lab01_qualidade/test_performance.py -v` até que todos os **4 testes fiquem verdes**!
