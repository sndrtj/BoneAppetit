# Bone Appétit

*Skeletons in, dinner out.*

![Bone Appétit preview](BoneAppetit/About/Preview.png)

A small Rimworld mod that turns the dead into fertilizer. Got a map full of skeletons and no crematorium? Grind rotting
corpses and picked-clean skeletons into bonemeal at a crafting spot or butcher spot, then spread it on your fields
as bonemeal mulch to enrich the soil.

## Features

- **Bonemeal** (new item): grind 1 corpse into 20 bonemeal via the `render bonemeal` bill at a crafting spot, butcher
  spot, or butcher table. Accepts rotting corpses and skeletons by default.
- **Bonemeal mulch** (new 1×1 building): costs 20 bonemeal per tile and sets that cell's fertility to 1.5, using the
  same mechanism as the vanilla hydroponics basin. Crops can be sown directly on the mulch.
- **Bonemeal research** (new, cheap Neolithic-tier project, available from tribal starts): unlocks both the recipe and
  the mulch building.

## How to play

1. Research Bonemeal.
2. Build a crafting spot (or butcher spot / butcher table) and add the bill `render bonemeal`. Feed it skeletons and
   rotting corpses.
3. Architect → Production → place `bonemeal mulch` on your field cells (20 bonemeal each), then sow crops on top.

> [!NOTE]
> Mulch sets fertility to 1.5, but fertility ≠ growth rate! Rimworld scales the bonus by each crop's fertility
> sensitivity. For example, potatoes effectively get ~1.2x, most crops around 1.25x and haygrass and hops a bit more.
> Mulch also lifts poor soil above the minimum fertility.

## Compatibility

- RimWorld 1.7 only for now.

## License

MIT, see the [LICENSE](LICENSE)
