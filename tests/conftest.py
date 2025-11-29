# tests/conftest.py
import os, sys
ROOT = os.path.dirname(os.path.dirname(__file__))  # points to financial_plan/
PARENT = os.path.dirname(ROOT)                     # parent folder containing financial_plan
if PARENT not in sys.path:
    sys.path.insert(0, PARENT)