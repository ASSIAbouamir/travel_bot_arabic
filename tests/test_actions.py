"""Tests des actions, sans modèle entraîné."""

from rasa_sdk import Tracker
from rasa_sdk.executor import CollectingDispatcher

from actions.actions import ActionConfirmReservation, ActionSearchFlights, ActionSearchHotels, ValidateFlightForm


def tracker(slots, events=()):
    return Tracker("test", slots, {}, list(events), False, None, {}, "action_listen")


def slot(name, value):
    return {"event": "slot", "name": name, "value": value}


def test_search_flights_lists_three_options():
    dispatcher = CollectingDispatcher()
    events = ActionSearchFlights().run(dispatcher, tracker({"ville_depart": "الرياض"}), {})
    assert sum("الخيار" in m["text"] and "السعر" in m["text"] for m in dispatcher.messages) == 3
    assert events[0]["value"] == "vol"


def test_search_hotels_sets_the_reservation_type():
    assert ActionSearchHotels().run(CollectingDispatcher(), tracker({}), {})[0]["value"] == "hotel"


def test_confirmation_depends_on_the_reservation_type():
    texts = set()
    for kind in ("vol", "hotel", None):
        dispatcher = CollectingDispatcher()
        ActionConfirmReservation().run(dispatcher, tracker({"type_reservation": kind}), {})
        texts.add(dispatcher.messages[0]["text"])
    assert len(texts) == 3


def test_return_date_does_not_replace_the_departure_date():
    events = [{"event": "user"}, slot("date_depart", "10 يونيو"), {"event": "user"}, slot("date_depart", "20 يونيو")]
    t = tracker({"requested_slot": "date_retour"}, events)
    result = ValidateFlightForm().validate_date_depart("20 يونيو", CollectingDispatcher(), t, {})
    assert result == {"date_depart": "10 يونيو"}


def test_departure_date_does_not_fill_the_return_date():
    events = [{"event": "user"}, slot("date_retour", "10 يونيو")]
    t = tracker({"requested_slot": "date_depart"}, events)
    result = ValidateFlightForm().validate_date_retour("10 يونيو", CollectingDispatcher(), t, {})
    assert result == {"date_retour": None}
