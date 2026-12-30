# VLSI CAD Workspace & Log Validator 

A lightweight Linux automation toolkit built with **Bash**, **TCL** and **Python** to standardize VLSI project setup, validate RTL inputs, and parse EDA-style run logs into Pass/Fail summaries.

## Toolkit Architecture

| Script | Language | Role |
|---|---|---|
| `init_workspace.tcl` | Bash | Creates a standardized project directory (`rtl/`, `sim/`, `logs/`, `reports/`, `work/`), generates a starter Cadence `cds.lib` file, and checks required tools in `PATH`.|
| `flow_check.tcl` | TCL | Scans the `rtl/` directory for `.v` and `.sv` files, flags missing or empty files, and writes a structured run logs to `logs/flow_check.log`. |
| `log_analyzer.py` | Python| parses `logs/flow_check.log` using regex to count `ERROR` and `WARNING` entries, extract Worst Negative Slace (`WNS`), evaluate `PASS`/`FAIL` status, and save `reports/summary.txt`. |

## Prerequisites

- Linux or WSL (Ubuntu/Debian)
- Bash
- TCL ('sudo apt install tcl')
- Python 3

## Quick Start

1. **Make the setup script executable and initialize a workspace:**
```bash
chmod+x init_workspace.sh
./init_workspace.sh alu_design
```
2. **Add Verilog/SystemVerilog files to rtl/(examples test files):**
```bash
echo "module alu(input a, input b, output y); assign y = a & b; endmodule" > alu_design/rtl/alu.v
touch alu_design/rtl/empty_stub.v
```

3. **Run the TCL pre-check to generate a flow log:**
```bash
tclsh flow_check.tcl alu_design
```

4. **Analyze the log and generate a summary report**
```bash
python3 log_analyzer.py alu_design
```

## Sample Output

**Workspace Initialization ('init_workspace.sh'):**
```text
Initializing VLSI workspace: alu_design
Checking required tools...
 [OK]   python3 found
 [OK]   tclsh found
 [OK]   git found
 [MISSING] virtuoso not found in PATH
Workspace created successfully: alu_design
```

**Log Analysis(`log_analyzer.py`):**
```text
Project: alu_design
Errors: 0
Warnings: 1
WNS: 0.42 ns
Status: PASS

Report saved to: alu_design/reports/summary.txt
```

## PASS/Fail Criteria

- **FAIL:** Any `ERROR:` entry is detected in the log, or `WNS` is less than `0` ns (setup timing violation.)
- **PASS:** Zero errors and non-negative `WNS`.

