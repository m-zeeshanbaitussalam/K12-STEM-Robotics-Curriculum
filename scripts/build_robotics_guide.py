"""Build a pure concept-first STEM Level 2 Robotics Study Guide and Quick Formula Sheet.

Teaches every topic from complete scratch up to mastery level using analogies,
custom diagrams, and fresh worked practice examples—without mentioning question
numbers or giving direct exam answers.
"""

import re
import subprocess
from pathlib import Path
import fitz

CHROME_PATH = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
OUT_DIR = Path(r"x:\Robotics_STEM_Level2_Study_Guide")
ASSETS_DIR = OUT_DIR / ".assets"

CSS = """
@page {
  size: A4;
  margin: 12mm 13mm 13mm 13mm;
  @bottom-right {
    content: "Page " counter(page) " of " counter(pages);
    font-family: 'Segoe UI', Arial, sans-serif;
    font-size: 9px;
    color: #64748b;
  }
}
* { box-sizing: border-box; }
body {
  font-family: 'Segoe UI', 'Calibri', Arial, sans-serif;
  font-size: 10.0pt;
  line-height: 1.46;
  color: #1e293b;
  margin: 0;
  padding: 0;
}
.hero {
  border: 2px solid #0f766e;
  background: linear-gradient(135deg, #f0fdfa 0%, #ecfeff 100%);
  border-radius: 10px;
  padding: 13px 18px;
  margin-bottom: 12px;
}
.hero h1 {
  margin: 0 0 4px 0;
  font-size: 19px;
  color: #0f3f3c;
}
.hero .sub {
  font-size: 10.8pt;
  color: #0f766e;
  font-weight: 600;
}
.hero .meta {
  margin-top: 5px;
  font-size: 9.2pt;
  color: #334155;
}
h2.mod {
  background: #0f3f3c;
  color: #ffffff;
  padding: 6px 13px;
  border-radius: 6px;
  font-size: 13pt;
  margin: 13px 0 8px 0;
  page-break-after: avoid;
}
h3 {
  color: #0f766e;
  border-bottom: 2px solid #99f6e4;
  padding-bottom: 2px;
  margin: 11px 0 6px 0;
  font-size: 11.1pt;
  page-break-after: avoid;
}
h4 {
  margin: 9px 0 5px 0;
  font-size: 10.3pt;
  color: #0f172a;
  page-break-after: avoid;
}
p { margin: 4px 0 6px 0; }
ul, ol { margin: 3px 0 7px 0; padding-left: 19px; }
li { margin-bottom: 3px; }
code {
  font-family: 'Consolas', 'Courier New', monospace;
  background: #f1f5f9;
  color: #0f172a;
  padding: 1px 4px;
  border-radius: 3px;
  font-size: 9.2pt;
}
pre {
  font-family: 'Consolas', 'Courier New', monospace;
  background: #0f172a;
  color: #e2e8f0;
  padding: 9px 12px;
  border-radius: 6px;
  font-size: 8.9pt;
  line-height: 1.42;
  white-space: pre-wrap;
  margin: 6px 0 9px 0;
  page-break-inside: avoid;
}
table {
  width: 100%;
  border-collapse: collapse;
  margin: 6px 0 10px 0;
  font-size: 9.3pt;
}
th {
  background: #0f766e;
  color: #ffffff;
  padding: 5px 8px;
  text-align: left;
  border: 1px solid #0d9488;
}
td {
  padding: 5px 8px;
  border: 1px solid #cbd5e1;
  vertical-align: top;
}
tr { page-break-inside: avoid; }
tr:nth-child(even) td { background: #f8fafc; }

.analogy {
  background: #eff6ff;
  border: 1px solid #bfdbfe;
  border-left: 5px solid #2563eb;
  border-radius: 6px;
  padding: 7px 11px;
  margin: 6px 0;
  page-break-inside: avoid;
}
.math-box {
  background: #fefce8;
  border: 1px solid #fde047;
  border-left: 5px solid #ca8a04;
  border-radius: 6px;
  padding: 7px 11px;
  margin: 6px 0;
  page-break-inside: avoid;
}
.trap {
  background: #fef2f2;
  border: 1px solid #fecaca;
  border-left: 5px solid #dc2626;
  border-radius: 6px;
  padding: 7px 11px;
  margin: 6px 0;
  page-break-inside: avoid;
}
.practice-card {
  border: 1.5px solid #0f766e;
  border-radius: 7px;
  margin: 8px 0 10px 0;
  background: #ffffff;
  page-break-inside: avoid;
}
.practice-head {
  background: #ecfdf5;
  border-bottom: 1px solid #a7f3d0;
  padding: 5px 11px;
  font-weight: 700;
  color: #064e3b;
}
.practice-body {
  padding: 7px 11px;
  background: #ffffff;
}
.fig-wrap {
  text-align: center;
  margin: 7px 0;
  padding: 6px;
  border: 1px solid #cbd5e1;
  border-radius: 6px;
  background: #ffffff;
  page-break-inside: avoid;
}
.fig-cap {
  font-size: 8.8pt;
  color: #475569;
  font-weight: 600;
  margin-top: 3px;
}
.page-break { page-break-before: always; }
.formula-pill {
  display: inline-block;
  background: #ecfeff;
  border: 1px solid #06b6d4;
  color: #0e7490;
  font-family: 'Consolas', monospace;
  font-weight: 700;
  padding: 2px 8px;
  border-radius: 5px;
  margin: 2px 0;
}
"""

GUIDE_HTML = """
<div class="hero">
  <h1>Robotics (STEM Level 2) &mdash; Complete Zero-to-Mastery Study Guide</h1>
  <div class="sub">Beginner-Friendly Explanations from First Principles &bull; Analogies, Formulas, Code Audits &amp; Practice Drills</div>
  <div class="meta">Covers Microcontrollers &amp; Circuits &bull; Operating Systems &amp; FreeRTOS &bull; Kinematics &amp; Sensors &bull; OpenCV &amp; AI Safety Metrics</div>
</div>

<h3>How to Read This Guide</h3>
<p>You do <strong>not</strong> need any prior electronics, C++, or AI experience to read this booklet. Every chapter starts with a real-life analogy ("From Scratch"), shows every formula step by step using fresh practice examples, explains <em>why</em> things fail when done wrong, and helps you build rock-solid engineering intuition.</p>

<table>
  <tr><th>Chapter</th><th>Core Engineering Concepts Taught From Scratch</th></tr>
  <tr><td><strong>Chapter 1: Robot Brains, Memory &amp; Safe Circuits</strong></td><td>Arduino Uno vs ESP32, Flash vs SRAM, Boot Strapping Pins, LED Resistors (Ohm's Law), Common Ground, Voltage Dividers, L298N Jumpers, PWM Duty Cycle &amp; Timer Math</td></tr>
  <tr><td><strong>Chapter 2: Operating Systems &amp; Real-Time Control</strong></td><td>Core OS Functions, GPOS vs RTOS, Bare-Metal Super Loop Blocking vs Preemptive Priority Scheduling, Context Switching, Delay Rules, Timing Drift, Priorities, Stack Sizing &amp; Code Audits</td></tr>
  <tr><td><strong>Chapter 3: Robot Physics &amp; Physical Sensors</strong></td><td>Differential Drive Kinematics (Forward Speed, Turn Rate, Turn Direction), Ultrasonic Echo Round-Trip Physics, Infrared Sensor Bar Calibration &amp; Linear Mapping</td></tr>
  <tr><td><strong>Chapter 4: Computer Vision (OpenCV) &amp; AI Safety Metrics</strong></td><td>Color Channel Ordering &amp; Grayscale, Binary Masks &amp; HSV Color Space, Normalized Lane Steering &amp; Empty-Frame Safety Guards, Pipeline Split Order &amp; Data Leakage, Confusion Matrices &amp; Imbalanced Accuracy</td></tr>
</table>

<h2 class="mod">Chapter 1: Robot Brains, Memory &amp; Safe Circuits</h2>

<h3>1.1 Arduino Uno vs. ESP32 &mdash; Comparing Two Microcontrollers</h3>
<div class="analogy">
  <strong>Bicycle vs. Sports Car Analogy:</strong> Think of an <strong>Arduino Uno (ATmega328P)</strong> like a simple single-lane bicycle&mdash;easy to understand, runs at <code>5 V</code>, ideal when a robot only needs to do one repetitive thing at a time. Think of an <strong>ESP32</strong> like a dual-lane highway sports car&mdash;it has two faster 32-bit brains running side by side, huge working memory, built-in Wi-Fi/Bluetooth, and runs on lower <code>3.3 V</code> electronics.
</div>

<div class="fig-wrap">
  <svg width="520" height="120" viewBox="0 0 520 120">
    <rect x="10" y="10" width="215" height="98" rx="8" fill="#fff7ed" stroke="#c2410c" stroke-width="2"/>
    <text x="117" y="34" text-anchor="middle" font-family="Segoe UI" font-size="13" font-weight="bold" fill="#7c2d12">Arduino Uno (ATmega328P)</text>
    <text x="117" y="56" text-anchor="middle" font-family="Consolas" font-size="10.5" fill="#334155">8-bit Single-Core | 16 MHz</text>
    <text x="117" y="75" text-anchor="middle" font-family="Consolas" font-size="10.5" fill="#334155">2 KB SRAM | 5 V Logic</text>
    <text x="117" y="94" text-anchor="middle" font-family="Consolas" font-size="10.5" fill="#9a3412">Best for Super Loop</text>
    <line x1="233" y1="58" x2="278" y2="58" stroke="#0f766e" stroke-width="3"/>
    <polygon points="285,58 273,52 273,64" fill="#0f766e"/>
    <text x="256" y="47" text-anchor="middle" font-family="Segoe UI" font-size="10" font-weight="bold" fill="#0f766e">Upgrade</text>
    <rect x="292" y="10" width="218" height="98" rx="8" fill="#ecfdf5" stroke="#0f766e" stroke-width="2"/>
    <text x="401" y="34" text-anchor="middle" font-family="Segoe UI" font-size="13" font-weight="bold" fill="#064e3b">ESP32 (Dual-Core)</text>
    <text x="401" y="56" text-anchor="middle" font-family="Consolas" font-size="10.5" fill="#334155">32-bit Dual-Core | Up to 240 MHz</text>
    <text x="401" y="75" text-anchor="middle" font-family="Consolas" font-size="10.5" fill="#334155">~512 KB SRAM | 3.3 V Logic</text>
    <text x="401" y="94" text-anchor="middle" font-family="Consolas" font-size="10.5" fill="#047857">Wi-Fi/BLE + Native FreeRTOS</text>
  </svg>
  <div class="fig-cap">Side-by-side hardware comparison of classic 8-bit Arduino Uno and modern dual-core 32-bit ESP32</div>
</div>

<table>
  <tr><th>Hardware Specification</th><th>Arduino Uno (ATmega328P)</th><th>ESP32</th></tr>
  <tr><td><strong>Architecture &amp; Cores</strong></td><td>8-bit, <strong>Single-Core</strong></td><td>32-bit, <strong>Dual-Core</strong> (Core 0 &amp; Core 1)</td></tr>
  <tr><td><strong>Clock Frequency</strong></td><td><strong>16 MHz</strong></td><td>Up to <strong>240 MHz</strong></td></tr>
  <tr><td><strong>Working RAM (SRAM)</strong></td><td><strong>2 KB</strong> (2,048 bytes)</td><td><strong>~512 KB</strong> (~256&times; more RAM)</td></tr>
  <tr><td><strong>Operating Pin Voltage</strong></td><td><strong>5 V</strong> logic</td><td><strong>3.3 V</strong> logic (strict maximum!)</td></tr>
  <tr><td><strong>Connectivity &amp; Multitasking</strong></td><td>No Wi-Fi/BLE; bare-metal loop</td><td>Built-in Wi-Fi/BLE; FreeRTOS multitasking</td></tr>
</table>

<h3>1.2 Flash vs. SRAM Memory &mdash; Why Small SRAM Breaks Multitasking</h3>
<ul>
  <li><strong>Flash Memory (The Permanent Recipe Book):</strong> Flash is <strong>non-volatile</strong> (keeps its contents even when battery power turns off). It holds your compiled <strong>program instructions / firmware</strong> and read-only constant tables.</li>
  <li><strong>SRAM Memory (The Active Kitchen Counter):</strong> SRAM is <strong>volatile</strong> (wiped clean when power turns off, ultra-fast during execution). While the robot drives, SRAM holds changing <strong>runtime variables</strong>, sensor arrays, function call frames, and&mdash;inside an RTOS&mdash;each task's private <strong>stack</strong> and Task Control Block (TCB).</li>
  <li><strong>Why 2 KB SRAM cannot run multiple FreeRTOS tasks well:</strong> Every running FreeRTOS task reserves its own private stack in SRAM (commonly <code>1 KB to 4 KB</code> per task) so it never overwrites other tasks' temporary data. On an Arduino Uno with only <strong>2 KB total SRAM</strong>, launching just one or two tasks leaves virtually no memory for variables and risks instant stack-overflow crashes. By contrast, an ESP32's <strong>~512 KB SRAM</strong> comfortably hosts multiple sensor, motor, logging, and wireless tasks simultaneously.</li>
</ul>

<h3>1.3 ESP32 Boot Strapping Pins &mdash; Hidden Startup Switches</h3>
<p>During the first fraction of a second when an ESP32 powers up or resets, its silicon chip reads voltage levels on a special group of <strong>boot strapping pins</strong>&mdash;such as <strong>GPIO 0, GPIO 2, GPIO 12, and GPIO 15</strong>&mdash;to decide how to start up:</p>
<ul>
  <li><strong>GPIO 0 pulled LOW (0 V) during power-on/reset:</strong> Tells the ESP32 <em>"Do NOT start my saved robot code&mdash;wait in <strong>UART Bootloader / Firmware Download mode</strong> so a PC can upload new firmware!"</em></li>
  <li><strong>GPIO 0 left HIGH (3.3 V):</strong> Boots normally and runs your program stored in Flash. (Exam/wiring tip: never wire a sensor/button that pulls GPIO 0 or GPIO 2 unexpectedly LOW at power-on!)</li>
</ul>

<h3>1.4 Ohm's Law LED Protection, Common Ground &amp; Voltage Dividers</h3>
<div class="analogy">
  <strong>Why Common Ground (GND) Matters:</strong> Measuring voltage without connecting Grounds is like trying to measure the height of two clouds without knowing where sea level is! Every signal voltage (<code>3.3 V</code> or <code>5 V</code>) is measured <em>relative to 0 V</em>. Connecting <strong>Common Ground (GND)</strong> between your microcontroller, batteries, motor driver, and sensors establishes one shared <code>0 V</code> reference and provides a complete electrical return path so signals are read accurately instead of floating randomly.
</div>

<div class="math-box">
  <strong>LED Current-Limiting Resistor (Ohm's Law):</strong><br>
  LEDs need only a forward voltage drop (<code>V_LED</code>) and burn out if current (<code>I</code>) gets too high. A series resistor absorbs the extra voltage from the pin (<code>V_pin</code>):<br>
  <span class="formula-pill">R = (V_pin - V_LED) / I</span><br>
  <em>Worked Practice Example:</em> Suppose a <code>5 V</code> pin drives a blue LED with <code>V_LED = 3.2 V</code> at safe current <code>I = 15 mA (0.015 A)</code>.<br>
  &rarr; Voltage dropped across resistor: <code>5 V - 3.2 V = 1.8 V</code>.<br>
  &rarr; Resistor needed: <code>R = 1.8 V / 0.015 A = 120 &Omega;</code>. (Note: always convert milliamps to Amps first: divide mA by <code>1000</code>!)
</div>

<div class="trap">
  <strong>3.3 V vs 5 V Hazard &mdash; Protecting Sensitive Pins:</strong> ESP32 GPIO pins are built for <strong>3.3 V max</strong>. Connecting a <code>5 V</code> sensor echo pin directly into an ESP32 pin pushes excessive current through internal ESD clamp diodes and risks permanently damaging the silicon pin!
</div>

<div class="math-box">
  <strong>Two-Resistor Voltage Divider Formula:</strong><br>
  When a signal voltage <code>V_in</code> is too high for a pin, two series resistors&mdash;<code>R_1</code> (top, connected to <code>V_in</code>) and <code>R_2</code> (bottom, connected to <code>GND</code>)&mdash;step it safely down at the middle tap:<br>
  <span class="formula-pill">V_out = V_in &times; R_2 / (R_1 + R_2)</span><br>
  <em>Worked Practice Example:</em> If <code>R_1 = 20 k&Omega;</code> (top) and <code>R_2 = 10 k&Omega;</code> (ground), the divider ratio is <code>10 / (20 + 10) = 1/3</code>.<br>
  &bull; Feeding <code>V_in = 9.0 V</code> gives <code>V_out = 9.0 V &times; (1/3) = 3.0 V</code> (safe for a <code>3.3 V</code> ADC pin!).<br>
  &bull; If two resistors are equal (<code>R_1 = R_2</code>), the fraction is simply <code>R / (2R) = 0.5</code>&mdash;meaning an equal divider <strong>always cuts any input voltage exactly in half</strong>!
</div>

<div class="fig-wrap">
  <svg width="520" height="122" viewBox="0 0 520 122">
    <rect x="8" y="8" width="504" height="106" rx="8" fill="#f8fafc" stroke="#cbd5e1"/>
    <text x="20" y="34" font-family="Consolas" font-size="12.5" font-weight="bold" fill="#dc2626">V_in (Higher V)</text>
    <line x1="145" y1="30" x2="174" y2="30" stroke="#0f172a" stroke-width="2.5"/>
    <rect x="174" y="18" width="66" height="24" rx="4" fill="#fef08a" stroke="#ca8a04" stroke-width="2"/>
    <text x="184" y="34" font-family="Consolas" font-size="10.5" font-weight="bold" fill="#713f12">R1 (top)</text>
    <line x1="240" y1="30" x2="286" y2="30" stroke="#0f172a" stroke-width="2.5"/>
    <circle cx="286" cy="30" r="4" fill="#0f766e"/>
    <line x1="286" y1="30" x2="334" y2="30" stroke="#0f766e" stroke-width="2.5"/>
    <text x="342" y="34" font-family="Consolas" font-size="12" font-weight="bold" fill="#0f766e">V_out -&gt; Pin</text>
    <text x="342" y="50" font-family="Consolas" font-size="10.5" fill="#047857">(Stepped down safely)</text>
    <line x1="286" y1="34" x2="286" y2="54" stroke="#0f172a" stroke-width="2"/>
    <rect x="252" y="54" width="68" height="24" rx="4" fill="#e0f2fe" stroke="#0284c7" stroke-width="2"/>
    <text x="262" y="70" font-family="Consolas" font-size="10.5" font-weight="bold" fill="#075985">R2 (GND)</text>
    <line x1="286" y1="78" x2="286" y2="95" stroke="#0f172a" stroke-width="2"/>
    <line x1="271" y1="95" x2="301" y2="95" stroke="#0f172a" stroke-width="3"/>
    <line x1="277" y1="101" x2="295" y2="101" stroke="#0f172a" stroke-width="2"/>
    <text x="309" y="101" font-family="Consolas" font-size="12" font-weight="bold" fill="#0f172a">GND (0 V)</text>
  </svg>
  <div class="fig-cap">Two-resistor voltage divider circuit: top resistor drops excess voltage; lower resistor sets safe pin voltage</div>
</div>

<h3>1.5 PWM Speed Control, L298N Jumpers &amp; Timer Clock Math</h3>
<ul>
  <li><strong>PWM &amp; Duty Cycle:</strong> Motors don't respond cleanly to tiny intermediate voltages, so microcontrollers turn power fully ON and OFF rapidly. The fraction of ON time is the <strong>Duty Cycle %</strong>. On an <strong>8-bit LEDC PWM channel</strong> (values <code>0..255</code>):
  <code>Duty Cycle % = (value / 255) &times; 100%</code>. For example, <code>ledcWrite(ch, 64)</code> gives <code>(64 / 255) &times; 100% = 25.1%</code> (about a quarter speed), while values near <code>127–128</code> give roughly half speed (~<code>50%</code>).</li>
  <li><strong>L298N Motor Driver <code>ENA / ENB</code> Jumpers:</strong> Out of the factory box, an L298N board has plastic jumper caps plugged onto its <code>ENA</code> and <code>ENB</code> pins connecting them directly to <code>+5 V</code> (locked at 100% full speed). Before connecting your MCU PWM pins for speed control, you <strong>must pull off those ENA/ENB jumper caps</strong>&mdash;otherwise speed cannot vary and connecting a GPIO output directly to +5 V risks shorting the pin!</li>
</ul>

<div class="math-box">
  <strong>ESP32 Hardware Timer &rarr; PWM Frequency Math:</strong><br>
  A timer ticks up from <code>0</code> until it reaches <code>Period</code> counts, then resets to repeat one PWM cycle:<br>
  <span class="formula-pill">f_PWM = Timer Tick Frequency / Period</span><br>
  <em>Worked Practice Example:</em> If the timer ticks at <code>8,000,000 Hz (8 MHz)</code> and resets every <code>Period = 2000 counts</code>, then <code>f_PWM = 8,000,000 / 2000 = 4,000 Hz (4 kHz)</code>. Halving <code>Period</code> doubles PWM frequency; increasing <code>Period</code> yields finer duty resolution at a lower frequency!
</div>

<div class="page-break"></div>
<h2 class="mod">Chapter 2: Operating Systems &amp; Real-Time Control (FreeRTOS)</h2>

<h3>2.1 What Every Operating System Does</h3>
<p>Whether running on a laptop or an autonomous robot, every Operating System sits between user software and hardware to do <strong>three core jobs</strong>:</p>
<ol>
  <li><strong>Scheduling (CPU Time Management):</strong> Decides which Ready task runs on the CPU at every timer tick (e.g., 1 ms ticks on ESP32) using task priorities so critical jobs run immediately.</li>
  <li><strong>Resource Management:</strong> Guards shared RAM, SD files, and shared hardware buses (<code>I2C, SPI, UART</code>) using locks/mutexes so two tasks never write simultaneously and scramble sensor packets or files.</li>
  <li><strong>Device Drivers / HAL (Hardware Abstraction Layer):</strong> Translates simple programmer calls into low-level register signals for OLED screens, motors, sensors, and Wi-Fi radios.</li>
</ol>

<h3>2.2 General Purpose OS (GPOS) vs. Real-Time OS (RTOS)</h3>
<table>
  <tr><th>Feature</th><th>GPOS (General Purpose OS)</th><th>RTOS (Real-Time OS)</th></tr>
  <tr><td><strong>Main Timing Goal</strong></td><td>Maximize <strong>overall average throughput and fairness</strong> across many user apps; occasional short freezes or lag are acceptable.</td><td>Guarantee <strong>deterministic, predictable deadline timing</strong>; critical tasks always respond within strict millisecond deadlines.</td></tr>
  <tr><td><strong>Typical Example</strong></td><td>Windows / macOS / Linux running a web browser or document editor</td><td>FreeRTOS running a robot emergency-braking system, drone flight stabilization, or car airbag controller</td></tr>
</table>

<h3>2.3 Bare-Metal Super Loop vs. Preemptive RTOS</h3>
<div class="analogy">
  <strong>Chef in a Kitchen Analogy:</strong> In a <strong>bare-metal Super Loop (<code>while(1) / loop()</code>)</strong>, one chef completes tasks strictly in order: chop veggies &rarr; stir soup &rarr; watch bread bake for <code>40 minutes</code>. If soup starts boiling over halfway through baking, the chef stays stuck watching the bread until all 40 minutes end&mdash;this is the <strong>Blocking Problem</strong>, causing missed emergency deadlines! In a <strong>Preemptive RTOS</strong>, the moment an urgent high-priority alarm goes off, the chef freezes the bread step and notes the exact place (<strong>Context Switch</strong>), handles the higher-priority urgent job immediately, and then resumes right from the second half of baking without starting over!
</div>

<div class="fig-wrap">
  <svg width="520" height="175" viewBox="0 0 520 175">
    <rect x="8" y="8" width="504" height="158" rx="8" fill="#ffffff" stroke="#cbd5e1"/>
    <text x="260" y="26" text-anchor="middle" font-family="Segoe UI" font-size="12" font-weight="bold" fill="#0f172a">How Preemption Beats Blocking</text>
    <!-- Super Loop Row -->
    <text x="18" y="56" font-family="Segoe UI" font-size="10.5" font-weight="bold" fill="#9a3412">Super Loop:</text>
    <rect x="115" y="42" width="42" height="22" fill="#ecfdf5" stroke="#0f766e"/>
    <text x="136" y="57" text-anchor="middle" font-family="Consolas" font-size="9.5">Sens</text>
    <rect x="157" y="42" width="38" height="22" fill="#ecfdf5" stroke="#0f766e"/>
    <text x="176" y="57" text-anchor="middle" font-family="Consolas" font-size="9.5">PID</text>
    <rect x="195" y="42" width="225" height="22" fill="#fff7ed" stroke="#c2410c"/>
    <text x="307" y="57" text-anchor="middle" font-family="Consolas" font-size="9.5" fill="#9a3412">Slow OLED/SD Write (BLOCKS CPU!)</text>
    <rect x="420" y="42" width="60" height="22" fill="#fef2f2" stroke="#dc2626"/>
    <text x="450" y="57" text-anchor="middle" font-family="Consolas" font-size="9.5" fill="#dc2626">Missed!</text>
    <polygon points="300,38 295,30 305,30" fill="#dc2626"/>
    <text x="307" y="27" text-anchor="middle" font-family="Segoe UI" font-size="8.5" fill="#dc2626"></text>
    <text x="307" y="75" text-anchor="middle" font-family="Segoe UI" font-size="9" fill="#dc2626">&uarr; Urgent check arrives mid-write, forced to wait!</text>
    <!-- RTOS Rows -->
    <text x="18" y="106" font-family="Segoe UI" font-size="10.5" font-weight="bold" fill="#064e3b">RTOS Prio 3:</text>
    <rect x="115" y="92" width="42" height="22" fill="#dcfce7" stroke="#0f766e"/>
    <text x="136" y="107" text-anchor="middle" font-family="Consolas" font-size="9.5">PID</text>
    <rect x="242" y="92" width="65" height="22" fill="#bbf7d0" stroke="#047857" stroke-width="2"/>
    <text x="274" y="107" text-anchor="middle" font-family="Consolas" font-size="9.5" font-weight="bold">Urgent!</text>
    <rect x="392" y="92" width="42" height="22" fill="#dcfce7" stroke="#0f766e"/>
    <text x="413" y="107" text-anchor="middle" font-family="Consolas" font-size="9.5">PID</text>

    <text x="18" y="140" font-family="Segoe UI" font-size="10.5" font-weight="bold" fill="#1d4ed8">RTOS Prio 1:</text>
    <rect x="157" y="126" width="85" height="22" fill="#eff6ff" stroke="#2563eb"/>
    <text x="199" y="141" text-anchor="middle" font-family="Consolas" font-size="9.5">Slow Part 1</text>
    <rect x="307" y="126" width="85" height="22" fill="#eff6ff" stroke="#2563eb"/>
    <text x="349" y="141" text-anchor="middle" font-family="Consolas" font-size="9.5">Slow Part 2</text>
    <rect x="434" y="126" width="46" height="22" fill="#ecfdf5" stroke="#0f766e"/>
    <text x="457" y="141" text-anchor="middle" font-family="Consolas" font-size="9.5">Done</text>
    <text x="274" y="159" text-anchor="middle" font-family="Segoe UI" font-size="8.8" fill="#0f766e">Context saved on Prio 1 stack &rarr; Prio 3 cuts in immediately &rarr; Prio 1 resumes cleanly from Part 2</text>
  </svg>
  <div class="fig-cap">How Preemptive RTOS priority rules let high-priority safety code cut in and resume slow tasks seamlessly</div>
</div>

<h4>Why Prio 3 Preempts &amp; How Prio 1 Resumes Without Losing Its Place:</h4>
<ul>
  <li><strong>Priority Preemption:</strong> In FreeRTOS, higher priority numbers beat lower numbers (e.g., <code>3 &gt; 1</code>). Whenever a high-priority task becomes Ready, the scheduler immediately pauses the lower-priority task and awards the CPU to the higher-priority task.</li>
  <li><strong>Context Switching &amp; Private Stack / TCB:</strong> Before interrupting the slow task (<code>Part 1</code>), the RTOS performs a <strong>context save</strong>: it pushes all CPU registers and the exact Program Counter (where execution paused) onto that task's own SRAM stack and records the stack pointer inside its <strong>Task Control Block (TCB)</strong>. Once the urgent task finishes and enters the Blocked state, the RTOS restores those saved registers so the slow task picks up cleanly at <code>Part 2 &rarr; Done</code> instead of restarting from scratch!</li>
</ul>

<h4>When IS a Bare-Metal Super Loop Actually Better?</h4>
<p>Even though an RTOS shines on complex dual-core MCUs, keeping a simple bare-metal Super Loop IS smarter in three engineering situations:</p>
<ol>
  <li><strong>Tiny RAM budgets:</strong> Very small 8-bit microcontrollers (like <code>2 KB SRAM</code>) cannot spare separate kilobyte stacks for multiple OS tasks.</li>
  <li><strong>Ultra-fast microsecond timing:</strong> Tight sub-millisecond hardware polling loops suffer unwanted overhead from periodic OS tick interrupts and context switches.</li>
  <li><strong>Simple single-purpose devices:</strong> A basic sensor-to-relay board has low code complexity&mdash;skipping an RTOS avoids race conditions, mutex deadlocks, and stack-tuning overhead.</li>
</ol>

<h3>2.4 FreeRTOS Delays, Timing Drift, Priorities &amp; Stack Size</h3>
<ul>
  <li><strong>Why <code>vTaskDelay(pdMS_TO_TICKS(ms))</code> beats Arduino <code>delay(ms)</code>:</strong>
    <ol>
      <li><code>vTaskDelay()</code> moves the task into the <strong>Blocked state</strong> and politely yields the CPU so other Ready tasks can run during the wait (whereas <code>delay()</code> stalls the loop logic instead of cleanly handing back OS scheduling control and risks starving background/watchdog activity).</li>
      <li><code>pdMS_TO_TICKS(ms)</code> automatically converts milliseconds into the right number of OS ticks regardless of the board's configured tick rate (<code>configTICK_RATE_HZ</code>), instead of hardcoding raw tick counts!</li>
    </ol>
  </li>
  <li><strong>Fixed-Frequency Loops &mdash; <code>vTaskDelayUntil()</code> vs. <code>vTaskDelay()</code>:</strong>
    Calling <code>vTaskDelay(N)</code> waits <code>N</code> ms <em>starting after</em> your code finishes. If sensor reading + math takes <code>8 ms</code> plus a <code>50 ms</code> delay, your loop actually runs every <code>58 ms</code>&mdash;causing cumulative <strong>timing drift</strong>! Calling <code>vTaskDelayUntil(&amp;lastWake, periodTicks)</code> anchors each wakeup to <code>lastWake + periodTicks</code>, keeping control loops strictly periodic (e.g., exact <code>50 ms</code> intervals) even when execution time varies slightly.</li>
  <li><strong>How to Rank Task Priorities &amp; Pick Stack Sizes:</strong>
    <ul>
      <li>Always give the highest priority to <strong>emergency safety actions</strong> (e.g., Safety Braking = highest, say <code>3</code>), medium priority to <strong>real-time control</strong> (PID steering = <code>2</code>), and lowest priority to <strong>user display / logging</strong> (Telemetry/OLED = <code>1</code>). Through preemption, safety braking always cuts through PID or logging without waiting!</li>
      <li>Any task calling <code>Serial.printf()</code> needs a generous stack (e.g., <strong><code>4096 B</code></strong>, NOT <code>1024 B</code>) because string formatting uses large internal character buffers and deep nested function calls that overflow a tiny 1 KB stack (triggering an ESP32 <strong>Stack Overflow / Stack Canary</strong> panic reset!).</li>
    </ul>
  </li>
</ul>

<div class="practice-card">
  <div class="practice-head">Firmware Debugging Workshop: Finding 5 Real-Time Bugs in Robotics Code</div>
  <div class="practice-body">
    <p>Consider this defective practice sketch intended to monitor motor temperature every <code>40 ms</code>, kill power if temperature exceeds <code>70&deg;C</code>, and log to OLED every <code>200 ms</code>:</p>
<pre>int g_temp_c = 30;
void SafetyTask(void *pv) {
  for(;;) {
    g_temp_c = readTempSensor();
    if (g_temp_c = 70) cutMotorPower();   // BUG A
    vTaskDelay(40);                        // BUG B
  }
}
void LogTask(void *pv) {
  for(;;) { drawSlowScreen(g_temp_c); delay(200); } // BUG C
}
// Created with: SafetyTask Priority 1, LogTask Priority 3 // BUG D</pre>
    <ul>
      <li><strong>Defect 1 (Priority Inversion):</strong> <code>LogTask</code> (Prio 3) outranks <code>SafetyTask</code> (Prio 1), so slow OLED rendering blocks overheating protection. Fix: make <code>SafetyTask</code> higher priority (e.g., <code>3</code>) and <code>LogTask</code> lower (<code>1</code>).</li>
      <li><strong>Defect 2 (Arduino <code>delay(200)</code>):</strong> Uses Arduino <code>delay()</code> inside an RTOS task instead of <code>vTaskDelay(pdMS_TO_TICKS(200))</code>.</li>
      <li><strong>Defect 3 (Single <code>=</code> Assignment Bug):</strong> <code>if (g_temp_c = 70)</code> assigns <code>70</code> (always true!) instead of comparing <code>if (g_temp_c &gt; 70)</code>, tripping false motor shutdowns and corrupting the shared reading.</li>
      <li><strong>Defect 4 (Raw Ticks Without <code>pdMS_TO_TICKS()</code>):</strong> Passing bare <code>40</code> fails if tick period &ne; 1 ms; must write <code>vTaskDelay(pdMS_TO_TICKS(40))</code> or <code>vTaskDelayUntil(&amp;lastWake, pdMS_TO_TICKS(40))</code>.</li>
      <li><strong>Defect 5 (Shared Variable Caching):</strong> Because <code>g_temp_c</code> is shared across tasks, declare it <code>volatile int g_temp_c = 30;</code> so compiler optimization always reads fresh SRAM memory!</li>
    </ul>
  </div>
</div>

<div class="page-break"></div>
<h2 class="mod">Chapter 3: Differential Drive Physics &amp; Physical Sensors</h2>

<h3>3.1 Differential Drive Kinematics &mdash; Turning Without a Steering Wheel</h3>
<div class="analogy">
  <strong>Shopping Cart Rule:</strong> A two-wheeled robot has no front steering rack&mdash;it turns purely by spinning its left wheel (<code>v_L</code>) and right wheel (<code>v_R</code>) at different speeds. Equal speeds go straight. If the <strong>right wheel spins faster</strong> than the left wheel (<code>v_R &gt; v_L</code>), the right side pushes forward further and swings the nose toward the <strong>LEFT</strong>! Always remember: <em>the robot curves toward the slower wheel.</em>
</div>

<div class="fig-wrap">
  <svg width="540" height="126" viewBox="0 0 540 126">
    <rect x="8" y="8" width="524" height="110" rx="8" fill="#f8fafc" stroke="#cbd5e1"/>
    <rect x="34" y="27" width="108" height="70" rx="6" fill="#ecfdf5" stroke="#0f766e" stroke-width="2"/>
    <rect x="52" y="14" width="42" height="13" rx="3" fill="#2563eb"/>
    <rect x="52" y="97" width="42" height="13" rx="3" fill="#059669"/>
    <text x="102" y="22" font-family="Consolas" font-size="10.5" font-weight="bold" fill="#2563eb">v_L (slower)</text>
    <text x="102" y="109" font-family="Consolas" font-size="10.5" font-weight="bold" fill="#059669">v_R (faster)</text>
    <text x="88" y="65" text-anchor="middle" font-family="Consolas" font-size="10.5" font-weight="bold" fill="#064e3b">Track W</text>
    <rect x="144" y="40" width="22" height="44" rx="3" fill="#fff7ed" stroke="#c2410c" stroke-width="2"/>
    <text x="155" y="66" text-anchor="middle" font-family="Consolas" font-size="9" font-weight="bold" fill="#9a3412">IR</text>
    <rect x="169" y="48" width="24" height="28" rx="3" fill="#e2e8f0" stroke="#334155" stroke-width="2"/>
    <text x="181" y="65" text-anchor="middle" font-family="Consolas" font-size="8.5" font-weight="bold">US</text>
    <line x1="193" y1="52" x2="255" y2="33" stroke="#c2410c" stroke-width="2" stroke-dasharray="4,3"/>
    <line x1="193" y1="72" x2="255" y2="91" stroke="#c2410c" stroke-width="2" stroke-dasharray="4,3"/>
    <path d="M 270 80 Q 320 80 344 31" fill="none" stroke="#dc2626" stroke-width="3"/>
    <polygon points="344,25 336,37 350,37" fill="#dc2626"/>
    <text x="360" y="45" font-family="Segoe UI" font-size="11.5" font-weight="bold" fill="#dc2626">Curves LEFT</text>
    <text x="360" y="63" font-family="Consolas" font-size="10.5" fill="#334155">v_R &gt; v_L &rarr; &omega; &gt; 0</text>
    <text x="360" y="80" font-family="Consolas" font-size="10" fill="#334155">(Turns toward slower wheel)</text>
  </svg>
  <div class="fig-cap">Chassis kinematics &amp; sensors: QTR-8A IR bar under nose, HC-SR04 Sonar ahead, track width W between wheels</div>
</div>

<div class="math-box">
  <strong>Differential Drive Equations &amp; Worked Practice Example:</strong><br>
  &bull; Center Forward Velocity: <span class="formula-pill">v = (v_L + v_R) / 2</span> &nbsp;(average of left and right wheel speeds)<br>
  &bull; Angular Turn Rate: <span class="formula-pill">&omega; = (v_R - v_L) / W</span> &nbsp;(in <code>rad/s</code>; use the track width <code>W</code> in meters)<br>
  &bull; Sign Rule: <code>v_R &gt; v_L</code> (&omega; &gt; 0) &rarr; curves <strong>Left</strong> | <code>v_L &gt; v_R</code> (&omega; &lt; 0) &rarr; curves <strong>Right</strong> | <code>v_L = v_R</code> (&omega; = 0) &rarr; <strong>Straight</strong> | <code>v_L = -v_R</code> &rarr; spins in place (<code>v = 0</code>).<br>
  <em>Worked Practice Example:</em> Suppose <code>v_L = 0.30 m/s</code>, <code>v_R = 0.50 m/s</code>, and track width <code>W = 0.25 m</code>:<br>
  &rarr; <code>v = (0.30 + 0.50) / 2 = 0.40 m/s</code> &nbsp;|&nbsp; <code>&omega; = (0.50 - 0.30) / 0.25 = +0.80 rad/s</code> &rarr; <strong>Turns Left</strong>.
</div>

<h3>3.2 HC-SR04 Ultrasonic Distance &amp; QTR-8A Infrared Line Bar</h3>
<div class="math-box">
  <strong>HC-SR04 Ultrasonic Distance Formula:</strong><br>
  Sound travels from the sensor to the wall AND bounces back (a <strong>round trip</strong> of total distance <code>2d</code>). At room-temperature speed of sound (<code>343 m/s = 0.0343 cm/&mu;s</code>), you must <strong>divide by 2</strong> to get one-way distance:<br>
  <span class="formula-pill">d = (t &times; 0.0343) / 2</span><br>
  <em>Worked Practice Example:</em> Echo duration <code>t = 1200 &mu;s</code> &rarr; <code>d = (1200 &times; 0.0343) / 2 = 41.16 / 2 = 20.58 cm</code>. If emergency braking requires <code>d &lt; 25 cm</code>, then since <code>20.58 &lt; 25</code>, emergency braking triggers!
</div>

<ul>
  <li><strong>QTR-8A Calibration &amp; Thresholding:</strong> White surfaces reflect high IR (low raw reading <code>min_val</code>) and black tape absorbs IR (high raw reading <code>max_val</code>). The midpoint threshold is:<br>
  <span class="formula-pill">dynamic_threshold = (min_val + max_val) / 2</span><br>
  <em>Worked Practice Example:</em> With <code>min_val = 120</code> and <code>max_val = 880</code>, <code>dynamic_threshold = (120 + 880) / 2 = 500</code>.</li>
  <li><strong>Why linear <code>map()</code> scaling to <code>0..1000</code> across all 8 IR sensors?</strong> Real sensors vary slightly in LED brightness, mounting height, and ambient room lighting. Linearly scaling every sensor onto a common <code>0..1000</code> range puts all 8 channels on an identical footing so weighted-average steering doesn't drift toward a stronger sensor!</li>
</ul>

<div class="page-break"></div>
<h2 class="mod">Chapter 4: Computer Vision (OpenCV) &amp; AI Safety Metrics</h2>

<h3>4.1 Image Channels, Binary Masks &amp; Why HSV Beats BGR</h3>
<ul>
  <li><strong><code>cv2.imread()</code> Channel Order &amp; Grayscale:</strong> Unlike standard web graphics (RGB), Python's OpenCV <code>cv2.imread()</code> loads color images in reverse <strong>BGR</strong> (Blue-Green-Red) order with <strong>3 channels</strong>. Converting via <code>cv2.COLOR_BGR2GRAY</code> strips color information and returns a <strong>1-channel</strong> intensity image.</li>
  <li><strong>Road Lane Binary Mask &amp; HSV Color Space:</strong>
    <ul>
      <li>A thresholded <strong>Binary Mask</strong> contains strictly two pixel values: <strong><code>0</code></strong> (black = ignored background) and <strong><code>255</code></strong> (white = detected lane pixels).</li>
      <li>Outdoors under bright sunlight or tree shadows, all three B, G, R numbers jump up and down together! Switching to <strong>HSV (Hue, Saturation, Value)</strong> separates pure color shade (<strong>Hue</strong>) and purity (<strong>Saturation</strong>) from brightness (<strong>Value</strong>), keeping lane detection much more reliable despite lighting changes.</li>
    </ul>
  </li>
</ul>

<h3>4.2 Camera Lane Center Steering &amp; Blank-Frame Safety Guard</h3>
<div class="math-box">
  <strong>Normalized Lane Steering Math:</strong><br>
  Given frame width <code>W</code> (horizontal center at <code>W / 2</code>) and the mean x-column <code>average_column</code> of detected white lane pixels:<br>
  <span class="formula-pill">normalized_column = (average_column - W/2) / W</span><br>
  Negative output &rarr; lane sits left of center &rarr; steer <strong>Left</strong>; Positive output &rarr; steer <strong>Right</strong>.<br>
  <em>Worked Practice Example:</em> Suppose frame width <code>W = 200 px</code> (center <code>W/2 = 100 px</code>) and white lane pixels average at <code>average_column = 140</code>:<br>
  &rarr; <code>normalized_column = (140 - 100) / 200 = +40 / 200 = +0.20</code> &rarr; Steer <strong>Right</strong> (lane sits to the right of image center).
</div>

<div class="fig-wrap">
  <svg width="460" height="102" viewBox="0 0 460 102">
    <rect x="20" y="14" width="420" height="56" rx="4" fill="#0f172a" stroke="#334155" stroke-width="2"/>
    <rect x="305" y="16" width="22" height="52" fill="#ffffff"/>
    <line x1="230" y1="8" x2="230" y2="78" stroke="#f59e0b" stroke-width="2" stroke-dasharray="4,3"/>
    <text x="22" y="92" font-family="Consolas" font-size="10.5" fill="#334155">0 px</text>
    <text x="202" y="92" font-family="Consolas" font-size="10.5" font-weight="bold" fill="#d97706">Center W/2=100</text>
    <text x="292" y="92" font-family="Consolas" font-size="10.5" font-weight="bold" fill="#0f766e">avg=140</text>
    <text x="392" y="92" font-family="Consolas" font-size="10.5" fill="#334155">W=200</text>
    <path d="M 235 42 L 296 42" stroke="#38bdf8" stroke-width="3"/>
    <polygon points="302,42 290,36 290,48" fill="#38bdf8"/>
    <text x="48" y="46" font-family="Consolas" font-size="11" font-weight="bold" fill="#38bdf8">err = +0.20 -&gt; Steer RIGHT</text>
  </svg>
  <div class="fig-cap">Practice visual: white lane at column 140 sits right of center 100 &rarr; positive error steers Right</div>
</div>

<p><strong>Why <code>if len(cols) == 0:</code> is Essential:</strong> If a shadow, tunnel, or camera glitch produces an all-black frame with zero white lane pixels, <code>cols</code> is empty. Computing an average over an empty array raises a <strong><code>ZeroDivisionError</code> or <code>NaN</code> crash</strong>, freezing the robot or sending corrupted values to the motor controller!</p>

<h3>4.3 ML Preprocessing Order (Avoiding Data Leakage)</h3>
<p>In a supervised classification pipeline (like Road Sign Classification), you must <strong>ALWAYS run <code>train_test_split()</code> BEFORE fitting</strong> <code>LabelEncoder</code> or feature scalers (<code>StandardScaler</code>). Fit encoders/scalers on the <em>training set only</em>, then <code>transform()</code> the test set.</p>
<div class="trap">
  <strong>Why? Data Leakage!</strong> Fitting scalers before splitting lets global statistics (means, min/max, variance) from test images peek into training. Your model cheats slightly during testing, producing artificially inflated scores that collapse on real roads!
</div>

<h3>4.4 Confusion Matrix, Accuracy Paradox &amp; Safety Metrics</h3>
<p>Imagine an emergency Stop-Sign detector where <strong>Stop Sign = Positive (1)</strong> and <strong>Clear Road = Negative (0)</strong>. Every prediction lands in one of four cells:</p>
<ul>
  <li><strong>TP (True Positive):</strong> Real Stop sign present &rarr; model warns <em>Stop</em> (Good!).</li>
  <li><strong>FN (False Negative):</strong> Real Stop sign present &rarr; model wrongly says <em>Clear</em> (<strong>DANGEROUS! Car runs the Stop sign without braking!</strong>).</li>
  <li><strong>FP (False Positive):</strong> Road is Clear &rarr; model wrongly shouts <em>Stop</em> (Annoying false alarm / sudden brake on empty road).</li>
  <li><strong>TN (True Negative):</strong> Road is Clear &rarr; model says <em>Clear</em> (Good!).</li>
</ul>

<div class="fig-wrap">
  <svg width="360" height="122" viewBox="0 0 360 122">
    <rect x="110" y="8" width="115" height="28" rx="4" fill="#ecfdf5" stroke="#0f766e" stroke-width="1.5"/>
    <text x="167" y="26" text-anchor="middle" font-family="Segoe UI" font-size="10.5" font-weight="bold" fill="#064e3b">Pred: Stop (1)</text>
    <rect x="230" y="8" width="115" height="28" rx="4" fill="#ecfdf5" stroke="#0f766e" stroke-width="1.5"/>
    <text x="287" y="26" text-anchor="middle" font-family="Segoe UI" font-size="10.5" font-weight="bold" fill="#064e3b">Pred: Clear (0)</text>

    <rect x="10" y="42" width="94" height="34" rx="4" fill="#ecfdf5" stroke="#0f766e" stroke-width="1.5"/>
    <text x="57" y="63" text-anchor="middle" font-family="Segoe UI" font-size="10" font-weight="bold" fill="#064e3b">Actual Stop (1)</text>
    <rect x="110" y="42" width="115" height="34" rx="4" fill="#dcfce7" stroke="#047857" stroke-width="2"/>
    <text x="167" y="64" text-anchor="middle" font-family="Consolas" font-size="12" font-weight="bold" fill="#064e3b">TP = 36</text>
    <rect x="230" y="42" width="115" height="34" rx="4" fill="#fef2f2" stroke="#dc2626" stroke-width="2"/>
    <text x="287" y="64" text-anchor="middle" font-family="Consolas" font-size="12" font-weight="bold" fill="#991b1b">FN = 4 (Missed!)</text>

    <rect x="10" y="82" width="94" height="34" rx="4" fill="#ecfdf5" stroke="#0f766e" stroke-width="1.5"/>
    <text x="57" y="103" text-anchor="middle" font-family="Segoe UI" font-size="10" font-weight="bold" fill="#064e3b">Actual Clear (0)</text>
    <rect x="110" y="82" width="115" height="34" rx="4" fill="#fff7ed" stroke="#c2410c" stroke-width="2"/>
    <text x="167" y="104" text-anchor="middle" font-family="Consolas" font-size="12" font-weight="bold" fill="#9a3412">FP = 10</text>
    <rect x="230" y="82" width="115" height="34" rx="4" fill="#dcfce7" stroke="#047857" stroke-width="2"/>
    <text x="287" y="104" text-anchor="middle" font-family="Consolas" font-size="12" font-weight="bold" fill="#064e3b">TN = 50</text>
  </svg>
  <div class="fig-cap">Practice Confusion Matrix (N = 100 images): compare dangerous missed stops (FN) vs false alarms (FP)</div>
</div>

<div class="math-box">
  <strong>Three Key Formulas &amp; Practice Walkthrough (Using Matrix Above, N = 100):</strong><br>
  &bull; <strong>Accuracy:</strong> <span class="formula-pill">(TP + TN) / N</span> &rarr; <code>(36 + 50) / 100 = 86%</code><br>
  &bull; <strong>Precision</strong> (Stop alarm trustworthiness): <span class="formula-pill">TP / (TP + FP)</span> &rarr; <code>36 / (36 + 10) = 36 / 46 &approx; 78.3%</code><br>
  &bull; <strong>Recall</strong> (% of REAL Stop signs caught): <span class="formula-pill">TP / (TP + FN)</span> &rarr; <code>36 / (36 + 4) = 36 / 40 = 90%</code>
</div>

<div class="trap">
  <strong>The Imbalanced Accuracy Paradox &amp; Which Metric Saves Lives:</strong>
  <ul>
    <li>Suppose a highway dataset has 98% empty frames and only 2% Stop signs. A completely blind, broken model that predicts <code>Clear Road (0)</code> on <em>every single frame</em> scores <strong>98% Accuracy</strong> automatically! Yet its <strong>Recall is 0%</strong>&mdash;it drives straight through every Stop sign!</li>
    <li><strong>Takeaway:</strong> <strong>False Negatives (FN)</strong> cause a vehicle to miss real Stop signs without braking, and <strong>Recall</strong> is the metric that directly alerts engineers whenever Stop signs are being missed!</li>
  </ul>
</div>
"""

CRAM_HTML = """
<div class="hero">
  <h1>STEM Level 2 Robotics &mdash; Quick Formula &amp; Concept Sheet</h1>
  <div class="sub">Essential Architecture Rules, Equations, RTOS Design Habits &amp; Vision Safety Checklist</div>
</div>

<table>
  <tr><th>Subject Area</th><th>Core Formulas &amp; Rules to Remember</th><th>Key Engineering Takeaways</th></tr>
  <tr><td><strong>Arduino Uno vs ESP32</strong></td><td>Uno: 8-bit 1-core, 16 MHz, 2 KB SRAM, 5 V<br>ESP32: 32-bit dual-core, 240 MHz, ~512 KB SRAM, 3.3 V</td><td>Flash keeps code off-power (firmware); SRAM holds runtime variables &amp; RTOS task stacks. 2 KB SRAM is too small for multi-task stacks.</td></tr>
  <tr><td><strong>ESP32 Boot Pins</strong></td><td>Strapping pins: <code>GPIO 0, 2, 12, 15</code></td><td>Pulling <code>GPIO 0 LOW</code> at power-on enters UART Bootloader / Download Mode instead of running Flash firmware.</td></tr>
  <tr><td><strong>PWM &amp; Motor Driver</strong></td><td>8-bit: <code>0..255</code>, <code>Duty % = (val/255)&times;100%</code><br><code>f_PWM = Timer Tick Frequency / Period</code></td><td>Remove <code>ENA / ENB</code> enable jumper caps on L298N before connecting MCU PWM speed pins.</td></tr>
  <tr><td><strong>Electrical Protection</strong></td><td>LED Resistor: <code>R = (V_pin - V_LED) / I</code><br>Divider: <code>V_out = V_in &times; R2 / (R1 + R2)</code></td><td>Convert mA to A before dividing! Always tie Common Ground (<code>GND</code>) for a 0 V reference. Never feed 5 V directly into 3.3 V ESP32 pins.</td></tr>
  <tr><td><strong>OS &amp; Scheduling</strong></td><td>3 Core OS Jobs: Scheduling, Resource Mgmt, Drivers<br>Higher priority number preempts lower</td><td>GPOS optimizes throughput (desktop); RTOS guarantees deterministic deadlines. Resource management protects shared I2C/SPI/UART/SD buses.</td></tr>
  <tr><td><strong>Super Loop vs RTOS</strong></td><td>Slow blocking tasks cause missed deadlines in <code>while(1)</code></td><td>Preemptive RTOS saves context on task stack so paused low-priority tasks resume seamlessly. Super Loop still wins on tiny RAM / ultra-fast / simple tasks.</td></tr>
  <tr><td><strong>FreeRTOS Firmware</strong></td><td><code>vTaskDelay(pdMS_TO_TICKS(ms))</code><br><code>vTaskDelayUntil(&amp;lastWake, periodTicks)</code></td><td>Avoid Arduino <code>delay()</code> inside tasks; use <code>vTaskDelayUntil</code> to prevent execution-time drift; mark shared globals <code>volatile</code>; avoid <code>=</code> inside <code>if</code>; give <code>Serial.printf()</code> <code>4096 B</code> stack; Safety Prio &gt; PID Prio &gt; Logging Prio.</td></tr>
  <tr><td><strong>Kinematics &amp; Sensors</strong></td><td><code>v = (v_L + v_R) / 2</code> &nbsp;|&nbsp; <code>&omega; = (v_R - v_L) / W</code><br><code>d = (t &times; 0.0343) / 2</code> &nbsp;|&nbsp; <code>thresh = (min + max) / 2</code></td><td>Robot curves toward the slower wheel. Ultrasonic echoes measure round-trip time (divide by 2). <code>map()</code> to <code>0..1000</code> normalizes all 8 IR sensors evenly.</td></tr>
  <tr><td><strong>OpenCV &amp; Road AI</strong></td><td><code>cv2.imread()</code> &rarr; BGR (3 ch), Gray &rarr; 1 ch; Mask &rarr; <code>0 / 255</code><br><code>norm_col = (avg_col - W/2) / W</code></td><td>HSV isolates Hue from sunlight shadows. Split train/test BEFORE fitting scalers/encoders to prevent Data Leakage. Guard empty lane arrays with <code>if len(cols) == 0:</code>. Watch <code>FN</code> &amp; <strong>Recall</strong> on imbalanced safety data!</td></tr>
</table>
"""


def validate_no_leaks(html: str) -> None:
    """Assert zero question numbers and zero verbatim exam prompt leakage."""
    bad_patterns = [
        r"\bQ\d{1,2}\b",
        r"\[\d+\s*Marks?\]",
        r"SECTION\s+[ABC]",
        r"TP\s*=\s*45",
        r"17\.15",
        r"\b150\b",
        r"150\s*&Omega;",
    ]
    for pat in bad_patterns:
        if re.search(pat, html):
            raise AssertionError(f"Found forbidden exam pattern: {pat}")


def render_pdf(title: str, body_html: str, out_pdf: Path) -> int:
    """Validate purity, render HTML to A4 PDF via headless Chrome, return page count."""
    validate_no_leaks(body_html)
    out_pdf.parent.mkdir(parents=True, exist_ok=True)
    html_path = out_pdf.with_suffix(".html")
    full_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title}</title>
<style>{CSS}</style>
</head>
<body>
{body_html}
</body>
</html>
"""
    html_path.write_text(full_html, encoding="utf-8")
    cmd = [
        CHROME_PATH,
        "--headless=new",
        "--disable-gpu",
        "--no-sandbox",
        "--no-pdf-header-footer",
        f"--print-to-pdf={str(out_pdf)}",
        html_path.as_uri(),
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
    if res.returncode != 0 or not out_pdf.exists():
        raise RuntimeError(f"Chrome failed: {res.stderr}")
    with fitz.open(str(out_pdf)) as doc:
        pages = len(doc)
    print(f"RENDERED {out_pdf.name}: {pages} pages, {out_pdf.stat().st_size} bytes")
    return pages


if __name__ == "__main__":
    p_guide = render_pdf(
        "Robotics (STEM Level 2) Zero-to-Mastery Concept Study Guide",
        GUIDE_HTML,
        OUT_DIR / "STEM_Level2_Robotics_Easy_Study_Guide.pdf",
    )
    p_cram = render_pdf(
        "Robotics (STEM Level 2) Quick Formula & Concept Sheet",
        CRAM_HTML,
        OUT_DIR / "STEM_Level2_Robotics_Quick_Cram_Sheet.pdf",
    )
    print(f"COMPLETE: Guide={p_guide}p, Cram={p_cram}p")
