from player_trend_alert_router import TrendSignal, route_alert
def test_routes_high_confidence_signal_to_slack():
    result = route_alert(TrendSignal("Judge", "strikeouts", .5, 12, .9, ["analyst"]))
    assert result.priority == "high"
    assert "slack" in result.channels
def test_suppresses_weak_signal():
    assert route_alert(TrendSignal("Judge", "hits", .8, 2, .9, ["analyst"])).decision == "suppress"
