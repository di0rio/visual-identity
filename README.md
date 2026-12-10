# Identidade visual

Avatar pessoal e uma família de mascotes, desenhados em código (SVG gerado por Python).
Tudo aqui se regenera com um comando, e um mascote novo é um bloco de código.

![Urso pardo](png/urso-pardo-cor.png)

O urso pardo é o mascote principal. É o único com versão em cor: em preto e branco ele vira
"um urso qualquer", e o marrom é o que diz *pardo*.

![Família](png/familia-claro.png)

## Como usar

```bash
pip install -r requirements.txt
python3 render.py
```

O `render.py` roda os dois geradores e grava em `png/`:

| Arquivo | O que é |
| --- | --- |
| `<mascote>.png` | Cada mascote em 512 px, fundo transparente |
| `urso-pardo-cor.png` | Urso pardo em cor |
| `perfil-1024.png` | Avatar para perfil, transparente |
| `perfil-1024-fundo-branco.png` | Avatar com fundo branco, para tema escuro |
| `familia-claro.png` / `familia-escuro.png` | Todos os mascotes lado a lado em 300, 64, 32 e 20 px |

## Estrutura

```
mascotes/gen.py   gerador dos mascotes (as regras compartilhadas ficam aqui)
mascotes/*.svg    mascotes gerados
avatar/gen.py     gerador do avatar, redesenhado a partir de avatar/original.png
avatar/avatar.svg avatar gerado
render.py         SVG -> PNG e folhas da família
png/              arquivos exportados
```

## Regras de estilo dos mascotes

A família nasceu de uma referência: um gatinho em adesivo, só a cabeça. Estas regras fazem um bicho novo pertencer a ela.

1. **Só a cabeça, como adesivo.** Preenchimento branco, contorno preto grosso (`W = 16`). Sem corpo, sem sombra.
2. **Inclinada -18°, em 3/4 olhando para a esquerda.** O rosto fica à esquerda do centro.
3. **Rosto mínimo.** Olho fechado em traço curto (`eye()`), nariz em oval preto, boca em "Y" de gato.
4. **Só dois pesos de linha.** Contorno `W`, traços do rosto `F = 11`. Nunca um terceiro.
5. **Um traço marcante por bicho**, legível em 32 px. Esse traço é a identidade inteira:
   - panda: orelhas e manchas pretas nos olhos
   - urso pardo: focinho oval e orelha interna (mais o marrom na versão em cor)
   - axolote: guelras em leque dos dois lados
   - esquilo: rabo em espiral atrás da cabeça e dentinhos
   - tamanduá-bandeira: focinho em tubo, língua pra fora e faixa preta
6. **O que sai da cabeça é tubo branco com contorno** (`thick_line()`): rabo, guelra, língua.
   Linha preta fora da cabeça some em fundo escuro.
7. **Nada de fresta fina.** Branco espremido entre duas linhas pretas fecha em tamanho pequeno e parece duas peças.

### Como o contorno funciona

O `sticker()` desenha cada forma duas vezes: primeiro com traço preto grosso, depois preenchida de branco por cima.
Formas sobrepostas (cabeça + orelhas) viram uma silhueta só, sem operação booleana.
Desenhe algo *antes* do sticker para ficar atrás da cabeça (rabo, língua).
Desenhe *depois* para ficar no rosto.

## Criando um mascote novo

1. Abra `mascotes/gen.py` e copie um bloco existente (o urso é o mais simples).
2. Monte no quadro de 256×256, sem inclinar. O `svg()` aplica a inclinação e a escala.
3. Escolha o traço que identifica o bicho e faça ele grande.
4. Rode `python3 render.py` e olhe `png/familia-escuro.png` em 32 px. Se o traço sumiu, aumente ou corte detalhe.
5. Para cor, siga o urso: passe `fill=` para o `sticker()` e mantenha contorno e rosto pretos.

Prompt que funciona bem no Claude Code (`/logo-design`):

```text
/logo-design mascote novo: <bicho>, mesma família de ~/dev/identidade-visual (regras no README).
Traço marcante: <traço>. Precisa ler em 32 px em fundo escuro.
```

## Avatar

`avatar/original.png` é o desenho original à mão. O `avatar/gen.py` redesenha ele com estas correções:

- um peso de contorno (14) em vez de 12 a 18 px
- dois pesos de detalhe: 9 para sobrancelha e boca, 7 para os cílios
- fone em um círculo só, sem lascas onde encosta no rosto
- pálpebra lisa em vez de sobrancelha com calombos
- pontas do cabelo como mechas arredondadas, todas com a mesma terminação
- margem, para o recorte redondo não cortar o cabelo

Os pontos de `HAIR` e `FACE` foram medidos no original. Pontos marcados com `C` são cantos.
Nos outros, a curva passa suave (`smooth()` é Catmull-Rom).

## Decisões e aprendizados

- Testei e descartei uma borda branca em volta do avatar para fundo escuro.
  Em tema escuro, use o `perfil-1024-fundo-branco.png`.
- O laço do coque original virou "canudo" depois de limpo, então agora é uma mecha como as outras.
- Cabelo pontudo ficou agressivo, então as pontas são arredondadas.
- O tamanduá é o único mascote que não é cabeça redonda. Em 16 px a silhueta pode ser confundida com outra coisa.
