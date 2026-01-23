# NER Annotation Guidelines (German military-political domain)

This document defines the annotation rules for the NER dataset used in this project.
Tagging scheme: **BIO**.

## Tag set

Entity types:
- **PER**: person
- **ORG**: organization
- **LOC**: location
- **UNIT**: military unit / formation
- **WEAPON**: weapon system / weapon model / military equipment (when used as a named designation)

BIO tags:
- `B-XXX` — beginning of entity
- `I-XXX` — inside of entity
- `O` — outside of entities

## General principles

1. **Annotate named mentions** that identify a concrete real-world entity in context.
2. Prefer **maximum informative span**: include the full official name, but avoid extra words that are not part of the name.
3. **Do not create overlapping entities.** If a longer span is clearly a single name, annotate it as one entity.
4. Keep the annotation consistent across the dataset: same surface forms -> same entity type (unless context clearly changes the meaning).

## Span boundaries

### Include
- Full official names and their fixed parts:
  - organizational designators inside the name
  - unit numbers within the unit name
  - model indices in weapon names
- Hyphenated names and multi-token names if they form one designation.

### Exclude
- Leading articles or generic words not part of the official name (unless fixed in the name):
  - usually exclude: `der`, `die`, `das`, `ein`, `eine`
- Generic descriptors around the name:
  - exclude: `der Minister`, `die Stadt`, `das Unternehmen` (keep only the actual name)

## Entity definitions and rules

## PER (Person)
Annotate real persons:
- politicians, military leaders, officials, spokespersons, public figures.
Include:
- first + last name, middle parts if present.
Exclude:
- titles/ranks if they are not fixed to the name (see notes below).

Examples:
- `Bundeskanzler Olaf Scholz` -> `Olaf Scholz` = PER
- `Generalinspekteur Carsten Breuer` -> `Carsten Breuer` = PER

## ORG (Organization)
Annotate organizations, institutions, parties, companies, agencies, media outlets, alliances:
- state bodies, ministries, NGOs, companies, political parties, international organizations.
Include:
- official full name, abbreviations if used as the org name.

Examples:
- `Bundesministerium der Verteidigung` = ORG
- `NATO` = ORG
- `Rheinmetall` = ORG

## LOC (Location)
Annotate geographic entities:
- countries, regions, cities, rivers, seas, airports, bases as geographic places.
Include:
- official place name and fixed parts (e.g., `New York`, `Nordrhein-Westfalen`).

Examples:
- `Deutschland` = LOC
- `Berlin` = LOC
- `Donbass` = LOC

## UNIT (Military unit)
Annotate military units and formations:
- brigades, divisions, battalions, regiments, squadrons, fleets, task forces when used as named units.
Include:
- unit number and unit type if it is part of the designation.

Rules:
- `3. Brigade` -> full span `3. Brigade` = UNIT
- `1. Panzerdivision` -> full span = UNIT
- `Luftlandebrigade 1` -> full span = UNIT
- If a generic word is used without a concrete unit designation, do not tag:
  - `die Brigade` / `ein Bataillon` -> O

Examples:
- `3. Panzerbrigade` = UNIT
- `1. Panzerdivision` = UNIT

## WEAPON (Weapon / equipment)
Annotate named weapon systems and equipment:
- missiles, tanks, aircraft, drones, artillery systems, rifles when referenced by a specific model/designation.

Include:
- model identifiers and alphanumeric indices: `Leopard 2`, `IRIS-T SLM`, `Patriot`, `Taurus KEPD 350`, `Marder`, `Panzerhaubitze 2000`
- family + variant if present.

Exclude:
- generic mentions without a model name:
  - `Panzer`, `Raketen`, `Drohnen` -> O

Examples:
- `Leopard 2` = WEAPON
- `IRIS-T SLM` = WEAPON
- `Patriot-System` -> `Patriot` = WEAPON (optional include `System` only if consistently used as fixed name part)

## Special and borderline cases

### Ranks and titles
- Ranks/titles are **not** entities by themselves.
- If a rank is used as part of a conventional mention pattern, annotate only the person name:
  - `General Markus Müller` -> `Markus Müller` = PER

### Organizations vs Units
- If the mention clearly refers to a **military unit/formation**, tag as UNIT.
- If it refers to an **institution/authority** (ministry, agency, alliance), tag as ORG.

### Locations used as organizations
Sometimes place names are used metonymically (e.g., “Berlin decided…”).
Rule:
- If it clearly stands for the government/institution, prefer ORG only if the organization is explicit.
- Otherwise keep LOC (simple and consistent).

### Abbreviations
- If an abbreviation stands for an organization/unit and is used as its name, tag it:
  - `NATO` = ORG

## BIO consistency checks (practical)
- `I-XXX` must not start an entity without a preceding `B-XXX` (dataset should be validated).
- Multi-token entities should use `B-XXX` for the first token and `I-XXX` for all following tokens.

## Quick examples (token-level)
Example sentence:
`Die 1. Panzerdivision verlegte Leopard 2 nach Berlin.`

- `1. Panzerdivision` -> UNIT
- `Leopard 2` -> WEAPON
- `Berlin` -> LOC
