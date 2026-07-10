import yaml
import pytest

from internal.schemas.order import OrderRequest


def test_prevent_architectural_drift():
    # 1. Load the single source of truth spec
    with open("specs/order-spec.yaml", "r") as f:
        spec = yaml.safe_load(f)

    # Extract the schema keys defined by architecture
    spec_properties = (
        spec["components"]["schemas"]["OrderRequest"]["properties"].keys()
    )
    spec_keys = set(spec_properties)

    # 2. Extract runtime properties from Python code
    code_keys = set(OrderRequest.model_fields.keys())

    # 3. Calculate divergence
    undocumented_mutations = code_keys - spec_keys
    missing_implementations = spec_keys - code_keys

    if undocumented_mutations:
        pytest.fail(
            f"\n[FATAL ERROR]: Architectural Drift Detected!\n"
            f"Source Rules Violation: The data model in "
            f"'internal/schemas/order.py' contains properties "
            f"{list(undocumented_mutations)} that do not exist in "
            f"'order-spec.yaml'.\n\n"
            f"Synchronized Cycles Policy requires specifications "
            f"to be modified FIRST.\n"
            f"Build terminated."
        )

    if missing_implementations:
        pytest.fail(
            f"\n[FATAL ERROR]: Incomplete Implementation!\n"
            f"Code missing schema fields: {list(missing_implementations)}"
        )