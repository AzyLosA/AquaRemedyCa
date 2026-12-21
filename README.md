# Los Angeles Home Water Guide — by AquaRemedy

Plain, sourced answers to the questions Los Angeles homeowners ask about their tap water, from the team at [AquaRemedy](https://aquaremedyca.com/), a water treatment company in Sherman Oaks that tests home water and helps homeowners choose water softeners, whole house filtration, reverse osmosis drinking water and leak protection across Los Angeles, Ventura and Orange County.

This repository is also the source of the website [aquaremedyca.com](https://aquaremedyca.com/).

## Quick answers

**Does Los Angeles tap water contain chloramine?**
Yes. LADWP disinfects with chloramine, formed by adding ammonia to chlorine. It lasts longer in the pipes than chlorine. Removing it takes catalytic carbon sized to the home's flow, or reverse osmosis for drinking water.
Sources: [LADWP](https://www.ladwp.com/residential-services/water-quality/improving-water-quality-home), [US EPA](https://www.epa.gov/dwreginfo/chloramines-drinking-water).

**Is Los Angeles water hard?**
Usually, yes. Imported and groundwater sources carry calcium and magnesium. Hardness changes by neighborhood and season; LADWP publishes yearly figures in its [drinking water quality report](https://dwqr.ladwp.com/). Only a test at your tap gives your number.

**Softener or salt-free conditioner?**
A salt-based softener removes hardness: no spots, less soap, less scale. A salt-free conditioner (template assisted crystallization) reduces new scale but the water stays hard. [Full guide](https://aquaremedyca.com/guides/softener-vs-salt-free).

**Tank or tankless reverse osmosis?**
Tankless: smaller, steadier flow, usually less waste water, needs an outlet. Tank: lower cost, no power needed. [Full guide](https://aquaremedyca.com/guides/tank-vs-tankless-ro).

**What water pressure is too high?**
The California Plumbing Code (§608.2) requires a pressure regulator where static pressure exceeds 80 psi. [Full guide](https://aquaremedyca.com/guides/water-pressure).

**What should I test before buying a system?**
Hardness (grains per gallon), total chlorine, pH, total dissolved solids, static pressure, and iron if you see orange stains.

## Guides
- [Los Angeles tap water, explained](https://aquaremedyca.com/guides/los-angeles-water)
- [Softener or salt-free conditioner?](https://aquaremedyca.com/guides/softener-vs-salt-free)
- [Tank or tankless reverse osmosis?](https://aquaremedyca.com/guides/tank-vs-tankless-ro)
- [High water pressure and PRVs](https://aquaremedyca.com/guides/water-pressure)
- [Hard water and scale](https://aquaremedyca.com/equipment/hard-water-scale)
- [Chlorine smell and bad taste](https://aquaremedyca.com/equipment/chlorine-smell-bad-taste)

## About AquaRemedy
- Sherman Oaks, CA · serving Los Angeles County, Ventura County and Orange County
- Phone: (818) 658-2558 · open every day 9 am – 8 pm
- [Book a water test](https://online-booking.workiz.com/?ac=44762d12f9fe8ab3c8d2fd078a03f3ecd911e3251755bb690c6f842ab5299fee)
- Reviews: [Google](https://maps.app.goo.gl/63tp7vv8SpdgB3py7) · [Yelp](https://www.yelp.com/biz/aqua-remedy-los-angeles-3) · [Thumbtack](https://www.thumbtack.com/ca/sherman-oaks/water-softening/aquaremedy-smart-water-filters/service/545327910515572748)

## For developers
Static site in `New Site w:o pictures/` (HTML + `assets/site.css`), deployed by Cloudflare Workers on every push to `main` (`wrangler.jsonc`). Service pages and guides are generated with `python3 tools/build.py "New Site w:o pictures"` from `tools/pages.json` and `tools/guides.json`. The Brio drinking water catalog (`/equipment/brio-drinking-water`) is built from `tools/brio_catalog.json` (manufacturer data with a source URL and date on every card): `python3 tools/build.py "New Site w:o pictures" --catalog-only`.
