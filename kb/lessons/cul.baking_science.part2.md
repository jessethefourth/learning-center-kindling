---
id: lesson.cul_baking_science.part2
topic: cul.baking_science
part: 2
title: "Leavening and the oven: yeast, baking soda, baking powder and steam"
est_minutes: 35
sources:
  - https://annex.exploratorium.edu/cooking/bread/yeast_temp.html
  - https://www.kingarthurbaking.com/pro/reference/bakers-percentage
---

## Learn
Part 1 built the balloon (gluten, or egg and starch structure in cakes). This part is about the gas
that inflates it and what the oven does to lock the shape in. Bakers call anything that makes gas
**leavening**. There are three kinds: biological, chemical and physical.

### Biological: yeast
Yeast is a living fungus. It eats sugars (some added, most released from starch by enzymes in the
flour) and produces **carbon dioxide** (the gas) and **ethanol** plus flavour compounds. This is
**fermentation**. It is slow, which is the point: a long, cool rise gives yeast and enzymes time to build
flavour, which is why many bakers retard dough overnight in the fridge.

Yeast is temperature-sensitive. Warmer dough ferments faster, until it gets too hot: yeast cells die at
about **130–140°F (55–60°C)**. In the oven that's useful, because fermentation stops on its own. In a
mixing bowl it's a mistake, which is why recipes warn against very hot water.

**Over-proofing:** let dough rise too long and the yeast runs low on food while the gluten
overstretches. The loaf collapses or spreads in the oven instead of rising.

### Chemical: baking soda and baking powder
Both release CO2 from a chemical reaction, fast, with no waiting.
- **Baking soda** (sodium bicarbonate) is a *base*. It needs an *acid* in the recipe to react:
  buttermilk, yogurt, brown sugar, natural cocoa, lemon juice. Too much soda, or not enough acid, leaves
  unreacted soda that tastes soapy or metallic and over-browns the bake.
- **Baking powder** is soda with its acid already mixed in, kept dry. Most supermarket powder is
  **double-acting**: one acid reacts as soon as the batter is wet, a second only once it's heated. That
  gives a first lift in the bowl and a second in the oven, so the batter can wait a little.

### Physical: air and steam
- **Air** beaten in: creaming butter and sugar, whipping egg whites for a sponge or meringue. The
  bubbles are seeds that other gases (and steam) expand.
- **Steam**: water turning to vapour expands enormously. Puff pastry, choux (cream puffs) and popovers
  rise mostly on steam, with no yeast or powder at all.

### What the oven does, in order
| As the inside heats | What happens |
| --- | --- |
| Early minutes | **Oven spring**: gas expands, yeast has a last burst, and water and ethanol turn to vapour, so the loaf grows quickly |
| ~130–140°F (55–60°C) | Yeast dies; fermentation stops |
| Higher | Starch absorbs water and swells (**gelatinization**); gluten and egg proteins set. The foam becomes a solid sponge |
| Surface, once dry | Browning: Maillard reactions and caramelisation give crust colour and flavour (cul.browning_chemistry) |

The order explains the precision. If the structure sets *before* the gas has expanded (oven too hot,
too little leavening), the bake is dense. If the gas expands *before* the structure can hold it (too much
leavening, weak gluten, over-proofed), it rises and then collapses. Ratios decide which side you land on.

**Analogy (IT change control):** baking is a deployment with no rollback. The oven is the production
push: once proteins set, you can't undo the release. So you do the work up front, in a tested "config"
(the formula in baker's percentages), and you change one variable at a time when you troubleshoot.

## Example: troubleshooting a flat banana bread
A quick bread came out dense, slightly bitter and very dark. The recipe: baking soda as the only
leavener, with mashed bananas and white sugar. Last time it used buttermilk; this time, regular milk.
1. **Leavening type:** baking soda, so it needs an acid.
2. **What changed:** buttermilk (acidic) was replaced with milk (barely acidic). Less acid means less
   CO2, so the loaf is dense.
3. **The bitter, dark result:** unreacted soda leaves an alkaline batter, which tastes soapy or bitter
   and browns faster.
4. **Fix:** go back to buttermilk, or swap some soda for baking powder, which brings its own acid. Change
   one thing, bake again, and note the result.

## Practice
1. A muffin recipe uses only baking soda. Name two ingredients that could supply the acid it needs.
2. What are the two moments when double-acting baking powder releases gas?
3. Puff pastry contains no yeast or baking powder. What makes it rise?
4. A loaf's centre reads 120°F (49°C) in the oven. Is its yeast still active?
5. A dough rose for twice the planned time and then collapsed in the oven. What happened?
6. A cake rose beautifully and then sank in the middle as it cooled. Name one likely cause.

*Answers:* 1. Any two of buttermilk, yogurt, brown sugar, natural cocoa, lemon juice · 2. When the batter gets wet, and again when it heats up · 3. Steam from the water in the butter and dough · 4. Yes: it's still below the 130–140°F (55–60°C) range where yeast dies · 5. Over-proofing: the yeast ran low on food and the gluten overstretched, so it couldn't hold the gas · 6. Too much leavening (gas expanded before the structure set), or it came out underbaked before the starch and proteins had fully set.

## Apply it
Run a soda-versus-powder test with pancakes. Make one small batter with flour, milk, egg and baking soda
but no acid, and a second identical batter using baking powder instead. Cook one pancake from each in the
same pan. Compare height, colour and taste (the soda-only one should be flatter, darker and taste a little
soapy). Then add a spoon of lemon juice or yogurt to the soda batter and cook a third: you've just watched
an acid–base reaction make CO2.

## Bridges
The *kitchen as a chemistry lab* bridge ties this to math.chemistry_basics: soda plus acid is a textbook
acid–base reaction, and yeast fermentation is the same biology that brewers and food scientists study.
The crust colour links back to cul.browning_chemistry, and baker's percentages from part 1 feed
cul.food_costing when you price what you bake.

## Summary
- Leavening is biological (yeast: CO2 and ethanol from sugars), chemical (soda and powder) or physical (air, steam).
- Baking soda is a base and needs an acid; baking powder carries its own acid, and double-acting powder releases gas when wet and when hot.
- Yeast dies at about 130–140°F (55–60°C), so oven spring is its last burst before fermentation stops.
- In the oven, gas expands first, then starch gelatinizes and proteins set; ratios decide whether structure and gas line up.
- Troubleshoot like change control: one variable at a time, written down.
