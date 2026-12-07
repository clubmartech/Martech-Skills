# Receitas de GSAP para página web

Referência da skill `ferramentas-html`. Serve para landing page, página especial, deck HTML e página de
ferramenta, quando o movimento tem função: revelar um título, chamar para o CTA, dar retorno de estado.
A API de cada recurso está nas skills oficiais `gsap-core`, `gsap-plugins` e `gsap-scrolltrigger`. Aqui
ficam só as **combinações** que já deram problema ou que se repetem.

**Vídeo renderizado não usa estas receitas.** HyperFrames tem timeline pausada e determinística, e
nenhuma destas receitas depende de hover, cursor ou rolagem real.

GSAP, incluindo SplitText, ScrollSmoother e os demais plugins, é gratuito para uso comercial desde a
versão 3.13. A licença proíbe usar o GSAP para construir ferramenta visual de animação sem código que
concorra com o Webflow. Usar em site, landing page ou ferramenta própria não cai nessa proibição. Se algum dia surgir um
"construtor de efeitos" para o usuário final, consulte os termos antes.

## Regra que vale para todas

Cada efeito tem três estados: `play()` (anima), `show()` (mostra o estado final na hora) e `reset()`.
Com `prefers-reduced-motion: reduce`, chame só `show()`. Faça isso dentro de `gsap.matchMedia()`, nunca
com um `if` solto, para o efeito se desfazer sozinho quando a preferência mudar.

```js
const mm = gsap.matchMedia();
mm.add({ movimento: "(prefers-reduced-motion: no-preference)", reduzido: "(prefers-reduced-motion: reduce)" }, (ctx) => {
  const { reduzido } = ctx.conditions;
  if (reduzido) { mostrarTudo(); return; }   // estado final, sem animação
  montarEfeitos();                           // tudo criado aqui é revertido pelo matchMedia
});
```

## 1. Texto que se revela sem piscar

O defeito comum é o texto aparecer inteiro, sumir e só então animar. A causa é o CSS mostrar o texto
antes de o JavaScript dividir as linhas.

```css
.js [data-revelar]:not(.pronto) { visibility: hidden; }
```

```js
document.documentElement.classList.add("js");          // no <head>, antes de pintar
document.fonts.ready.then(() => {                       // dentro de montarEfeitos()
  document.querySelectorAll("[data-revelar]").forEach((el) => {
    SplitText.create(el, {
      type: "lines", mask: "lines", autoSplit: true,
      onSplit(self) {
        el.classList.add("pronto");
        return gsap.from(self.lines, {
          yPercent: 100, duration: 0.8, ease: "power3.out", stagger: 0.08,
          scrollTrigger: { trigger: el, start: "top 85%", once: true },
        });
      },
    });
  });
});
```

- Divida depois de `document.fonts.ready`. Com fonte da web, a linha quebra em outro ponto quando a fonte
  chega.
- Com `autoSplit`, a animação **tem de nascer dentro de `onSplit` e ser devolvida** por ele, senão ela
  aponta para linhas que já não existem depois do redimensionamento.
- **Leitor de tela:** o padrão `aria: "auto"` basta para título. Em parágrafo com link, use
  `aria: "none"` no bloco animado (com `aria-hidden="true"`) e mantenha ao lado uma cópia escondida só
  visualmente, com o texto e os links reais.
- Se o JavaScript falhar, a classe `js` não entra e o texto aparece normal. Não esconda nada sem essa
  classe.
- Construa só o que está perto da tela. Página com 30 títulos divididos de uma vez fica lenta no celular.

Padrão conferido no repositório `codrops/TextCharacterAnimations` (MIT), que aplica as quatro regras
acima nos 19 efeitos dele.

## 2. Faixa de texto ou logos correndo (marquee)

Prefira **CSS puro** quando a faixa só corre: o conteúdo vai duplicado e a animação desloca 50%.

```css
.faixa { overflow: hidden; }
.faixa__trilho { display: flex; width: max-content; animation: correr 30s linear infinite; }
.faixa:hover .faixa__trilho { animation-play-state: paused; }
@keyframes correr { to { transform: translateX(-50%); } }
@media (prefers-reduced-motion: reduce) { .faixa__trilho { animation: none; } }
```

O segundo bloco do trilho recebe `aria-hidden="true"`, para o leitor de tela não ler tudo duas vezes.

Use GSAP só quando a faixa precisar reagir: mudar de direção com a rolagem, acelerar ou ser arrastada.
Nesse caso use o helper oficial `horizontalLoop`
(<https://gsap.com/docs/v3/HelperFunctions/helpers/seamlessLoop>) e mude a direção pelo
`self.direction` de um ScrollTrigger:

```js
const loop = horizontalLoop(".faixa__item", { repeat: -1, speed: 1 });
ScrollTrigger.create({ onUpdate: (self) => gsap.to(loop, { timeScale: self.direction, overwrite: true }) });
```

## 3. Botão magnético e cursor que segue

Só faz sentido com mouse. No toque, o efeito não tem onde agir e só gasta bateria.

```js
mm.add("(hover: hover) and (pointer: fine) and (prefers-reduced-motion: no-preference)", () => {
  const limpar = [...document.querySelectorAll("[data-magnetico]")].map((btn) => {
    const x = gsap.quickTo(btn, "x", { duration: 0.4, ease: "power3" });
    const y = gsap.quickTo(btn, "y", { duration: 0.4, ease: "power3" });
    const mover = (e) => {
      const r = btn.getBoundingClientRect();
      x((e.clientX - r.left - r.width / 2) * 0.3);
      y((e.clientY - r.top - r.height / 2) * 0.3);
    };
    const soltar = () => { x(0); y(0); };
    btn.addEventListener("pointermove", mover);
    btn.addEventListener("pointerleave", soltar);
    return () => { btn.removeEventListener("pointermove", mover); btn.removeEventListener("pointerleave", soltar); };
  });
  return () => limpar.forEach((fn) => fn());   // o matchMedia chama isto quando a condição deixa de valer
});
```

- `quickTo` reaproveita o mesmo tween. Criar um `gsap.to` a cada movimento do mouse acumula tweens.
- Desloque no máximo 30% da distância. Botão que foge do clique piora a conversão.
- O cursor que segue nunca esconde o cursor do sistema em campo de texto nem em link.

## 4. Rolagem suave: decida antes de instalar

Rolagem suave muda a sensação de toda a página, briga com âncoras e com rolagem dentro de pop-ups e
costuma atrapalhar quem usa teclado. **No WordPress com Elementor, o padrão é não usar.** Se a página
especial pedir:

- **ScrollSmoother** (do próprio GSAP) exige a estrutura `#smooth-wrapper > #smooth-content`, o que o
  Elementor não dá sem mexer no template.
- **Lenis** (MIT, versão 1.3.30 em 01/12/2026) roda sobre a rolagem nativa, então `position: sticky`,
  âncoras e acessibilidade continuam funcionando. Integração oficial com o ScrollTrigger:

```js
mm.add("(prefers-reduced-motion: no-preference) and (pointer: fine)", () => {
  const lenis = new Lenis();
  lenis.on("scroll", ScrollTrigger.update);
  const tick = (time) => lenis.raf(time * 1000);
  gsap.ticker.add(tick);
  gsap.ticker.lagSmoothing(0);
  return () => { gsap.ticker.remove(tick); lenis.destroy(); };
});
```

Inclua o `lenis.css` recomendado. Sem ele, elementos fixos e `overflow` internos se comportam mal.

## 5. Antes de entregar

- Abra com `prefers-reduced-motion: reduce` ligado (DevTools → Rendering) e confira se tudo aparece no
  estado final.
- Teste no celular: nenhum efeito de cursor ativo, nenhum texto escondido, rolagem sem engasgo.
- Desligue o JavaScript: o conteúdo continua legível.
- Rode o QA da ferramenta. Movimento não dispensa os portões da skill.

## Recursos de terceiros

Avaliados em 2026-12-02. A licença decide o que pode ser usado:

| Recurso | Pode usar | Não pode |
|---|---|---|
| Codrops Hub e demos do Codrops | código MIT, mantendo o aviso de copyright; confira a licença de cada repositório de terceiro | revender "design freebies" |
| Made With GSAP · Osmo | só com assinatura, em projeto próprio | colar código em repositório compartilhado ou público; recriar o efeito em outra plataforma |
| Annnimate | com assinatura, em projeto de cliente ou template | revender como biblioteca |
| GSAPify | não use: a licença se contradiz sobre o que é gratuito | — |

As receitas acima foram escritas a partir da documentação oficial do GSAP e do Lenis, sem copiar código
de recurso pago.
