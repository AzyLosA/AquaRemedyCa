# Claude skills for this site

These folders are read by Claude Code only. They are outside the published site folder.

## Sources (pinned; read the diff before updating)
| Skills | Source | Commit | License |
|---|---|---|---|
| frontend-design, webapp-testing | anthropics/skills | 719bc4d | see LICENSE.txt in each folder |
| design-refinement | pbakaus/impeccable | 98b3a9d | Apache-2.0. Changed: reference texts only, new SKILL.md, no program, no hooks |
| web-quality-audit, accessibility, performance, core-web-vitals, seo, best-practices | addyosmani/web-quality-skills | afa8da9 | MIT |
| gbp-optimization, gbp-posts, service-area-seo, review-management, local-citations, bing-places, apple-business-connect, local-landing-pages, local-schema | garrettjsmith/localseoskills | fe9818c | MIT. No outside data service connected |

## Site rules (win over any skill)
- Facts only. No promises, guarantees, invented numbers or invented reviews.
- Never change the business name or address on the Google profile or on the site.
- Reviews: no incentives, no asking only happy clients, no suggested wording.
- Photos: our own, straight and clean, whole equipment in frame, no electrical boxes, no client details. One photo is used on one page only.
- Every page works on a phone and passes WCAG AA contrast.
- New design goes to the owners as a preview first.

## After any page build
Run `python3 tools/seo_finish.py` (favicon, social cards, image sizes, long titles). It is safe to repeat.
IndexNow key: `tools/indexnow_key.txt` (public by design, same file in the site root). After publishing, submit changed URLs to api.indexnow.org.
