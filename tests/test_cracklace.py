import pytest
import imaging.cracklace as mod

CASES = [
    ("crl_ridge_subpixel", (1,)),
    ("crl_curvature_pair", (1,)),
    ("crl_scale_norm", (1,)),
    ("crl_geometry_solve", (1,)),
    ("crl_id_generation", (1,)),
    ("crl_device_color", (1,)),
    ("load_cracklace", (1,)),
    ("build_cracklace", (1,)),
    ("render_cracklace", (1,)),
    ("validate_cracklace", (1,)),
    ("metrics_cracklace", (1,)),
    ("audit_cracklace", (1,)),
    ("fallback_cracklace", (1,)),
    ("determinism_cracklace", (1,)),
    ("replay_cracklace", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
