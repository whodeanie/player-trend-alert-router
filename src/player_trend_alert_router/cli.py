from .router import TrendSignal, route_alert
def main():
    print(route_alert(TrendSignal("Judge", "strikeouts", .5, 12, .9, ["analyst"]))); return 0
