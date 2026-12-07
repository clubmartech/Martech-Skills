# Universo sem identidade definida

Para carrossel de um universo que **não tem** sistema visual documentado (cliente, projeto
paralelo, teste de conceito). Club Martech e o universo pessoal do autor já têm identidade:
nunca derive paleta nem troque fonte para eles. Confira o universo antes de abrir esta página.

**Origem.** Passos iniciais adaptados, com palavras próprias, de uma skill genérica de terceiro
(`instagram-carousel`), a mesma que inspirou o contrato do gerador de carrosséis. No gerador,
estes passos foram substituídos pela marca pré-configurada; aqui ficam só para o caso sem marca.

## 1. Perguntar o mínimo

Nome, @ do perfil, uma cor principal (hex ou descrição), logo ou inicial, tom, imagens
disponíveis e idioma (padrão pt-BR). Havendo site ou material de marca, derive dele e diga
o que foi inferido. Sem esses dados, pergunte antes de gerar: não invente identidade de terceiro.

## 2. Paleta de seis tokens a partir de uma cor

| Token | Regra |
| --- | --- |
| `PRIMARIA` | a cor dada: barra de progresso, ícones, etiquetas |
| `PRIMARIA_CLARA` | ~20% mais clara: etiquetas e pílulas sobre fundo escuro |
| `PRIMARIA_ESCURA` | ~30% mais escura: texto de CTA, âncora do gradiente |
| `FUNDO_CLARO` | off-white na temperatura da primária, nunca `#fff` puro |
| `BORDA_CLARA` | um tom abaixo do fundo claro |
| `FUNDO_ESCURO` | quase preto tingido pela primária |

Gradiente: `linear-gradient(165deg, PRIMARIA_ESCURA, PRIMARIA, PRIMARIA_CLARA)`. Interpole os
hex reais no HTML; nome de variável no CSS final renderiza cor inválida. Confira contraste do
texto em cada fundo antes de exportar.

## 3. Par de fontes

| Tom | Título | Corpo |
| --- | --- | --- |
| Editorial | Playfair Display | DM Sans |
| Moderno | Plus Jakarta Sans 700 | Plus Jakarta Sans 400 |
| Acolhedor | Lora | Nunito Sans |
| Técnico | Space Grotesk | Space Grotesk |
| Expressivo | Fraunces | Outfit |
| Clássico | Libre Baskerville | Work Sans |

Escala de partida no layout de 420 px: título 28–34 px/600, corpo 14 px/400, etiqueta 10 px/600
em caixa alta com espaçamento 2 px. A sequência e a estrutura continuam pelo método da skill:
nada de sete slides fixos nem alternância obrigatória claro/escuro.

## 4. Ajuste por página

Na revisão, corrija só as páginas apontadas. Recompor o carrossel inteiro só quando a direção
mudar. A identidade derivada é provisória: registre-a junto da entrega para o responsável
pelo universo aprovar ou substituir.
