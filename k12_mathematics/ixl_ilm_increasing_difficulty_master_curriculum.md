# IXL & ILM INCREASING-DIFFICULTY MATHEMATICS PLATFORM CURRICULUM
## Exhaustive Multi-Tier Question Generation Engine & Dynamic Mastery Progression (KG to Grade 12)

---

## 1. The 4-Tier Adaptive Difficulty Architecture (SmartScore Engine)

On platforms like **IXL.com** and **ILM**, a skill is never a static quiz. It is a **continuous, dynamic learning pathway** governed by a SmartScore (0–100). The platform algorithmically elevates the cognitive depth of questions as the student's SmartScore rises, and scales down to reinforce foundational concepts when errors occur.

```mermaid
flowchart TD
    subgraph ScoreProgression["SmartScore Adaptive Progression Matrix"]
        L1["Level 1: Foundations & Direct Visuals (Score: 0 - 40)
        - Visual scaffolding & direct counting
        - Single-step operations with small whole numbers
        - Direct formula lookup / 1-to-1 matching"]
        
        L2["Level 2: Standard Procedural Fluency (Score: 41 - 70)
        - Multi-digit numbers, negative signs, standard algorithms
        - Two-step procedural execution without scaffolding
        - Direct algebraic equation solving"]
        
        L3["Level 3: Multi-Step & Contextual Modeling (Score: 71 - 89)
        - Complex real-world word problems
        - Multi-variable constraints & unit conversions
        - Reverse problem solving (finding inputs from outputs)"]
        
        L4["Level 4: The Challenge Zone (Score: 90 - 100)
        - Non-standard variables & multi-concept synthesis
        - Edge cases, parameter variations & Olympiad-lite
        - Formal proof verification & counter-example detection"]
        
        L1 -->|Score >= 41| L2
        L2 -->|Score >= 71| L3
        L3 -->|Score >= 90| L4
        
        L4 -.->|Incorrect Answer| L3
        L3 -.->|Incorrect Answer| L2
        L2 -.->|Incorrect Answer| L1
    end
```

---

## 2. Grade-by-Grade 4-Tier Difficulty Progression Catalog

Below is the concrete, question-by-question implementation of the 4-tier increasing difficulty engine across every grade from Kindergarten to Grade 12.

---

### KINDERGARTEN (KG): 4-Tier Difficulty Progressions

#### Cluster KG.1: Counting & Number Sense (Numbers to 20)
*   **Level 1 (Foundations: Score 0–40)**:
    *   *Prompt*: "Count the teddy bears in the straight line: 🧸 🧸 🧸 🧸"
    *   *Options*: `[3, 4, 5]` | *Correct*: `4`
    *   *Scaffolding*: Items are arranged in a horizontal row; numbers are under 5.
*   **Level 2 (Fluency: Score 41–70)**:
    *   *Prompt*: "How many dots are on the double ten-frame? (1 full ten-frame of 10 plus 3 dots on the second frame)"
    *   *Input*: `[Numeric Keypad]` | *Correct*: `13`
    *   *Cognitive Jump*: Transition from single perceptual counting to base-ten grouping ($10 + 3 = 13$).
*   **Level 3 (Multi-Step Modeling: Score 71–89)**:
    *   *Prompt*: "Liam has 6 blocks. He needs 10 blocks to build a castle. How many more blocks does he need? $$6 + \\square = 10$$"
    *   *Input*: `[Numeric Keypad]` | *Correct*: `4`
    *   *Cognitive Jump*: Missing addend word problem requiring complement of 10.
*   **Level 4 (Challenge Zone: Score 90–100)**:
    *   *Prompt*: "Start at 14 and count backward by ones. What are the next 3 numbers?"
    *   *Options*: `[15, 16, 17]`, `[13, 12, 11]`, `[12, 10, 8]` | *Correct*: `[13, 12, 11]`
    *   *Cognitive Jump*: Reversing sequence order across the teen threshold without visual aids.

#### Cluster KG.2: Addition & Subtraction Foundations (within 10)
*   **Level 1 (Foundations: Score 0–40)**:
    *   *Prompt*: "2 red apples and 1 green apple. How many apples altogether? $$2 + 1 = \\square$$"
    *   *Options*: `[2, 3, 4]` | *Correct*: `3`
*   **Level 2 (Fluency: Score 41–70)**:
    *   *Prompt*: "Solve: $$5 + 3 = \\square$$" (No pictures provided).
    *   *Input*: `[Numeric Keypad]` | *Correct*: `8`
*   **Level 3 (Multi-Step Modeling: Score 71–89)**:
    *   *Prompt*: "There were 9 frogs on a log. 4 jumped into the water. Then 2 more jumped in. How many frogs are still on the log?"
    *   *Input*: `[Numeric Keypad]` | *Correct*: `3`
    *   *Cognitive Jump*: Two-step sequential subtraction ($9 - 4 - 2 = 3$).
*   **Level 4 (Challenge Zone: Score 90–100)**:
    *   *Prompt*: "Which two numbers can be added together to make 8? [Select ALL that apply]"
    *   *Options*: `[A. 4 + 4]`, `[B. 5 + 3]`, `[C. 6 + 1]`, `[D. 7 + 1]` | *Correct*: `A, B, D`
    *   *Cognitive Jump*: Multi-solution combinatorial decomposition.

---

### GRADE 1: 4-Tier Difficulty Progressions

#### Cluster G1.1: Two-Digit Place Value & Number Comparison (to 120)
*   **Level 1 (Foundations: Score 0–40)**:
    *   *Prompt*: "What number is shown by 3 tens rods and 4 ones cubes?"
    *   *Options*: `[34, 43, 7]` | *Correct*: `34`
*   **Level 2 (Fluency: Score 41–70)**:
    *   *Prompt*: "Compare using $>$, $<$, or $=$: $$68 \\;\\bigcirc\\; 86$$"
    *   *Options*: `[>]`, `[<]`, `[=]` | *Correct*: `<`
*   **Level 3 (Multi-Step Modeling: Score 71–89)**:
    *   *Prompt*: "I am a 2-digit number. I have 7 tens. My ones digit is 3 less than my tens digit. What number am I?"
    *   *Input*: `[Numeric Keypad]` | *Correct*: `74`
    *   *Cognitive Jump*: Deductive logic combining place-value constraints.
*   **Level 4 (Challenge Zone: Score 90–100)**:
    *   *Prompt*: "What number is 10 less than the number that is 1 more than 49?"
    *   *Input*: `[Numeric Keypad]` | *Correct*: `40`
    *   *Cognitive Jump*: Compound bidirectional mental math ($49 + 1 = 50 \implies 50 - 10 = 40$).

#### Cluster G1.2: Addition Strategies Within 20
*   **Level 1 (Foundations: Score 0–40)**:
    *   *Prompt*: "Use doubles to add: $$7 + 7 = \\square$$"
    *   *Input*: `[Numeric Keypad]` | *Correct*: `14`
*   **Level 2 (Fluency: Score 41–70)**:
    *   *Prompt*: "Add using near doubles: $$7 + 8 = \\square$$ (Think: $7 + 7 + 1$)"
    *   *Input*: `[Numeric Keypad]` | *Correct*: `15`
*   **Level 3 (Multi-Step Modeling: Score 71–89)**:
    *   *Prompt*: "Fill in the missing addend: $$6 + \\square + 4 = 17$$"
    *   *Input*: `[Numeric Keypad]` | *Correct*: `7`
    *   *Cognitive Jump*: Reordering associative partners to make 10: $(6 + 4) + \square = 10 + \square = 17$.
*   **Level 4 (Challenge Zone: Score 90–100)**:
    *   *Prompt*: "Which equation is TRUE? [A. $7 + 5 = 6 + 6$] [B. $8 + 4 = 7 + 6$] [C. $9 + 3 = 8 + 5$]"
    *   *Options*: `[A, B, C]` | *Correct*: `A` ($12 = 12$)
    *   *Cognitive Jump*: Relational equality across two compound operational expressions.

---

### GRADE 2: 4-Tier Difficulty Progressions

#### Cluster G2.1: Multi-Digit Addition & Subtraction (within 1,000)
*   **Level 1 (Foundations: Score 0–40)**:
    *   *Prompt*: "Add without regrouping: $$43 + 25 = \\square$$"
    *   *Input*: `[Numeric Keypad]` | *Correct*: `68`
*   **Level 2 (Fluency: Score 41–70)**:
    *   *Prompt*: "Add with regrouping: $$58 + 27 = \\square$$"
    *   *Input*: `[Numeric Keypad]` | *Correct*: `85`
*   **Level 3 (Multi-Step Modeling: Score 71–89)**:
    *   *Prompt*: "A school library had 450 books. On Monday, students checked out 65 books. On Tuesday, students returned 20 books. How many books are in the library now?"
    *   *Input*: `[Numeric Keypad]` | *Correct*: `405`
    *   *Cognitive Jump*: Multi-operation context ($450 - 65 + 20 = 405$).
*   **Level 4 (Challenge Zone: Score 90–100)**:
    *   *Prompt*: "Subtract across zeros: $$600 - 274 = \\square$$"
    *   *Input*: `[Numeric Keypad]` | *Correct*: `326`
    *   *Cognitive Jump*: Double decomposition across hundreds and tens places.

---

### GRADE 3: 4-Tier Difficulty Progressions

#### Cluster G3.1: Multiplication & Fact Fluency (0 to 10)
*   **Level 1 (Foundations: Score 0–40)**:
    *   *Prompt*: "An array has 4 rows with 5 dots in each row. How many dots in all? $$4 \\times 5 = \\square$$"
    *   *Input*: `[Numeric Keypad]` | *Correct*: `20`
*   **Level 2 (Fluency: Score 41–70)**:
    *   *Prompt*: "Evaluate: $$8 \\times 7 = \\square$$"
    *   *Input*: `[Numeric Keypad]` | *Correct*: `56`
*   **Level 3 (Multi-Step Modeling: Score 71–89)**:
    *   *Prompt*: "A baker puts 6 muffins in a box. She packs 8 boxes. Then she sells 15 muffins individually. How many muffins did she bake in all?"
    *   *Input*: `[Numeric Keypad]` | *Correct*: `48` (Wait: total baked is $6 \times 8 = 48$).
*   **Level 4 (Challenge Zone: Score 90–100)**:
    *   *Prompt*: "Use the distributive property to find the missing number: $$7 \\times 14 = (7 \\times 10) + (7 \\times \\square) = 70 + \\square = \\square$$"
    *   *Input*: `[Three-field entry]` | *Correct*: `4, 28, 98`
    *   *Cognitive Jump*: Mental decomposition of two-digit factors using $a(b+c) = ab + ac$.

#### Cluster G3.2: Fractions on the Number Line & Equivalency
*   **Level 1 (Foundations: Score 0–40)**:
    *   *Prompt*: "What unit fraction is shown at the first mark between 0 and 1 divided into 4 equal segments?"
    *   *Options*: `[1/2, 1/3, 1/4]` | *Correct*: `1/4`
*   **Level 2 (Fluency: Score 41–70)**:
    *   *Prompt*: "Find the missing numerator: $$\\frac{2}{3} = \\frac{\\square}{12}$$"
    *   *Input*: `[Numeric Keypad]` | *Correct*: `8`
*   **Level 3 (Multi-Step Modeling: Score 71–89)**:
    *   *Prompt*: "Compare using $>$, $<$, or $=$: $$\\frac{3}{5} \\;\\bigcirc\\; \\frac{3}{8}$$"
    *   *Options*: `[>]`, `[<]`, `[=]` | *Correct*: `>`
    *   *Remediation*: Same numerator reasoning: fifths are larger than eighths.
*   **Level 4 (Challenge Zone: Score 90–100)**:
    *   *Prompt*: "Place the fractions in order from least to greatest: $$\\frac{1}{4}, \\frac{5}{6}, \\frac{1}{2}, \\frac{2}{3}$$"
    *   *Options*: `[1/4, 1/2, 2/3, 5/6]`, `[5/6, 2/3, 1/2, 1/4]`, `[1/4, 2/3, 1/2, 5/6]` | *Correct*: `[1/4, 1/2, 2/3, 5/6]`
    *   *Cognitive Jump*: Multi-fraction benchmarking against $0, \frac{1}{2},$ and $1$.

---

### GRADE 4: 4-Tier Difficulty Progressions

#### Cluster G4.1: Multi-Digit Multiplication & Division
*   **Level 1 (Foundations: Score 0–40)**:
    *   *Prompt*: "Multiply: $$30 \\times 40 = \\square$$"
    *   *Input*: `[Numeric Keypad]` | *Correct*: `1200`
*   **Level 2 (Fluency: Score 41–70)**:
    *   *Prompt*: "Multiply: $$43 \\times 28 = \\square$$"
    *   *Input*: `[Numeric Keypad]` | *Correct*: `1204`
*   **Level 3 (Multi-Step Modeling: Score 71–89)**:
    *   *Prompt*: "A warehouse has 348 boxes. Each shelf holds 8 boxes. How many full shelves can be filled, and how many boxes are left over?"
    *   *Input*: `[Two-field Entry: Full shelves, Remainder]` | *Correct*: `43, 4`
    *   *Cognitive Jump*: Interpreting whole-number quotients and remainders in physical packaging.
*   **Level 4 (Challenge Zone: Score 90–100)**:
    *   *Prompt*: "Find the missing digits: $$\\begin{array}{r@{\quad}l} & 5 \\,\\square \\\\ \\times & \\square\\, 4 \\\\ \\hline & 2,\\square 8 4 \\end{array}$$"
    *   *Cognitive Jump*: Cryptarithmetic algebraic deduction of partial product interactions.

---

### GRADE 5: 4-Tier Difficulty Progressions

#### Cluster G5.1: Fraction Arithmetic (Unlike Denominators)
*   **Level 1 (Foundations: Score 0–40)**:
    *   *Prompt*: "Find the Least Common Denominator (LCD) for $$\\frac{1}{4}$$ and $$\\frac{5}{6}$$:"
    *   *Options*: `[10, 12, 24]` | *Correct*: `12`
*   **Level 2 (Fluency: Score 41–70)**:
    *   *Prompt*: "Solve in simplest form: $$\\frac{5}{6} - \\frac{1}{4} = \\square$$"
    *   *Input*: `[Fraction Keypad]` | *Correct*: `7/12`
*   **Level 3 (Multi-Step Modeling: Score 71–89)**:
    *   *Prompt*: "Maya used $2\\frac{1}{3}$ cups of flour for cookies and $1\\frac{3}{4}$ cups of flour for bread. If she started with a 5-cup bag of flour, how much flour is left?"
    *   *Input*: `[Mixed Number Entry]` | *Correct*: `11/12` cup
    *   *Cognitive Jump*: $5 - (2\frac{1}{3} + 1\frac{3}{4}) = 5 - 4\frac{1}{12} = \frac{11}{12}$.
*   **Level 4 (Challenge Zone: Score 90–100)**:
    *   *Prompt*: "Evaluate: $$\\left(3\\frac{1}{2} - 1\\frac{2}{3}\\right) \\times \\left(\\frac{4}{5} + \\frac{1}{2}\\right) = \\square$$ in lowest terms."
    *   *Input*: `[Mixed Number / Fraction]` | *Correct*: `2 23/60` or `143/60`
    *   *Cognitive Jump*: Multi-operation order-of-operations with unlike fractions.

---

### GRADE 6: 4-Tier Difficulty Progressions

#### Cluster G6.1: One-Step Equations & Inequalities
*   **Level 1 (Foundations: Score 0–40)**:
    *   *Prompt*: "Solve: $$x + 8 = 15$$"
    *   *Input*: `[Numeric Keypad]` | *Correct*: `7`
*   **Level 2 (Fluency: Score 41–70)**:
    *   *Prompt*: "Solve: $$\\frac{3}{4}x = 18$$"
    *   *Input*: `[Numeric Keypad]` | *Correct*: `24`
*   **Level 3 (Multi-Step Modeling: Score 71–89)**:
    *   *Prompt*: "A fitness membership charges a one-time enrollment fee of $\\$35$ plus $\\$20$ per month. Leo paid a total of $\\$175$. Write and solve an equation for the number of months $m$."
    *   *Input*: `[Numeric Keypad]` | *Correct*: `7` ($35 + 20m = 175 \implies m = 7$).
*   **Level 4 (Challenge Zone: Score 90–100)**:
    *   *Prompt*: "Graph the solution set on a number line for: $$-2x \\le 14$$"
    *   *Interaction*: Select direction and boundary dot type.
    *   *Correct*: Solid circle at $-7$, arrow pointing right ($x \ge -7$).
    *   *Cognitive Jump*: Reversing the inequality symbol when dividing by a negative coefficient.

---

### GRADE 7: 4-Tier Difficulty Progressions

#### Cluster G7.1: Proportions & Multi-Step Percents
*   **Level 1 (Foundations: Score 0–40)**:
    *   *Prompt*: "Find the unit price: 6 shirts for $\\$72$. Cost per shirt = $\\$\\square$."
    *   *Input*: `[Numeric Keypad]` | *Correct*: `12`
*   **Level 2 (Fluency: Score 41–70)**:
    *   *Prompt*: "A $\\$80$ jacket is discounted by 25%. What is the sale price?"
    *   *Input*: `[Numeric Keypad]` | *Correct*: `60`
*   **Level 3 (Multi-Step Modeling: Score 71–89)**:
    *   *Prompt*: "A store buys a camera for $\\$200$, marks it up by 40%, and then offers a 20% holiday discount. Sales tax is 8%. What is the customer's final price?"
    *   *Input*: `[Numeric Keypad]` | *Correct*: `241.92`
    *   *Steps*: Markup: $200 \times 1.40 = 280$. Discount: $280 \times 0.80 = 224$. Tax: $224 \times 1.08 = \$241.92$.
*   **Level 4 (Challenge Zone: Score 90–100)**:
    *   *Prompt*: "An item is marked down by $x\\%$. By what percent must the new price be increased to return to the original price if $x = 20\\%$?"
    *   *Input*: `[Numeric Keypad]` | *Correct*: `25`
    *   *Cognitive Jump*: Asymmetric percent change: $0.80P \times (1 + r) = P \implies r = \frac{1}{0.80} - 1 = 0.25 = 25\%$.

---

### GRADE 8: 4-Tier Difficulty Progressions

#### Cluster G8.1: Linear Functions & Slope
*   **Level 1 (Foundations: Score 0–40)**:
    *   *Prompt*: "What is the slope of the line $$y = 4x - 7$$?"
    *   *Options*: `[4, -7, 1/4]` | *Correct*: `4`
*   **Level 2 (Fluency: Score 41–70)**:
    *   *Prompt*: "Find the slope ($m$) of the line passing through $(-2, 5)$ and $(4, -7)$:"
    *   *Input*: `[Numeric Keypad]` | *Correct*: `-2`
*   **Level 3 (Multi-Step Modeling: Score 71–89)**:
    *   *Prompt*: "Write the equation in slope-intercept form ($y = mx + b$) for the line passing through $(3, 5)$ with slope $m = -2$."
    *   *Input*: `[Equation Entry]` | *Correct*: `y = -2x + 11`
*   **Level 4 (Challenge Zone: Score 90–100)**:
    *   *Prompt*: "Line $L_1$ passes through $(1, 4)$ and $(5, 12)$. Line $L_2$ is perpendicular to $L_1$ and passes through $(6, -1)$. At what coordinate point do $L_1$ and $L_2$ intersect?"
    *   *Input*: `[Coordinate Entry]` | *Correct*: `(2, 6)`
    *   *Cognitive Jump*: Synthesizing negative reciprocal slopes ($m_2 = -\frac{1}{2}$) and simultaneous 2-variable systems.

---

### GRADE 9 (ALGEBRA 1): 4-Tier Difficulty Progressions

#### Cluster G9.1: Quadratic Equations & Functions
*   **Level 1 (Foundations: Score 0–40)**:
    *   *Prompt*: "Find the roots of $$(x - 4)(x + 7) = 0$$ using the Zero Product Property:"
    *   *Options*: `[x = 4, -7]`, `[x = -4, 7]`, `[x = 4, 7]` | *Correct*: `x = 4, -7`
*   **Level 2 (Fluency: Score 41–70)**:
    *   *Prompt*: "Solve by factoring: $$x^2 - 5x - 24 = 0$$"
    *   *Input*: `[Two-field Entry]` | *Correct*: `8, -3`
*   **Level 3 (Multi-Step Modeling: Score 71–89)**:
    *   *Prompt*: "A rocket is launched with height function $$h(t) = -16t^2 + 96t + 112$$. How many seconds until it hits the ground ($h(t) = 0$)?"
    *   *Input*: `[Numeric Keypad]` | *Correct*: `7` (Factoring: $-16(t - 7)(t + 1) = 0 \implies t = 7$).
*   **Level 4 (Challenge Zone: Score 90–100)**:
    *   *Prompt*: "For what values of $k$ does the quadratic equation $$3x^2 - kx + 12 = 0$$ have exactly ONE unique real solution?"
    *   *Input*: `[Two-field Entry: Positive k, Negative k]` | *Correct*: `12, -12`
    *   *Cognitive Jump*: Discriminant condition for repeated roots: $b^2 - 4ac = 0 \implies k^2 - 4(3)(12) = 0 \implies k^2 = 144 \implies k = \pm 12$.

---

### GRADE 10 (GEOMETRY): 4-Tier Difficulty Progressions

#### Cluster G10.1: Right-Triangle Trigonometry & 2D Vectors
*   **Level 1 (Foundations: Score 0–40)**:
    *   *Prompt*: "In a right triangle with opposite side 3 and hypotenuse 5, find $$\\sin\\theta$$:"
    *   *Options*: `[3/5, 4/5, 3/4]` | *Correct*: `3/5`
*   **Level 2 (Fluency: Score 41–70)**:
    *   *Prompt*: "A 20-foot ladder leans against a building making a $65^\\circ$ angle with the ground. How high up the building does the ladder reach? ($h = 20\\sin 65^\\circ$)"
    *   *Input*: `[Numeric Keypad]` | *Correct*: `18.1` ft
*   **Level 3 (Multi-Step Modeling: Score 71–89)**:
    *   *Prompt*: "A force vector has magnitude $100\\text{ N}$ directed at $30^\\circ$ above the positive $x$-axis. A second force vector has magnitude $50\\text{ N}$ directed along the positive $y$-axis ($90^\\circ$). Find the total resultant vertical component $$R_y$$:"
    *   *Input*: `[Numeric Keypad]` | *Correct*: `100` N ($100\sin 30^\circ + 50 = 50 + 50 = 100\text{ N}$).
*   **Level 4 (Challenge Zone: Score 90–100)**:
    *   *Prompt*: "In non-right $\\triangle ABC$, side $a = 7$, side $b = 10$, and side $c = 13$. Find the exact measure of $\\angle C$ using the Law of Cosines:"
    *   *Input*: `[Numeric Keypad]` | *Correct*: `94.9` or $\arccos(-0.0857)$
    *   *Cognitive Jump*: Deriving obtuse angle measures from $c^2 = a^2 + b^2 - 2ab\cos C$.

---

### GRADE 11 (PRE-CALCULUS): 4-Tier Difficulty Progressions

#### Cluster G11.1: Logarithms & Exponential Equations
*   **Level 1 (Foundations: Score 0–40)**:
    *   *Prompt*: "Convert to logarithmic form: $$2^6 = 64$$"
    *   *Options*: `[\log_2(64) = 6]`, `[\log_6(64) = 2]`, `[\log_{64}(2) = 6]` | *Correct*: `\log_2(64) = 6`
*   **Level 2 (Fluency: Score 41–70)**:
    *   *Prompt*: "Evaluate: $$\\log_3(81) - \\log_5(125) = \\square$$"
    *   *Input*: `[Numeric Keypad]` | *Correct*: `1` ($4 - 3 = 1$).
*   **Level 3 (Multi-Step Modeling: Score 71–89)**:
    *   *Prompt*: "Solve for $t$: $$500 e^{0.04t} = 1500$$. Round to two decimal places."
    *   *Input*: `[Numeric Keypad]` | *Correct*: `27.47` ($t = \frac{\ln(3)}{0.04} \approx 27.47$).
*   **Level 4 (Challenge Zone: Score 90–100)**:
    *   *Prompt*: "Solve for $x$: $$\\log_2(x) + \\log_2(x - 6) = 4$$. State the valid real solution."
    *   *Input*: `[Numeric Keypad]` | *Correct*: `8`
    *   *Cognitive Jump*: $x(x - 6) = 2^4 = 16 \implies x^2 - 6x - 16 = 0 \implies (x - 8)(x + 2) = 0$. Discard extraneous root $x = -2$ since $\log_2(-2)$ is undefined.

---

### GRADE 12 (CALCULUS & ADVANCED): 4-Tier Difficulty Progressions

#### Cluster G12.1: Differential Calculus & Derivative Rules
*   **Level 1 (Foundations: Score 0–40)**:
    *   *Prompt*: "Differentiate using the Power Rule: $$\\frac{d}{dx}[4x^3 - 5x + 9]$$"
    *   *Options*: `[12x^2 - 5]`, `[12x^3 - 5]`, `[7x^2 - 5]` | *Correct*: `12x^2 - 5`
*   **Level 2 (Fluency: Score 41–70)**:
    *   *Prompt*: "Find $f'(x)$ using the Product and Chain Rules: $$f(x) = x^2 \\cos(3x)$$"
    *   *Equation Entry*: `2x cos(3x) - 3x^2 sin(3x)`
*   **Level 3 (Multi-Step Modeling: Score 71–89)**:
    *   *Prompt*: "Find the equation of the tangent line to the curve $$x^2 + y^2 = 25$$ at point $$(3, 4)$$. Write in slope-intercept form:"
    *   *Input*: `[Equation Entry]` | *Correct*: `y = -0.75x + 6.25` or `y = -(3/4)x + 25/4`
    *   *Cognitive Jump*: Implicit differentiation: $2x + 2y y' = 0 \implies y' = -\frac{x}{y} = -\frac{3}{4}$. Tangent: $y - 4 = -\frac{3}{4}(x - 3)$.
*   **Level 4 (Challenge Zone: Score 90–100)**:
    *   *Prompt*: "A conical water tank with vertex pointing down has radius $4\\text{ m}$ and depth $8\\text{ m}$. Water is pumped in at a constant rate of $2\\text{ m}^3\\text{/min}$. At what rate is the water level $h$ rising when the water is $3\\text{ m}$ deep? ($V = \\frac{1}{3}\\pi r^2 h$)"
    *   *Input*: `[Radical/Fractional Entry]` | *Correct*: `8 / (9\pi)` or `0.283 m/min`
    *   *Cognitive Jump*: Similar triangles geometric constraint ($r = \frac{h}{2} \implies V = \frac{\pi}{12}h^3$), related rates time differentiation: $\frac{dV}{dt} = \frac{\pi}{4}h^2 \frac{dh}{dt} \implies 2 = \frac{\pi}{4}(9)\frac{dh}{dt} \implies \frac{dh}{dt} = \frac{8}{9\pi}$.

#### Cluster G12.2: Integral Calculus & Accumulation
*   **Level 1 (Foundations: Score 0–40)**:
    *   *Prompt*: "Find the general antiderivative: $$\\int (6x^2 - 4) dx = \\square + C$$"
    *   *Options*: `[2x^3 - 4x]`, `[3x^3 - 4x]`, `[12x - 4]` | *Correct*: `2x^3 - 4x`
*   **Level 2 (Fluency: Score 41–70)**:
    *   *Prompt*: "Evaluate the definite integral using FTC: $$\\int_1^3 (3x^2 - 2x) dx = \\square$$"
    *   *Input*: `[Numeric Keypad]` | *Correct*: `18` ($[x^3 - x^2]_1^3 = (27 - 9) - (1 - 1) = 18$).
*   **Level 3 (Multi-Step Modeling: Score 71–89)**:
    *   *Prompt*: "Find the total bounded area between the curves $$y = 2x - x^2$$ and $$y = x^2$$:"
    *   *Input*: `[Fraction Keypad]` | *Correct*: `1/3`
    *   *Cognitive Jump*: Intersections: $2x - x^2 = x^2 \implies 2x(1 - x) = 0 \implies x = 0, 1$. Integral: $\int_0^1 (2x - 2x^2)dx = [x^2 - \frac{2}{3}x^3]_0^1 = 1 - \frac{2}{3} = \frac{1}{3}$.
*   **Level 4 (Challenge Zone: Score 90–100)**:
    *   *Prompt*: "The region bounded by $$y = e^{-x}$$, $y = 0$, $x = 0$, and $x = \\ln(2)$ is revolved around the $x$-axis. Find the exact volume of the resulting solid of revolution using the disk method:"
    *   *Input*: `[Fractional / Pi Entry]` | *Correct*: `3\pi / 8`
    *   *Cognitive Jump*: $V = \pi \int_0^{\ln 2} (e^{-x})^2 dx = \pi \int_0^{\ln 2} e^{-2x} dx = \pi [-\frac{1}{2}e^{-2x}]_0^{\ln 2} = \pi (-\frac{1}{8} - (-\frac{1}{2})) = \frac{3\pi}{8}$.

---
*End of Exhaustive Increasing Difficulty Platform Engine.*
