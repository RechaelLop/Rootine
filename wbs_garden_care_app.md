# Work Breakdown Structure — Garden Care Companion App
**Hackathon:** Hack the Limit | **Build window:** July 2 – July 29, 2026 | **Solo build**

**Locked scope reference:**
- Plant Types: Flowering, Non-flowering, Fruit, Vegetable, Herb
- Location: Indoor, Outdoor
- Requirements: Water, Fertilize, Trim/Prune, Soil Change (potted only), Sunlight Check (indoor only), Harvest (fruit/veg/herb only)
- Stack: FastAPI + SQLite (backend) · React + Vite + Tailwind + Dexie.js (frontend) · Capacitor (Android wrapper) · Capacitor Local Notifications

---

## 1. Project Setup
| # | Task | Output |
|---|---|---|
| 1.1 | Init Git repo, folder structure (`/backend`, `/frontend`) | Repo skeleton |
| 1.2 | FastAPI project scaffold, virtualenv, requirements.txt | Running `/docs` endpoint |
| 1.3 | React + Vite + Tailwind scaffold | Blank app running locally |
| 1.4 | Define final DB schema (Plant, CareRuleTemplate, Task) | Schema doc / SQLModel classes |

## 2. Backend — Core Data & Rules Engine
| # | Task | Output |
|---|---|---|
| 2.1 | Build `Plant`, `CareRuleTemplate`, `Task` models (SQLModel/SQLAlchemy) | ORM models |
| 2.2 | Seed `CareRuleTemplate` defaults (Type × Requirement grid) | Seed script |
| 2.3 | `POST /plants` — create plant + auto-generate its Task set from template + overrides | Endpoint + tests |
| 2.4 | `GET /plants`, `GET /plants/{id}`, `PATCH /plants/{id}`, `DELETE /plants/{id}` | CRUD endpoints |
| 2.5 | `GET /tasks?status=&due_before=` — dashboard feed query | Endpoint |
| 2.6 | `PATCH /tasks/{id}/complete` — mark done, compute & create next occurrence | Endpoint + core logic tested |
| 2.7 | `GET /care-templates`, `PATCH /care-templates/{id}` — editable defaults | Endpoint |
| 2.8 | `POST /plants/import` — CSV bulk import (also used for garden seeding) | Endpoint |
| 2.9 | Manual test pass via Swagger `/docs` — no frontend yet | Verified backend |

## 3. Plant Data Collection
| # | Task | Output |
|---|---|---|
| 3.1 | Compile list of ~40 plant names from garden | Raw list |
| 3.2 | Research per-plant water/fertilize/trim/sunlight/harvest intervals | Filled CSV draft |
| 3.3 | Validate/adjust with parents' real-world input | Final CSV |
| 3.4 | Run CSV through `/plants/import` to seed local + demo DB | Populated database |

## 4. Frontend — Core Screens (online-only first pass)
| # | Task | Output |
|---|---|---|
| 4.1 | App shell, routing, Tailwind theme/base styles | Navigable skeleton |
| 4.2 | Dashboard screen — Today / Overdue task lists, complete-task action | Working screen |
| 4.3 | My Plants screen — list/grid, filter by type & location | Working screen |
| 4.4 | Add/Edit Plant screen — fields + optional interval overrides | Working screen |
| 4.5 | Plant Detail screen — upcoming tasks + completed history | Working screen |
| 4.6 | Wire all screens to live FastAPI endpoints | End-to-end online flow working |
| 4.7 | Core loop smoke test: add plant → task appears → complete → next task generated | Verified UX loop |

## 5. Offline Layer
| # | Task | Output |
|---|---|---|
| 5.1 | Set up Dexie.js schema mirroring backend models | Local IndexedDB store |
| 5.2 | Reads: frontend reads from Dexie as source of truth | Offline-capable UI |
| 5.3 | Writes: write to Dexie immediately, queue sync to FastAPI | Instant UI + queued sync |
| 5.4 | Sync flush on reconnect (last-write-wins, no conflict resolution needed) | Working sync |
| 5.5 | Manual offline test: airplane mode, add/complete tasks, reconnect, verify sync | Verified offline flow |

## 6. Mobile Packaging & Notifications
| # | Task | Output |
|---|---|---|
| 6.1 | Add Capacitor to frontend project, configure Android target | Capacitor config |
| 6.2 | Build & install APK on physical Android device | Installed test app |
| 6.3 | Integrate Capacitor Local Notifications, schedule on task due-dates | Working local reminders |
| 6.4 | Test notification firing while app closed / offline | Verified reminders |

## 7. Polish & QA
| # | Task | Output |
|---|---|---|
| 7.1 | Empty states (no plants yet, all tasks done, etc.) | Handled edge cases |
| 7.2 | Icons, spacing, category color-coding, loading states | Visual polish pass |
| 7.3 | Full regression test with real seeded 40-plant data on device | Bug list |
| 7.4 | Bug fixes from 7.3 | Stable build |

## 8. Submission Package
| # | Task | Output |
|---|---|---|
| 8.1 | Write Problem Statement, Solution Overview, Key Features, Tech Used, Target Users | Project Description doc |
| 8.2 | Record demo video/screenshots (real garden data, offline demo included) | Project Files |
| 8.3 | Push final code to public GitHub repo, write README | Project Link |
| 8.4 | Final review against judging criteria, submit | Submitted entry |

---

## Suggested Timeline Mapping

| Week | Dates | WBS Sections |
|---|---|---|
| 1 | Jul 2 – Jul 8 | 1, 2, (start 3) |
| 2 | Jul 9 – Jul 15 | 3, 4 |
| 3 | Jul 16 – Jul 22 | 5, 6 |
| 4 | Jul 23 – Jul 29 | 7, 8 (submit early if possible) |

**Note:** Section 3 (plant data collection) can run in parallel with Section 2 (backend build) — I can help compile the researched CSV once you share the plant names, so it doesn't block your Week 1 backend work.
