import DESops as d
from random import random, sample


def gen_erdos_renyi(num_states=None, state_names=None,
                    prob_degree=None, degree_out=True, degree=None,
                    prob_alt=None,
                    num_events=None, events=None, prob_event=None,
                    num_init_states=None, prob_init=None,
                    num_marked_states=None, prob_marked=None):
    """
    """

    assert num_states is None or state_names is None
    assert num_states is not None or state_names is not None
    if state_names is None:
        state_names = [str(i) for i in range(num_states)]
    else:
        num_states = len(state_names)

    assert prob_degree is None or degree is None
    assert prob_degree is not None or degree is not None
    if prob_degree is None:
        # set to dirac distribution at degree
        pass

    if prob_alt is None:
        # set to uniform distribution
        pass


    assert prob_out is not None or prob_in is not None


    if events:
        events = set(events)
    else:
        events = set(range(num_events))

    while True:
        edges = list(zip(*[((q, qp), e) for q in range(num_states)
                           for qp in range(num_states)
                           for e in events if random() < trans_prob]))

        if num_init_states:
            # if number of initial states is specified, they are always the lowest index states
            init = list(range(num_init_states))
        else:
            init = [s for s in range(num_states) if random() < init_prob]
        if num_marked_states:
            marked = sample(list(range(num_states)), num_marked_states)
        else:
            marked = [s for s in range(num_states) if random() < marked_prob]

        g = d.NFA()
        g.events = events
        g.add_vertices(num_states)
        g.vs['init'] = False
        g.vs.select(init)['init'] = True
        g.vs['marked'] = False
        g.vs.select(marked)['marked'] = True
        if edges:
            g.add_edges(edges[0], edges[1])
        yield g
