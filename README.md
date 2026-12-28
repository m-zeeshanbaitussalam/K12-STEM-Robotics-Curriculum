# K12-STEM-Robotics-Curriculum

<p align="center"><img src="assets/social_preview.png" alt="K12-STEM-Robotics-Curriculum banner" width="100%" /></p>

[![CI](https://github.com/m-zeeshanbaitussalam/K12-STEM-Robotics-Curriculum/actions/workflows/ci.yml/badge.svg)](https://github.com/m-zeeshanbaitussalam/K12-STEM-Robotics-Curriculum/actions/workflows/ci.yml)
[![Live Study Guide](https://img.shields.io/badge/Live%20Guide-GitHub%20Pages-0ea5e9)](https://m-zeeshanbaitussalam.github.io/K12-STEM-Robotics-Curriculum/)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

**Comprehensive K–12 Mathematics, AoPS Prealgebra, Olympiad STEM & Robotics Curriculum Frameworks** — authored across 5+ years of STEM teaching leadership, plus an **interactive STEM Level 2 Robotics Study Guide, Quick Cram Sheet & printable PDFs** hosted on GitHub Pages.

### Live Study Guides
- **[STEM Level 2 Robotics Study Guide](https://m-zeeshanbaitussalam.github.io/K12-STEM-Robotics-Curriculum/)**
- **[Quick Cram Sheet](https://m-zeeshanbaitussalam.github.io/K12-STEM-Robotics-Curriculum/cram_sheet.html)**
- **Printable PDFs:** `docs/STEM_Level2_Robotics_Easy_Study_Guide.pdf` · `docs/STEM_Level2_Robotics_Quick_Cram_Sheet.pdf`

## Curated Curriculum Index (`12` Original Frameworks)
### K–12 Mathematics & Olympiad (`k12_mathematics/` — 7 Docs)
- `k12_mathematics_curriculum_master_framework.md` — full K–12 math framework
- `ixl_ilm_exhaustive_k12_skill_directory.md` — exhaustive K–12 skill progression directory
- `ixl_ilm_increasing_difficulty_master_curriculum.md` — tiered difficulty ladder
- `AoPS_Prealgebra_Full_Curriculum_Master_Index.md` & `aops_prealgebra_master_steam_curriculum_v3.md`
- `sundar_stem_curriculum_plan.md` & `senior_stem_teacher_curriculum_review.md`

### Robotics & Engineering Labs (`robotics_and_olympiad/` — 5 Docs)
- `Zero_to_Autonomous_Robotics_Syllabus.md`
- `National_Championship_Curriculum.md` & `Day_by_Day_Schedule.md`
- `Professional_Robotics_Syllabus.md`
- `master_robotics_lab_blueprint.md`

*(Original frameworks only — zero copyrighted past papers, zero student PII, zero fee sheets.)*

## Local Preview & Rebuilding Study Guides
```bash
# Serve the interactive portal locally
python -m http.server -d docs 8000

# Rebuild generated HTML study guide from Python source
python scripts/build_robotics_guide.py

# Run hygiene checks
python -m unittest discover -s tests -v
```

## Author & License
Authored by **Muhammad Zeeshan** ([GitHub](https://github.com/m-zeeshanbaitussalam)) · [MIT License](LICENSE)
