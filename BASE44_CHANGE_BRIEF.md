<!--
Change brief for the base44 deployment of "Möhrike's Kitchen".
Captured from the chat thread on 2026-06-25 so it can be versioned alongside
the recipe data. Recipes live in base44's database now (imported once from
recipes.json), so edits made here for review/clarity won't auto-flow to the
running app — re-import or edit the base44 Recipe entity to roll them out.
-->

# base44 Change Brief — Möhrike's Kitchen

Paste each block below into the base44 builder chat, one at a time, and check the result before moving to the next. Ordered by impact.

---

## 1. Show the Marco notes (the big one)

**First, confirm the field exists.** In base44, open the **Recipe** entity and check whether there's a `marco_note` field with text in it. If the import didn't bring it across, that's why nothing shows. Tell me if it's missing and I'll give you a re-import step.

**Then paste this:**

> On the recipe detail page, if the recipe has a `marco_note` value, add a "note from Marco" card just above the Ingredients section. Style it warmly: a soft terracotta-tinted background (#FBF1EC), rounded corners, a small heart icon, and the note text in the Caveat handwritten font at a slightly larger size. Add a small label above it like "♥ Marco says". If `marco_note` is empty, show nothing. Also, on the recipe cards in the browse list, show a small filled-heart icon in the corner for any recipe that has a `marco_note`, so she can spot the personal ones.

---

## 2. Fix the targets so the rings agree

The macros currently sum to ~2060 kcal but the calorie goal is 3000 — they'll never reconcile. Set real numbers with her, then make sure **protein×4 + carbs×4 + fat×9 ≈ the kcal goal**.

Example of a self-consistent set (≈1800 kcal — adjust to whatever she actually wants):

| kcal | Protein | Carbs | Fat |
|------|---------|-------|-----|
| 1800 | 130g | 160g | 50g |

*(130×4 + 160×4 + 50×9 = 520 + 640 + 450 = 1810 ≈ 1800.)*

You can just type these into **Profile → Edit targets** — no builder prompt needed. If you'd like the app to warn when the numbers don't add up, paste:

> On the Edit targets screen, show a small live hint under the inputs: calculate protein×4 + carbs×4 + fat×9 and if it differs from the kcal goal by more than ~10%, show a gentle note like "Heads up — your macros add up to {X} kcal, which doesn't match your {goal} kcal target." Don't block saving.

---

## 3. Remove the "Reset everything (test mode)" button

> Remove the "Reset everything (test mode)" button from the Profile page entirely. It should not be visible to the user.

*(If you still want it for your own testing, ask base44 to only show it for your admin email instead of removing it.)*

---

## 4. Replace the `[HER NAME]` placeholder

This matters most once the notes are visible (fix #1) — otherwise they'll literally read "[HER NAME]". Two options:

- **Quickest:** in the Recipe entity, find-and-replace `[HER NAME]` with her real name across all `marco_note` values.
- **Builder prompt:**

> In every recipe's `marco_note` text, replace the literal string "[HER NAME]" with "Möhrike" (or her preferred name). Do this as a one-time data update across all Recipe records.

*(Tell me her name and I'll bake it into this prompt for you.)*

---

## Quick polish (optional, low effort)

**Undo on delete:**
> When a logged food item is deleted from the diary, don't remove it silently — show a toast at the bottom for ~5 seconds saying "Removed — Undo", and restore the item if she taps Undo.

**Grammar fix:**
> In the food logger, when a recipe has 1 portion, show "1 portion" not "1 portions". Pluralise correctly based on the number.

**Trust the high-protein filter:**
> Re-evaluate the "high-protein" tag: only keep it on recipes where protein per serving is meaningfully high (e.g. ≥20g, or ≥25% of calories from protein). Remove it from low-protein recipes like Smoor with Pap (11g) and Veggie Potjie (12g).

**Smarter logger sort:**
> In the "Add food → Recipes" list, sort recipes to match the selected meal first (e.g. Breakfast tab shows breakfast recipes first), then alphabetically. Right now desserts appear at the top regardless of meal.

---

## 5. New feature — "Möhrike's Finds" (let her add/upload her own recipes)

> Add a "Möhrike's Finds" feature so she can save her own recipes. On the Recipes (Our Kitchen) page, add a prominent "+ Add a recipe" button. Tapping it opens an Add Recipe flow with three ways to start:
>
> 1. Snap or upload a photo — take a photo, or upload/drag-and-drop an image (e.g. a page from a cookbook). Use AI to read the photo and auto-fill the recipe fields. Support multiple photos for multi-page recipes.
> 2. Paste text — a box where she can paste or drop in recipe text, and AI structures it into the fields.
> 3. Enter manually — a blank form.
>
> In all three cases, pre-fill and let her edit these fields, matching the existing Recipe structure: title, summary, section, meal_type (breakfast/lunch/dinner/snack/dessert), tags, servings, prep_minutes, cook_minutes, ingredients (each with qty, unit, item), instructions (steps), and nutrition_per_serving (kcal, protein_g, carbs_g, fat_g, fibre_g, sugar_g). When she adds by photo or paste, use AI to also estimate the nutrition per serving so the recipe works with the tracker. Let her keep a photo as the recipe image.
>
> Save her recipes into a new section called "Möhrike's Finds" — its own card on the Our Kitchen page alongside the existing six categories — so the original cookbook stays curated and her additions are clearly hers. Her saved recipes must work everywhere a normal recipe does: browsable, searchable, openable, and loggable from "Add food → Recipes", with macros flowing into her daily totals and rings. Keep the cream/terracotta, handwritten styling, and show a gentle confirmation when a recipe is saved.

Notes: AI-estimated macros on uploads are approximate — let her edit them. The separate "Möhrike's Finds" section keeps your curated six intact; if you'd rather her recipes drop into the existing categories, swap that line for "let her choose any of the existing six sections."

---

## 6. New feature — "Cook for me" (cute meal requests)

> Add a cute "Cook for me" feature for when she doesn't feel like cooking. Entry points: a soft button on the Today page (e.g. "Not in the mood to cook tonight? 💌") and an "Ask Marco to make this ♥" button on every recipe detail page.
>
> When she taps it, open a little request card where she can: pick a recipe from the cookbook OR type a craving in her own words; choose when ("tonight", "this weekend", "whenever you can"); and add a sweet note.
>
> On submit: (a) send an email to Marco (marcovdm2004@gmail.com, editable in settings) with the dish or craving, the timing, and her note — subject like "Möhrike's put in a dinner request ♥"; and (b) save it to a "Cook-for-me" list inside the app that she can see, with a status that moves Requested → Marco's on it → Cooked. Show a warm confirmation when she sends ("Sent to Marco 💛").
>
> Keep it playful and on-brand — cream/terracotta, handwritten accents, a few hearts.

Note: the email is the channel that actually reaches you (she'll be on her own account). Swap it for WhatsApp/SMS if you prefer.

---

## Personal notes (draft — in Marco's voice)

These replace the generic AI notes. Tweak freely, then I'll load them in.

**Existing recipes:**

- **Veggie Potjie** — "You go quiet and happy around a good potjie, so this one's for you, Möhrike. Low and slow, don't rush it — the best evenings with you work the same way."
- **Biltong & Cheese Omelette** — "Your kind of morning. I've watched you pick the biltong out first, Möhrike — no judgement, just love."
- **Stuffed Butternut with Mince** — "You light up over butternut like it's Christmas morning, so I made sure there was a proper one in here for you."
- **Lighter Malva Pudding** — "I give it about four minutes before your sweet tooth finds this page. Have the pudding, Möhrike. Life's short and you deserve it."
- **Lean Beef Stir-Fry** (or wherever beef lives) — "Beef's my department in this kitchen and I take the job seriously. Tell me how you want it, Möhrike."

**Three recipes worth adding (your real stories):**

- **Our Heart-Shaped Burgers** — "Remember this? Our one big cook-together. You made everything from scratch on your own — the dough, the buns, all of it — and we shaped the patties into hearts and had a good bottle of wine outside. They flopped a little, I'll admit it. But I wouldn't swap that night for the best burger in the world. This is us trying again, Möhrike. ♥"
- **Marco's Steak** — "The one thing you actually ask me to cook. So this is mine, made the way you like it. Sit down, pour the wine, let me handle it for once."
- **Möhrike's Mac & Cheese** — "Yours is better than mine and we both know it. I only put this here so you'd roll your eyes, laugh, and then go make your version instead. Which is the whole point."

*Open: confirm the "violet" detail for the burger note, and whether to add a butternut soup recipe (the thing she lights up over) in addition to the stuffed butternut.*

---

## Maintenance reminder

Recipes live in base44's database now (imported), not pulled live from `recipes.json`. So after you edit the JSON (notes, her name, photos), you'll need to **re-import** into base44 — or make the edits directly in the base44 Recipe entity. Changes to the GitHub file won't appear in the app on their own.
