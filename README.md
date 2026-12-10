# Kinetic Valley: Physical & Digital Visualization of Nuclear Stability


## 1. Project Overview

This project provides a multi-modal visualization of the "Valley of Stability"—a topographic representation of nuclear binding energy. It consists of two components:

1. **Physical Artifact:** An STL model generated from AME2020 data and intended for FDM printing on Bambu Lab printers.
2. **Interactive visualization:** An HTML5/WebGL demonstration that animates
   illustrative decay paths over a smoothed, heuristic surface.

The surface is an educational visualization, not a validated nuclear-decay
model. Its height combines binding energy per nucleon with an artificial
distance penalty, interpolation and smoothing. A downhill move on this surface
does not establish that a nuclear decay is energetically allowed; decay Q-values
depend on the masses of the parent and products ([AME 2020 evaluation](https://doi.org/10.1088/1674-1137/abddb0)).

**Question:** How can evaluated binding-energy data be transformed into an
educational stability landscape, and what are the limits of using the landscape
to illustrate possible decay paths?

**Contributions:** The repository provides reproducible generators for a web
height grid and an STL mesh, an interactive illustration, and the generated
assets. It does not report a new measurement or validate a decay model.

![Simulation Demo](valley_simulation_demo.gif)

## 2. Repository Structure

| File | Description |
| --- | --- |
| `valley_smoothed.py` | **Source Code.** Python script that fetches IAEA data, calculates topography, applies Gaussian smoothing, and exports the STL mesh. |
| `valley_simulation.html` | **Interactive Simulation.** Web application to visualize decay chains (requires local server). |
| `valley_data.json` | **Terrain Data.** Pre-computed height map for the web simulation. |
| `data_gen.py` | **Data Generator.** Python script to regenerate `valley_data.json` from AME2020 data. |
| `kinetic_valley_smoothed.3mf` | **Manufacturing File (Preferred).** Bambu Studio project file with pre-configured color painting. |
| `kinetic_valley_smoothed.stl` | **Raw Geometry.** An STL mesh for inspection in a slicer; manifoldness and printability require verification. |
| `requirements.txt` | **Dependencies.** Python libraries required to run the generation scripts. |
| `BambuStudio.conf.2` | **Config.** Exported Bambu Studio environment settings. |

## 3. Prerequisites & Installation

### Python Environment

To regenerate the mesh or process new data, use the tested Linux/Python 3.11
environment below. The unpinned `requirements.txt` describes the direct
dependencies for other environments, which were not verified here.

**Installation:**

```bash
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-py311-lock.txt
```

### Web Simulation Requirements

The simulation requires a **local web server** due to browser security restrictions on loading local JSON files.

## 4. Usage Guide

### A. Running the Simulation (Digital Twin)

⚠️ **Important:** The simulation cannot be opened by double-clicking the HTML file. You must run a local server:

**Option 1: Python HTTP Server (Recommended)**
```bash
cd /path/to/valley_stability
python3 -m http.server 8080
```
Then open your browser to: **http://localhost:8080/valley_simulation.html**

**Option 2: VS Code Live Server**
- Install the "Live Server" extension
- Right-click `valley_simulation.html` → "Open with Live Server"

**Controls:**

| Action | Description |
| --- | --- |
| **Click** | Drop a "neutron marble" on any isotope to start a decay chain |
| **Hover** | View isotope details: Name, Z, N, Mass Number, Half-Life, Binding Energy |
| **Drag** | Rotate the 3D view |
| **Scroll** | Zoom in/out |
| **R key** | Reset camera to default position |

### Decay Simulation Features

The demonstration depicts several simplified transition types:

| Decay Mode | Color | Description |
| --- | --- | --- |
| **β⁻** | 🔴 Red | Neutron → Proton (neutron-rich isotopes) |
| **β⁺** | 🔵 Blue | Proton → Neutron (light proton-rich isotopes) |
| **EC** | 🟣 Purple | Electron Capture (heavy proton-rich isotopes) |
| **α** | 🟠 Orange | Alpha emission (heavy nuclei, Z > 82) |
| **ββ** | 🟧 Deep Orange | Double-beta decay (rare, even-even nuclei) |

**Limitations:**
- The animation chooses moves using the rendered surface, not measured decay
  Q-values, branching ratios, selection rules or a validated decay database.
- Some half-lives are hardcoded and others are heuristic estimates. Individual
  trajectories and displayed times have not been independently validated.
- Consult evaluated nuclear data for scientific or safety-critical decisions.

### B. Manufacturing the Object (Physical Artifact)

For the best results, use the provided `.3mf` file, which contains all color mapping and process tweaks.

1. **Open Project:** Double-click `kinetic_valley_smoothed.3mf` to open in Bambu Studio.
2. **Verify Settings:**
   * **Printer:** Bambu Lab X1 Carbon (0.4mm Nozzle).
   * **Filament Mapping:**
     * Slot 1: **Black/Grey** (Grid/Base)
     * Slot 2: **Blue** (Stable Valley Floor)
     * Slot 3: **Yellow** (Unstable Slope)
     * Slot 4: **Red** (Drip Line/Peaks)
3. **Slice & Print:** The file includes a Prime Tower and "Flush Volumes" auto-calculated to prevent color bleeding.

### C. Regenerating the Geometry (Source Code)

If you wish to modify the smoothing parameters or update the data source:

**For the 3D Model:**
```bash
VALLEY_REPO_DIR="$(pwd)"
VALLEY_REPRO_DIR="$(mktemp -d)"
(cd "$VALLEY_REPRO_DIR" && python "$VALLEY_REPO_DIR/valley_smoothed.py")
cmp <(tail -c +81 "$VALLEY_REPO_DIR/kinetic_valley_smoothed.stl") \
    <(tail -c +81 "$VALLEY_REPRO_DIR/kinetic_valley_smoothed.stl")
```
This Linux/Bash example downloads `mass_1.mas20.txt` from the IAEA and writes
the STL in a temporary directory. It compares the binary STL payload after the
80-byte header, which may differ between runs.

**For the Web Simulation Data:**
```bash
python data_gen.py
```
This regenerates `valley_data.json` from the same base terrain formula at a
lower resolution and with different smoothing from the STL. To reproduce it
without overwriting the checked-in file, run from the repository root:

```bash
VALLEY_REPO_DIR="$(pwd)"
VALLEY_REPRO_DIR="$(mktemp -d)"
(cd "$VALLEY_REPRO_DIR" && python "$VALLEY_REPO_DIR/data_gen.py")
cmp "$VALLEY_REPO_DIR/valley_data.json" "$VALLEY_REPRO_DIR/valley_data.json"
```

The mesh uses Gaussian smoothing with σ=3.0, while the web-data generator uses
σ=2.0. Both scripts download source data and overwrite generated files in the
current directory. On Linux/Python 3.11 with the pinned environment, the web
data was regenerated from the IAEA source on 10 December 2026 and matched the
checked-in JSON byte-for-byte (SHA-256
`b663e04304635ff10d55b3534f674564ed917b907eb19480172687b564625bbc`). A
separate download of the source had SHA-256
`e8599c6d7f724fac91934e59f1b9de8fb8f63e820f4b39456b790665ed2a3307`.
The generated STL had 489,996 triangles and an identical binary payload after
its 80-byte header (payload SHA-256
`048dbd67653a9a384aa24ad7a55d63a931d81407562fce8a5f27ff3562e4acdb`);
the full-file headers differed. Browser rendering, physical printing, and
source-data redistribution terms remain unverified.

For an offline structural check of the included web data:

```bash
python -m unittest discover -s tests -v
```

## 5. Methodology

```mermaid
flowchart LR
    A[AME2020 mass data] --> B[Parse binding energy per nucleon]
    B --> W[data_gen.py: heuristic height and smoothing]
    W --> J[Web-data grid] --> V[Illustrative browser animation]
    B --> M[valley_smoothed.py: heuristic height and smoothing]
    M --> S[STL mesh] --> P[Print preview]
```

The two scripts implement the same kind of heuristic separately, with
different grid resolutions and smoothing parameters.

### Data Processing

Data is sourced from the **AME2020 Atomic Mass Evaluation** (IAEA).

* **X-Axis:** Neutron count (N)
* **Y-Axis:** Proton count (Z)  
* **Z-Axis (Height):** Represents nuclear instability

**Height Calculation:**
$$Height = (8.8 \text{ MeV} - \text{BE/nucleon})^2 + 2.0 \times \text{DistanceFromValleyCenter}$$

This creates a "gravity well" where:
- The surface is shaped to resemble a valley around high binding energy and a
  per-neutron-count reference; its height is not a physical potential energy.
- Smoothing and interpolation make the surface suitable for visualization, but
  can alter local features and cannot determine decay stability by themselves.

**Smoothing:** A Gaussian filter (σ=3.0) reduces sharp features; smoothing
alone does not establish that the mesh is manifold or printable.

## 6. Manufacturing Validation

The repository includes a Bambu Studio print preview. Slicing, mesh validity,
and a physical print have not been independently verified in this review:

![Bambu Studio Print Preview](bambu_studio_file.png)

* **White**: Stable Valley Floor (highest binding energy per nucleon)
* **Blue**: Low Slope / Long Half-Life isotopes
* **Yellow**: High Slope / Short Half-Life isotopes
* **Red**: Peaks / Extreme Instability (drip lines)

## 7. Troubleshooting

| Issue | Solution |
| --- | --- |
| "Error loading data" when opening HTML | Run `python3 -m http.server 8080` and access via `localhost:8080` |
| Simulation shows wrong decay direction | The terrain height determines decay direction; some edge cases may differ from textbook chains |
| STL has holes or is non-manifold | Inspect and repair the mesh in a slicer; smoothing alone does not guarantee a watertight mesh |
| Colors don't match print preview | Verify filament slot assignments in Bambu Studio match the color legend |

## Citation and license

See [`CITATION.cff`](CITATION.cff) for repository citation metadata. A
repository-wide license and redistribution terms for all source data have not
yet been established.
