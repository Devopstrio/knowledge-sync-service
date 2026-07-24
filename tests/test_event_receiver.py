from src.cdc.event_receiver import CDCEventReceiver

def test_event_receiver_valid():
    receiver = CDCEventReceiver()
    res = receiver.process_incoming_event("slack", "UPDATE", "doc-1", "content")
    assert res["status"] == "CDC_EVENT_ACCEPTED"
    assert res["event_type"] == "UPDATE"

def test_event_receiver_invalid():
    receiver = CDCEventReceiver()
    res = receiver.process_incoming_event("slack", "INVALID_EVENT", "doc-1", "content")
    assert res["status"] == "ERROR"
