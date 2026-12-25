from agent import analyse, build_db, keyword_parse, merge, search
from data import FRAMES

def run(frames=FRAMES):
    return analyse(frames, [keyword_parse(f[3]) for f in frames])

def rules(alerts):
    return [a["rule"] for a in alerts]

def test_truck_logged():
    events, _ = run()
    assert len(search(build_db(events), "F150")) == 4

def test_midnight_alerts():
    _, alerts = run()
    assert {"night person", "loitering", "manipulation"} <= set(rules(alerts))

def test_noon_person_is_fine():
    _, alerts = run([("2026-12-24 12:00", "porch", 80, "Person at porch")])
    assert alerts == []

def test_loitering_across_midnight():
    f = [(t, "main gate", 80, "Person at gate") for t in
         ("2026-12-24 23:59", "2026-12-25 00:00", "2026-12-25 00:01")]
    assert rules(run(f)[1]).count("loitering") == 1

def test_model_cannot_hide_person():
    assert merge("Person at gate", {"object": "none"})["object"] == "person"

def test_repeat_visit():
    assert "repeat" in rules(run()[1])
