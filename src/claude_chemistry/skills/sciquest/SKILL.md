---
name: sciquest
description: Search Scripps SciQuest (Jaggaer procurement) for commercial availability, suppliers, pack sizes and prices of a chemical — READ-ONLY, never carts or orders. Load whenever a synthesis, route, building block, reagent or starting material comes up and availability/price matters, or when asked to "check SciQuest", "can we buy X", "who sells X", "how much is X", or to check whether Samuel has ordered something before. Covers SMILES→CAS resolution, the headless-first / headed-for-login browser loop, and result extraction.
---

# SciQuest availability search (read-only)

Scripps SciQuest = Jaggaer tenant, SSO through Microsoft Entra. Drive it with the
Playwright MCP servers; both share one browser profile, so cookies (the SSO session) carry
over between them.

- `mcp__playwright__*`: **headless, the default.** Use it for all searching.
- `mcp__playwright-headed__*`: a visible window on the Windows desktop (WSLg). Use it **only**
  when a human has to act: Microsoft password, MFA number match, or a visual check.

**Only one browser can hold the profile at a time.** Before switching servers, call
`browser_close` on the one you're leaving. If a call fails with "Browser is already in use",
another server or session holds the profile. Call `browser_close` on your other server; if
it's a different session's process, ask Samuel before killing it.

## Hard rule: read-only
Search, read and screenshot only. **Never** click Add To Cart, Checkout, Submit, Assign,
Approve, or create, edit or delete requisitions, favorites or carts. Opening a product or
order detail page to read it is fine. Ordering is Samuel's call: report the part number and
let him buy.

## 1. Resolve the query to a CAS number
Search by CAS, because supplier product names are inconsistent (the same compound shows up
as "(R)-1-Boc-piperazine-3-carboxylic acid" and as "(2R)-4-(tert-butoxycarbonyl)piperazine-2-carboxylic acid").
```bash
curl -s "https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/smiles/synonyms/JSON" \
  --data-urlencode "smiles=<SMILES>" | python3 -c "import json,sys,re;s=json.load(sys.stdin)['InformationList']['Information'][0]['Synonym'];print([x for x in s if re.fullmatch(r'\d+-\d\d-\d',x)])"
```
- Also get the IUPAC name and **check stereo**: PubChem's (R)/(S) label versus what the user
  said or drew. Point out a mismatch, and remind the user that hits may include the other
  enantiomer or the racemate under a different CAS.
- If there's no CAS (a novel or obscure compound), search by name, then fall back to the
  Chemicals structure search (Browse → Chemicals, `/apps/Router/ChemicalResourceSearch`).

## 2. Open SciQuest (headless) and detect the login state
Navigate with the headless server to the SSO entry point:
`https://solutions.sciquest.com/apps/Router/SAMLAuth/Scripps`
(Not `Login?OrgName=Scripps`: that is the local-password form, which doesn't work for SSO users.)

- Page title "Shopping Home Page" / URL `.../ShoppingDashboardUserDetails` means **logged in**.
  Go to step 3.
- URL on `login.microsoftonline.com` (or anything asking for an email, password, "Approve
  sign in request", or a number to enter) means **logged out**. Run the login loop.

## 2a. Login loop (headless → headed → headless)
1. `mcp__playwright__browser_close` (releases the profile).
2. `mcp__playwright-headed__browser_navigate` to the SAMLAuth URL. A Chromium window opens on
   Samuel's desktop.
3. Tell Samuel to sign in, in that window: password and MFA. **Never ask for, type or
   store his password.** If Entra shows a number-match code, read it from a snapshot or
   screenshot and relay it to him. If Entra offers "Stay signed in?", have him pick **Yes**,
   since that is what makes the session persist for later headless runs.
4. Poll with `browser_wait_for` (text "Shopping", timeout 30 s, repeat) or a snapshot until
   the title is "Shopping Home Page".
5. `mcp__playwright-headed__browser_close`, then continue headless from step 2. It should
   now land straight on Shopping Home.

If headless keeps getting bounced to Microsoft right after a successful headed login,
Entra may be rejecting the headless user agent. Fall back to doing the search in the
headed server, and note it in the "Learned" section of this file.

## 3. Product search
On Shopping Home there are **two** search boxes; use the right one:
- searchbox **"Search for products, suppliers, forms, part number, etc."** is the catalog
  product search. Type the CAS and submit. It lands on "Product Search - All" with a
  "Search Results: N" header.
- searchbox **"Quick Search All"** (top bar) searches *documents*: requisitions and POs.
  Running the CAS through it as well is useful, because it shows whether Samuel has
  **ordered this before** (it lists requisition and PO numbers). Report those too.

Wait around 5 s after submitting; results render late.

## 4. Extract results
`browser_evaluate` on the results page, then dedupe:
```js
() => [...document.querySelectorAll('a')]
  .filter(a => /<CAS>|<name fragment>/i.test(a.textContent))
  .map(a => { let c=a; for (let i=0;i<6&&c.parentElement;i++){ c=c.parentElement;
      if (/USD/.test(c.innerText) && /Part Number/.test(c.innerText)) break; }
    return c.innerText.replace(/\s*\n\s*/g,' | ').replace(/Check Availability.*$/,''); })
  .filter((v,i,s)=>s.indexOf(v)===i).join('\n')
```
- The first page shows about 20 cards. If N is larger, page through or use the supplier
  filter, and say how many you didn't look at.
- Screenshots go under `data/` (`browser_take_screenshot` with filename
  `data/sciquest_<CAS>.png`). The MCP server can only write inside the workspace, not the
  scratchpad.
- Stock levels sit behind "Check Availability" (a click-through, which is read-only and OK
  if asked). Don't claim stock status you didn't check.

## 5. Report
A table with columns supplier | catalog/part # | pack size | price | $/g, sorted by usefulness.
Then: the cheapest small pack, the cheapest bulk $/g, any previous requisitions/POs, stereo
caveats, and what you didn't check. VWR listings are often resold Ambeed, Oakwood or similar;
mention the original catalog number when it's visible (e.g. "A316487" is an Ambeed number).

## Learned (append with date)
- 2026-12-10: SSO session persisted across browser restarts in profile
  `~/.cache/ms-playwright-mcp/mcp-chrome-for-testing-f66a5b6`; CAS search for 192330-11-3
  gave 39 hits (VWR/Ambeed, ChemScene, Combi-Blocks, Enamine, Oakwood, eNovation).
- 2026-12-10 (after reboot), verified: headless lands logged in; headless → `browser_close` → headed →
  `browser_close` → headless all keep the session; the headed browser really has no `--headless`
  flag and runs on WSLg `DISPLAY=:0`. CAS 15761-39-4 (Boc-Pro-OH) gave 72 hits.
- Target the search box by the `ref` from the navigate snapshot (grep the .yml for "Search for products").
  A CSS selector like `searchbox[name=...]` doesn't match.
- `browser_close` once hung for more than 120 s (moved to the background) even though Chromium had
  already exited. Check with `pgrep -af chrome-linux64/chrome`; if nothing is running, the profile is
  free and you can carry on. **Correction (same day):** that hung close left the headless server wedged.
  The 30-min idle timeout aborted it, and every later call (even `about:blank`) timed out at 60 s,
  with no Chromium or profile lock left behind. Fix: `/mcp` → reconnect `playwright` (restarts the
  server). Until then, run searches on `playwright-headed`.
