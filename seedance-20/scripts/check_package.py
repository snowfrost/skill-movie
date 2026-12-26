"""Run release checks for this installed tree without contacting external services."""
from pathlib import Path
import subprocess
import sys

CHECKS = {
    "validate_skills": [],
    "design_audit": [],
    "content_audit": [],
    "vocab_schema_check": [],
    "behavior_contract_check": [],
    "continuity_chain_check": [],
    "project_state_check": [],
    "prompt_lint": ["--self-test"],
    "eval_schema_check": [],
    "sequence_eval_check": [],
    "generation_run_check": [],
    "source_registry_check": ["--offline"],
}


def main():
    root = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parents[1]
    failed = []
    for name, flags in CHECKS.items():
        print(f"Checking {name}", flush=True)
        script = Path(__file__).with_name(name + ".py")
        result = subprocess.run([sys.executable, "-B", "-X", "utf8", script, root, "--strict", *flags])
        if result.returncode:
            failed.append(name)
    print(f"Offline checks passed {len(CHECKS) - len(failed)}/{len(CHECKS)}. Current platform claims require separate verification.")
    if failed:
        print("Failed:", ", ".join(failed))
    return int(bool(failed))


if __name__ == "__main__":
    raise SystemExit(main())
