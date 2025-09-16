# Projeto 2 – Algoritmos de Busca (A* / BFS) — README

Este README ensina a **executar** o script principal `AlgoritmoDeBusca.py` que implementa:
- **A\*** (melhor solução, usando heurística),
- **BFS** (pior/ingênua para comparação, ignora pesos),
- **BÔNUS do fio** (limita a distância total do caminho).

A saída segue o formato exigido no enunciado (iterações com a “Lista/Fila”, medida de desempenho, e resumo final).

---

## 1) Requisitos

- **Python 3.8+** instalado (Windows, Linux ou macOS).
- **Nenhuma biblioteca externa** é necessária: o código usa apenas a biblioteca padrão (`heapq`, `collections.deque`, etc.).

Verifique sua versão de Python:
```bash
python --version
# ou
python3 --version
```

> Se aparecer Python 2.x, use `python3` nos comandos abaixo.

---

## 2) Estrutura do projeto

```
.
├── AlgoritmoDeBusca.py     # Script principal (A*, BFS e bônus do fio)
├── teste.txt               # Arquivo de entrada (exemplo fornecido)
└── README.md               # Este guia
```

Você pode renomear o arquivo de entrada; o script perguntará o nome no console.

---

## 3) Formato do arquivo de entrada

O arquivo é **texto simples**. Comentários são iniciados por `%` (tudo após `%` é ignorado).

Exemplo **compatível** (`teste.txt`):

```prolog
ponto_inicial(a0).
ponto_final(f0).
orientado(s).          % 's' orientado; use 'n' para não orientado

pode_ir(a0,b0,95).
pode_ir(a0,c0,44).
pode_ir(a0,d0,98).
pode_ir(a0,e0,49).
pode_ir(b0,c0,60).
pode_ir(b0,e0,31).
pode_ir(b0,f0,44).
pode_ir(d0,c0,32).
pode_ir(d0,e0,28).
pode_ir(d0,f0,34).

% heurística h(no, objetivo, valor)
h(a0,f0,58).
h(b0,f0,24).
h(c0,f0,34).
h(d0,f0,37).
h(e0,f0,5).
h(f0,f0,0).
```

**Obrigatório ter:**
- `ponto_inicial(X).`
- `ponto_final(Y).`
- `orientado(s).` ou `orientado(n).`
- Uma ou mais linhas `pode_ir(origem,destino,custo).`
- Heurísticas `h(no, ponto_final, valor)` para o **mesmo objetivo** declarado em `ponto_final` (recomendado p/ A\*).

> Se `orientado(n)` (não orientado), o script cria automaticamente as arestas nos dois sentidos.

---

## 4) Execução

No **mesmo diretório** dos arquivos:

### Windows (PowerShell/CMD)
```bash
python AlgoritmoDeBusca.py
```
### Linux/macOS
```bash
python3 AlgoritmoDeBusca.py
```

O programa pedirá:
1. **Nome do arquivo** (ex.: `teste.txt`).
2. **Algoritmo**:
   - `1` → **A\***
   - `2` → **BFS** (pior caso / ignora pesos)
   - `3` → **A\*** com **limite do fio** (bônus)
3. Se escolher **3**, informe o **comprimento do fio** (inteiro).

### (Opcional) Usar ambiente virtual
```bash
# Linux/macOS
python3 -m venv .venv
source .venv/bin/activate
python AlgoritmoDeBusca.py

# Windows (PowerShell)
python -m venv .venv
.venv\Scripts\Activate.ps1
python AlgoritmoDeBusca.py
```

---

## 5) Saída esperada (formato)

Durante a execução de cada algoritmo, serão mostradas **iterações** com:
- **Lista/Fila**: conteúdo da estrutura de controle (heap do A* ou fila do BFS).
- **Medida de desempenho (nós explorados)**: contador incremental.
- **Bônus do fio**: também imprime `Fio restante:` e **descarta expansões** que ultrapassem o limite.

Ao final:
- **Distância** (A\*): soma dos pesos no caminho encontrado.
- **Caminho**: sequência de nós (ex.: `a0 – e0 – c0 – f0`).
- **Medida de desempenho**: total final.

> Observação: no A\*, a “Lista” exibida é um **snapshot** do que ficou na heap **após remover** o nó corrente; pode aparecer “(vazia)” em algumas iterações.

---

## 6) Exemplos

### 6.1) A*
```
Digite o nome do arquivo (ex: teste.txt): teste.txt

Escolha o algoritmo:
1 - A*
2 - BFS (pior caso)
3 - A* com limite de fio
Opção: 1

Início da execução
Iteração 1:
Lista: (vazia)
Medida de desempenho (nós explorados): 0
...
Fim da execução
Distância: 52
Caminho: a0 – e0 – c0 – f0
Medida de desempenho (nós explorados): 7
```

### 6.2) BFS (pior caso)
```
Opção: 2
Início da execução
Iteração 1:
Fila: (a0)
Medida de desempenho (nós explorados): 0
...
Fim da execução
Distância (número de passos): 3
Caminho: a0 – e0 – c0 – f0
Medida de desempenho (nós explorados): 5
```

### 6.3) A* com fio (bônus)
```
Opção: 3
Qual o comprimento do fio? 21

Iteração 1:
...
Fio restante: 21
...
Fio excedido – Caminho descartado
...
```

---

## 7) Solução de problemas

- **Arquivo não encontrado**: garanta que o nome digitado está correto e que o `.txt` está no mesmo diretório do script.
- **Arquivo inválido**: verifique se existem `ponto_inicial(...)` e `ponto_final(...)` e se a sintaxe dos `pode_ir(...)`/`h(...)` está correta (parênteses/virgulas/ponto final).
- **Heurística ausente para alguns nós (A\*)**: prefira declarar `h(no, fim, valor)` para todos os nós relevantes; caso contrário, a busca pode ficar mais lenta ou sem logs claros.
- **BFS retorna poucos passos mas custo maior**: é esperado (BFS não minimiza a soma dos pesos, apenas o número de arestas).

---

## 8) Notas para o relatório

- **Melhor solução**: A\* com heurística admissível (p. ex., distância em linha reta).
- **Pior solução**: BFS (ignora pesos).
- **Medida de desempenho**: “nós explorados” (impresso a cada iteração).
- **Bônus (fio)**: poda de caminhos com custo acumulado acima do limite informado.

---

## 9) Licença / Autoria

Uso acadêmico para a disciplina de IA – UNIOESTE. Sinta-se à vontade para versionar junto do relatório.

---

## 10) Modo rápido (cola)
```bash
# 1) Coloque 'AlgoritmoDeBusca.py' e 'teste.txt' no mesmo diretório.
# 2) Execute:
python AlgoritmoDeBusca.py     # ou python3 AlgoritmoDeBusca.py
# 3) Informe 'teste.txt' quando solicitado.
# 4) Escolha: 1 (A*), 2 (BFS) ou 3 (A* com fio).
# 5) (se 3) Informe o comprimento do fio.
```
