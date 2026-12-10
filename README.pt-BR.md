<div align="center">

<img src="png/urso-pardo-cor.png" alt="O urso pardo, mascote principal: cabeça-adesivo marrom com focinho claro e olhos fechados" width="200">

**Avatar pessoal e uma família de mascotes, desenhados em código.**

Python e SVG · um comando regenera tudo · mascote novo é um bloco de código · todo mascote lê em 32 px

[Como usar](#como-usar) · [A família](#a-família) · [Regras de estilo](#regras-de-estilo) · [Criando um mascote](#criando-um-mascote) · [Avatar](#avatar)

[English](README.md) · **Português (Brasil)**

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="png/familia-escuro.png">
  <img src="png/familia-claro.png" alt="Os cinco mascotes lado a lado, cada um em 300, 64, 32 e 20 px: urso pardo, axolote, esquilo, panda e tamanduá-bandeira" width="100%">
</picture>

</div>

<br>

Cada desenho aqui é um script Python que escreve um SVG. Nada é desenhado à mão num editor: uma correção ou um bicho novo é uma mudança de código, e a família inteira segue as mesmas regras.

Projeto pessoal. O urso pardo é o mascote principal; os outros seguem o estilo dele.

## Como funciona

```
mascotes/gen.py ──▶ mascotes/*.svg ──┐
avatar/gen.py   ──▶ avatar/avatar.svg ┴─▶ render.py ──▶ png/
```

Cada mascote é um adesivo: o `sticker()` desenha as formas duas vezes, primeiro com traço preto grosso, depois preenchidas por cima. Formas sobrepostas (cabeça e orelhas) viram uma silhueta só, com um contorno só, sem operação booleana. O que é desenhado *antes* do sticker fica atrás da cabeça (rabo, língua); o que vem *depois* fica no rosto.

Depois, o `svg()` inclina a cabeça -18° e encaixa no quadro de 256×256. Todo bicho é montado em pé e sai na mesma pose.

## A família

<table>
<tr>
<td width="50%"><img src="png/urso-pardo-cor.png" alt="Urso pardo em cor"></td>
<td width="50%"><img src="png/urso-pardo.png" alt="Urso pardo em preto e branco"></td>
</tr>
<tr>
<td><b>Urso pardo, em cor.</b> O mascote principal e o único com cor: pelo <code>#9A6234</code>, focinho <code>#E6C49C</code>, contorno e rosto continuam pretos.</td>
<td><b>Urso pardo.</b> Focinho oval e orelha interna. Em preto e branco ele é "um urso"; o marrom é o que faz dele um urso pardo.</td>
</tr>
<tr>
<td><img src="png/panda.png" alt="Panda"></td>
<td><img src="png/axolote.png" alt="Axolote"></td>
</tr>
<tr>
<td><b>Panda.</b> Orelhas e manchas pretas, com os olhos fechados desenhados em branco dentro da mancha.</td>
<td><b>Axolote.</b> Guelras em leque dos dois lados e sorriso largo.</td>
</tr>
<tr>
<td><img src="png/esquilo.png" alt="Esquilo"></td>
<td><img src="png/tamandua-bandeira.png" alt="Tamanduá-bandeira"></td>
</tr>
<tr>
<td><b>Esquilo.</b> Rabo em espiral atrás da cabeça e dentinhos.</td>
<td><b>Tamanduá-bandeira.</b> Focinho em tubo, língua pra fora e a faixa preta da pelagem.</td>
</tr>
</table>

## Regras de estilo

A família nasceu de uma referência, um gatinho em adesivo, só a cabeça. Estas regras fazem um bicho novo pertencer a ela:

1. **Só a cabeça, como adesivo.** Preenchimento branco, contorno preto grosso (`W = 16`). Sem corpo, sem sombra.
2. **Inclinada -18°, em 3/4 olhando para a esquerda.** O rosto fica à esquerda do centro.
3. **Rosto mínimo.** Olho fechado em traço curto (`eye()`), nariz em oval preto, boca em "Y" de gato.
4. **Dois pesos de linha.** Contorno `W`, traços do rosto `F = 11`. Nunca um terceiro.
5. **Um traço marcante por bicho**, legível em 32 px. Esse traço é a identidade inteira.
6. **O que sai da cabeça é tubo branco com contorno** (`thick_line()`): rabo, guelra, língua. Linha preta fora da cabeça some em fundo escuro.
7. **Nada de fresta fina.** Branco espremido entre duas linhas pretas fecha em tamanho pequeno e parece duas peças.

## Criando um mascote

1. Copie um bloco em `mascotes/gen.py`. O urso é o mais simples.
2. Monte o bicho em pé no quadro de 256×256; o `svg()` aplica a inclinação e a escala.
3. Escolha o traço que identifica o bicho e faça ele grande.
4. Rode `python3 render.py` e olhe `png/familia-escuro.png` em 32 px. Se o traço sumiu, aumente ou corte detalhe.
5. Para cor, siga o urso: passe `fill=` para o `sticker()` e mantenha contorno e rosto pretos.

Prompt que funciona no Claude Code:

```text
/logo-design mascote novo: <bicho>, mesma família de ~/dev/identidade-visual (regras no README).
Traço marcante: <traço>. Precisa ler em 32 px em fundo escuro.
```

## Avatar

<img src="png/avatar-antes-depois.png" alt="O avatar desenhado à mão à esquerda e o redesenho à direita: mesmo cabelo, rosto e fone, com peso de linha uniforme e pontas do cabelo arredondadas" width="100%">

`avatar/original.png` (à esquerda) é o desenho original à mão. O `avatar/gen.py` redesenha ele ponto a ponto (à direita), mantém a silhueta e a cara de tédio e corrige o que não se sustentava:

- um peso de contorno em vez de vários;
- o fone em um círculo só, sem lascas onde encosta no rosto;
- pálpebra lisa em vez de sobrancelha com calombos;
- pontas do cabelo como mechas arredondadas, todas com a mesma terminação;
- margem, para o recorte redondo do perfil não cortar o cabelo.

<details>
<summary>As medidas</summary>

| | Original | Redesenho |
|---|---|---|
| Contorno | 12 a 18 px | **14** |
| Sobrancelha e boca | 8 a 14 px | **9** |
| Cílios | 6 px | **7** |
| Fio do fone | duas linhas de 5 px | **miolo de 7 px, borda de 6 px** |
| Margem de cima | 3 px | **~7%** |

Medido no original de 400×400. Em `HAIR` e `FACE`, pontos marcados com `C` são cantos; nos outros a curva passa suave (`smooth()`, Catmull-Rom).

</details>

## Decisões (não reabrir sem motivo novo)

- **Sem borda branca em volta do avatar.** Foi testada para fundo escuro e descartada. Em tema escuro, use o `perfil-1024-fundo-branco.png`.
- **Sem cabelo pontudo.** As pontas finas ficaram agressivas; agora são mechas arredondadas.
- **Sem o laço do coque.** Depois de limpo ele parecia um canudo, então virou uma mecha como as outras.
- **Cor só no urso.** A família fica em preto e branco; o urso é a exceção porque a cor é o nome dele.
- **O tamanduá é o único mascote que não é cabeça redonda.** Em 16 px a silhueta pode ser confundida com outra coisa.

## Como usar

```bash
pip install -r requirements.txt
python3 render.py
```

O `render.py` roda os dois geradores e grava em `png/`:

| Arquivo | O que é |
|---|---|
| `<mascote>.png` | Cada mascote em 512 px, fundo transparente |
| `urso-pardo-cor.png` | O urso pardo em cor |
| `perfil-1024.png` | O avatar para perfil, transparente |
| `perfil-1024-fundo-branco.png` | O avatar com fundo branco, para tema escuro |
| `avatar-antes-depois.png` | Original e redesenho lado a lado |
| `familia-claro.png` / `familia-escuro.png` | Todos os mascotes em 300, 64, 32 e 20 px |

A pasta `png/` vai no commit, para o README mostrar sempre os desenhos atuais. Rode o `render.py` antes de todo commit que muda um desenho.

## Direitos

Não há arquivo de licença: o avatar e os mascotes são identidade pessoal, e todos os direitos são reservados.
