import pytest
import mobile.darkmode as mod

CASES = [
    ("drk_scroll_anchor", (1,)),
    ("drk_resource_key", (1,)),
    ("drk_player_reuse", (1,)),
    ("drk_chart_palette", (1,)),
    ("drk_anim_serial", (1,)),
    ("drk_config_persist", (1,)),
    ("load_darkmode", (1,)),
    ("build_darkmode", (1,)),
    ("render_darkmode", (1,)),
    ("validate_darkmode", (1,)),
    ("metrics_darkmode", (1,)),
    ("audit_darkmode", (1,)),
    ("fallback_darkmode", (1,)),
    ("determinism_darkmode", (1,)),
    ("replay_darkmode", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
