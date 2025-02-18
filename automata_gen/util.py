
def rename_events(g, event_map):
    """
    Rename the events of an automaton according to a given dictionary or map.
    """
    g.es['label'] = [event_map.get(e['label']) for e in g.es]
    g.generate_out()
    g.events = {event_map[event] for event in g.events}


def stringify_automaton(g):
    g.vs['name'] = [str(i) for i in g.vs.indices]  # ensure state names are strings
    event_map = {e: str(e) for e in g.events}
    rename_events(g, event_map)  # ensure event names are strings
    g.Euc = {str(e) for e in g.Euc}  # set uncontrollable events
    g.Euo = {str(e) for e in g.Euo}  # set unobservable events