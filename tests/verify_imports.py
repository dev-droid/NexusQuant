import sys
import os

# Add src to python path
current_dir = os.path.dirname(os.path.abspath(__file__))
src_dir = os.path.join(os.path.dirname(current_dir), 'src')
sys.path.insert(0, src_dir)

print(f"Checking imports from: {src_dir}")

def check_import(module_name):
    try:
        __import__(module_name)
        print(f"[OK] Import {module_name}")
    except Exception as e:
        print(f"[FAIL] Import {module_name}: {e}")
        return False
    return True

modules_to_check = [
    "quant_platform",
    "quant_platform.data",
    "quant_platform.data.loader",
    "quant_platform.data.yahoo",
    "quant_platform.alpha",
    "quant_platform.alpha.factors",
    "quant_platform.alpha.strategies",
    "quant_platform.backtest",
    "quant_platform.backtest.events",
    "quant_platform.backtest.engine",
    "quant_platform.backtest.portfolio",
    "quant_platform.execution",
    "quant_platform.execution.handler",
    "quant_platform.execution.alpaca",
    "quant_platform.utils",
]

all_passed = True
for mod in modules_to_check:
    if not check_import(mod):
        all_passed = False

if all_passed:
    print("\nSUCCESS: All modules imported correctly.")
    sys.exit(0)
else:
    print("\nFAILURE: Some modules failed to import.")
    sys.exit(1)
