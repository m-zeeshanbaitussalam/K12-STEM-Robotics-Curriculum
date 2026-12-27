# Master Plan: Sundar STEM & Beast Academy Publication-Grade Curriculum Suite

## 1. Executive Vision & Invariants

This plan establishes a publication-grade, mathematically verified curriculum suite for Pakistan STEM School by transforming the raw 11,204 Sundar STEM Olympiad question archive into publication-standard examination papers and comprehensive marking schemes.

### Core Quality Invariants:
1. **Zero Missing Visuals:** Every problem requiring a figure, 3D shape, chessboard, number grid, or geometric layout must feature an exact, mathematically accurate diagram matching the problem text and solution.
2. **Dual-Document Standard:** Every topic is compiled into two synchronized PDF documents:
   * **Student Examination Paper / Worksheet:** Clean problems, labeled diagrams, structured options or answer blanks, and dedicated workspace.
   * **Teacher Marking Scheme & Pedagogical Guide:** Step-by-step mathematical proofs, intermediate mark allocations, alternative solutions, and official verified answers.
3. **Pakistan STEM School Standard:** Formatted using the established institutional styling:
   * Formal school header (`Pakistan Stem School`)
   * Student bar (`Student Name`, `Roll No`, `Date`)
   * Exam metadata box (`Subject`, `Time Allowed`, `Total Marks`, `Calculators: Prohibited`)
   * MathJax 3 SVG vector mathematical typesetting
   * High-DPI Chromium rendering via Playwright

---

## 2. Curriculum Mapping & Architecture

Sundar STEM's 11 core books directly correspond to the elementary and middle school Mathematical Olympiad / Beast Academy progression:

```
[ SUNDAR STEM & BEAST ACADEMY CURRICULUM TAXONOMY ]
                        │
  ┌─────────────────────┼─────────────────────┐
  ▼                     ▼                     ▼
LEVEL 1 & 2           LEVEL 3 & 4           LEVEL 5 & OLYMPIAD
Basic Practice 1 & 2  Basic Practice 3 & 4  Grade 5 Books 1 to 7
(Counting, Shapes,    (Fractions, Area,     (Equal Area Transform,
Addition/Subtraction) Decimals, Exponents)  3D Geometry, Combinatorics)
```

### Destination Folder Hierarchy:
```
C:\Users\DELL 7420\Desktop\Sundar_STEM_Publication_Suite\
├── Level_1_Basic_Math_Practice_1\
│   ├── Unit_01_Counting\
│   │   ├── Test Papers (Student)\
│   │   │   └── Counting_Topic_Worksheet.pdf
│   │   └── Marking Schemes (Teacher)\
│   │       └── Counting_Marking_Scheme.pdf
│   └── ...
├── Level_5_Grade_5_Book_6\
│   ├── Unit_Equal_Area_Transformation\
│   │   ├── Test Papers (Student)\
│   │   │   └── Equal_Area_Transformation_Worksheet.pdf
│   │   └── Marking Schemes (Teacher)\
│   │       └── Equal_Area_Transformation_Marking_Scheme.pdf
│   └── ...
└── Master Binders\
    ├── Level_1_Complete_Student_Workbook.pdf
    └── Level_1_Complete_Teacher_Solutions_Manual.pdf
```

---

## 3. Mathematical Diagram & Visual Reconstruction Engine

For each problem lacking an original image file, the engine uses problem parameters and solution steps to synthesize high-resolution vector figures:

| Problem Domain | Missing Element in Raw Data | Reconstruction Strategy |
| :--- | :--- | :--- |
| **Equal Area Transformation** | Rectangle/square with midpoints $E, F, G, H$ and auxiliary chords intersecting at $M, N, K$. | Compute exact coordinate intersections of lines $EF, GH, CH, DM, AN$ in Matplotlib; shade quadrilateral $MNKH$ in light blue with bold boundary lines and labeled vertices. |
| **3D Solid Geometry** | Cut cubes, painted faces, solid nets, rectangular prisms. | Render 3D isometric projections with labeled edge lengths, shaded exterior painted faces, and unit cube subdivisions. |
| **Chessboard & Grid Combinatorics** | $6 \times 6$ alternating checkerboard grid with square counting constraints. | Render crisp $6 \times 6$ alternating black and white grid cells with coordinate labels. |
| **Magic Squares & Number Arrays** | Grid with empty circles and expressions in $(a)$. | Construct formatted $3 \times 3$ or $4 \times 4$ node-link grids with known algebraic expressions rendered in MathJax and blank solution circles. |
| **Counting & Elementary Geometry** | "Count the circles" (17 circles), "Count the squares" (15 squares). | Render cleanly grouped, non-overlapping geometric shape clusters corresponding exactly to the solution count. |

---

## 4. Execution Roadmap

```mermaid
flowchart TD
    A[Step 1: Pilot Implementation] --> B[Step 2: Verification of Pilot PDFs]
    B --> C[Step 3: Systematic Pipeline Rollout across all 11 Books]
    C --> D[Step 4: Master Workbook Compilation]
    D --> E[Step 5: Quality Audit & Delivery]
```

### Phase 1: Pilot Implementation & Verification
* Target: **Grade 5 Book 6 (Equal Area Transformation & Perimeter)** + **Basic Math Practice 1 (Shapes & Counting)**.
* Reconstruct all 2D/3D figures, chessboard layouts, and shape groupings.
* Generate both Student Test Papers and Teacher Marking Schemes using Playwright + MathJax 3.
* Verify on disk and present for immediate review.

### Phase 2: Systematic Pipeline Rollout
* Process all 11 Books, 166 Units, and 950 Topics.
* Download and link the 2,552 verified remote image files.
* Synthesize missing diagrams across all units.
* Generate dual PDF sets for each topic.

### Phase 3: Master Binders & Archival Delivery
* Compile merged Master Student Workbooks and Teacher Solutions Manuals for each book level.
* Place in `C:\Users\DELL 7420\Desktop\Sundar_STEM_Publication_Suite\Master Binders\`.
