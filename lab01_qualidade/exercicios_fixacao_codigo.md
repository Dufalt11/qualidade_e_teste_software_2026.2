# 📝 Exercícios de Fixação de Código e Testes (`pytest`)

Antes de encarar o desafio do `performance.py`, faça estes **3 exercícios rápidos e progressivos** para ganhar prática criando funções em Python, escrevendo testes automatizados e rodando o `pytest` no terminal.

> 💡 **Lembrete da Regra de Ouro do `pytest`:**
> - Todo arquivo de teste começa com **`test_`** (ex: `test_ex01_par_impar.py`).
> - Toda função de teste começa com **`test_`** (ex: `def test_numero_par():`).
> - Use **`assert`** para verificar se o resultado da função é igual ao esperado.

---

## 🟢 Exercício 1 — Número Par ou Ímpar

**Objetivo:** Praticar seu primeiro arquivo de função + teste com retorno booleano (`True` / `False`).

1. Dentro de `lab01_qualidade/`, crie o arquivo **`ex01_par_impar.py`** com uma função `eh_par(numero)` que retorne `True` se o número for par (`numero % 2 == 0`) e `False` se for ímpar.
2. Crie o arquivo **`test_ex01_par_impar.py`** e escreva testes verificando:
   - Um número par (ex: `4` → `True`)
   - Um número ímpar (ex: `7` → `False`)
   - O número zero (`0` → `True`)
3. Rode no terminal:
   ```bash
   pytest lab01_qualidade/test_ex01_par_impar.py -v
   ```

---

## 🟡 Exercício 2 — Média Escolar e Aprovação

**Objetivo:** Testar funções que trabalham juntas e validar condições (`if / else`).

1. Dentro de `lab01_qualidade/`, crie o arquivo **`ex02_media.py`** com duas funções:
   - `calcular_media(nota1, nota2)`: retorna a média aritmética `(nota1 + nota2) / 2`.
   - `verificar_aprovacao(media)`: retorna `"Aprovado"` se `media >= 7`, ou `"Reprovado"` caso contrário.
2. Crie o arquivo **`test_ex02_media.py`** e escreva testes verificando:
   - `calcular_media(8, 6)` deve retornar `7.0`.
   - `verificar_aprovacao(8.5)` deve retornar `"Aprovado"`.
   - `verificar_aprovacao(7.0)` deve retornar `"Aprovado"` (atenção à nota exata de corte!).
   - `verificar_aprovacao(6.9)` deve retornar `"Reprovado"`.
3. Rode no terminal:
   ```bash
   pytest lab01_qualidade/test_ex02_media.py -v
   ```

---

## 🟠 Exercício 3 — Manipulação de Texto e Saudação

**Objetivo:** Praticar testes com `strings` (textos) e limpeza de espaços.

1. Dentro de `lab01_qualidade/`, crie o arquivo **`ex03_texto.py`** com duas funções:
   - `gerar_saudacao(nome)`: remove espaços extras nas pontas (`strip()`), deixa a primeira letra maiúscula (`capitalize()`) e retorna `"Olá, <Nome>!"`.
   - `contar_palavras(frase)`: recebe uma frase e retorna a quantidade de palavras (`len(frase.split())`).
2. Crie o arquivo **`test_ex03_texto.py`** e escreva testes verificando:
   - `gerar_saudacao("  maria  ")` deve retornar `"Olá, Maria!"`.
   - `contar_palavras("Testar código evita bugs")` deve retornar `4`.
   - `contar_palavras("")` deve retornar `0`.
3. Rode no terminal:
   ```bash
   pytest lab01_qualidade/test_ex03_texto.py -v
   ```

---

## 🚀 Rodando Todos os Exercícios de Uma Vez

Depois de finalizar os 3 exercícios, rode todos juntos com um único comando:

```bash
pytest lab01_qualidade/test_ex*.py -v
```

Quando todos os testes aparecerem **verdes (`PASSED`)**, você está pronto para voltar ao `README.md` e resolver a **Parte 2 (`performance.py`)**!
