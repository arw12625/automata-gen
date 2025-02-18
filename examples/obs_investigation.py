"""
This file seeks to find an example of an automaton whose shortest non-opaque string is much larger than a minimal attack
"""
from automata_gen.erdos_renyi import gen_erdos_renyi
from automata_gen.desops_gen import gen_desops
from automata_gen.filter import filter_gen
from automata_gen.util import rename_events

import DESops as d
from DESops.opacity.bisimulation import construct_bisimulation as bisim
from DESops.basic_operations.construct_reverse import reverse
from DESops.basic_operations.composition import observer

from random import sample, random
import math

def gen_observer(num_states, num_obs, num_unobs, max_trans_per_state=None, mean_trans_per_state=None):
    if mean_trans_per_state is None:
        event_distribution = None
    else:
        event_distribution = trunc_poiss_dist(mean_trans_per_state)
    gen = gen_desops(num_states=num_states, num_events=num_obs + num_unobs, max_trans_per_state=max_trans_per_state, event_distribution=event_distribution)

    # You can use this line in combination with one of the above generators
    # to ensure automata are accessible/coaccessible and that they have nonempty initial/marked state sets
    # This may change the number of states in the automata
    gen = filter_gen(gen, accessible=True, coaccessible=False, ensure_nonempty_init=True, ensure_nonempty_marked=True)

    g = next(gen)  # generate an automaton
    g.vs['name'] = [str(i) for i in g.vs.indices]  # ensure state names are strings
    g.Euo = set(sample(list(g.events), num_unobs))
    
    g_obs = d.composition.observer(g)
    g_obs.vs['name'] = [str(i) for i in g.vs.indices]  # ensure state names are strings
    
    return g, g_obs


def find_num_trans_per_state(g_obs):
    return [len(e_list) for v, e_list in enumerate(g_obs.vs['out'])]

def find_total_states(g_obs):
    return [v for v, e_list in enumerate(g_obs.vs['out']) if len(e_list) == len(g_obs.events)]

def minimize(g):
    euo = g.Euo
    gc = g.copy()
    gc.Euo = set()
    g = observer(reverse(observer(reverse(gc))))
    g.Euo = euo
    return g

def print_table_dict(names, data):
    names = [''] + names
    f_str = '{:<10} ' * len(names)
    print(f_str.format(*names))
    for k, v in data.items():
        print(f_str.format(k, *v))


def poisson_pdf(param, num):
    return math.pow(param, num) * math.exp(-param) / math.factorial(num)


def poisson_randint(param):
    r = random()
    i = -1
    while r >= 0:
        i += 1
        r -= poisson_pdf(param, i)
    return i
    

def trunc_poiss_dist(param):
    def rand_int(min_val, max_val):
        ri = poisson_randint(param)
        ri = max(min(ri, max_val), min_val)
        return ri
    return rand_int

# This is the code that is executed when the file is run
if __name__ == "__main__":
    g, g_obs = gen_observer(num_states=100, num_obs=3, num_unobs=3, max_trans_per_state=None,
    mean_trans_per_state=3)
    g_min = minimize(g)
    g_obs_min = minimize(g_obs)
    def data_func(h):
        return (h.vcount(), round(sum(find_num_trans_per_state(h)) / h.vcount(), 3))
    data = {"Orig": [*data_func(g), *data_func(g_obs)],
            "Min": [*data_func(g_min), *data_func(g_obs_min)]
            }
    names = ['Gen #v', 'Gen #e', 'Obs #v', 'Obs #e']
    
    print_table_dict(names, data)
        
    
