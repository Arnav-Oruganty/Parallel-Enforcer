from src.enforcer import state, DFA

# define all the properties here
def co_safety1(alphabet):
    q0 = state('q0')
    q1 = state('q1')
    q2 = state('q2')
    trap = state('T')

    for a in alphabet:
        q0.transit[a] = q1 if a == 'a' or a == 'c' else trap

        if a == 'b' or a == 'c':
            q1.transit[a] = q2
        elif a == 'a':
            q1.transit[a] = q1

        q2.transit[a] = q2
        trap.transit[a] = trap

    d = lambda s, a: s.transit[a]
    F = lambda s: s.name == 'q2'

    return DFA("P1", alphabet, [q0,q1,q2,trap], q0, F, d, [q2])

def co_safety2(alphabet):
    q0 = state('q0')
    q1 = state('q1')
    q2 = state('q2')
    trap = state('T')

    for a in alphabet:
        q0.transit[a] = q1 if a == 'a' or a == 'c' else trap

        if a == 'a' or a == 'c':
            q1.transit[a] = q1
        elif a == 'b':
            q1.transit[a] = q2

        q2.transit[a] = q2
        trap.transit[a] = trap

    d = lambda s, a: s.transit[a]
    F = lambda s: s.name == 'q2'

    return DFA("P1", alphabet, [q0,q1,q2,trap], q0, F, d, [q2])

def co_safety3(alphabet):
    q0 = state('q0')
    q1 = state('q1')
    q2 = state('q2')
    trap = state('T')

    for a in alphabet:
        q0.transit[a] = q1 if a == 'a' or a == 'c' else trap

        if a == 'a' or a == 'b':
            q1.transit[a] = q1
        elif a == 'c':
            q1.transit[a] = q2

        q2.transit[a] = q2
        trap.transit[a] = trap

    d = lambda s, a: s.transit[a]
    F = lambda s: s.name == 'q2'

    return DFA("P1", alphabet, [q0,q1,q2,trap], q0, F, d, [q2])

def co_safety4(alphabet):
    q0 = state('q0')
    q1 = state('q1')
    q2 = state('q2')
    trap = state('T')

    for a in alphabet:
        if a == 'a':
            q0.transit[a] = q1
        elif a == 'c':
            q0.transit[a] = q0
        else:
            q0.transit[a] = trap

        if a == 'a' or a == 'c':
            q1.transit[a] = q1
        elif a == 'b':
            q1.transit[a] = q2

        q2.transit[a] = q2
        trap.transit[a] = trap

    d = lambda s, a: s.transit[a]
    F = lambda s: s.name == 'q2'

    return DFA("P1", alphabet, [q0,q1,q2,trap], q0, F, d, [q2])

def co_safety5(alphabet):
    q0 = state('q0')
    q1 = state('q1')
    q2 = state('q2')
    trap = state('T')

    for a in alphabet:
        if a == 'c':
            q0.transit[a] = q1
        elif a == 'a':
            q0.transit[a] = q0
        else:
            q0.transit[a] = trap

        if a == 'a' or a == 'c':
            q1.transit[a] = q1
        elif a == 'b':
            q1.transit[a] = q2

        q2.transit[a] = q2
        trap.transit[a] = trap

    d = lambda s, a: s.transit[a]
    F = lambda s: s.name == 'q2'

    return DFA("P1", alphabet, [q0,q1,q2,trap], q0, F, d, [q0,q1,q2])

def safety1(alphabet):
    q0 = state('q0')
    q1 = state('q1')
    q2 = state('q2')
    trap = state('T')

    for a in alphabet:
        q0.transit[a] = q1 if a == 'a' or a == 'c' else trap

        if a == 'b' or a == 'c':
            q1.transit[a] = q2
        elif a == 'a':
            q1.transit[a] = q1

        q2.transit[a] = q2
        trap.transit[a] = trap

    d = lambda s, a: s.transit[a]
    F = lambda s: s.name in ['q0', 'q1', 'q2']

    return DFA("P1", alphabet, [q0,q1,q2,trap], q0, F, d, [q0,q1,q2])

def safety2(alphabet):
    q0 = state('q0')
    q1 = state('q1')
    q2 = state('q2')
    trap = state('T')

    for a in alphabet:
        q0.transit[a] = q1 if a == 'a' or a == 'c' else trap

        if a == 'a' or a == 'c':
            q1.transit[a] = q1
        elif a == 'b':
            q1.transit[a] = q2

        q2.transit[a] = q2
        trap.transit[a] = trap

    d = lambda s, a: s.transit[a]
    F = lambda s: s.name in ['q0', 'q1', 'q2']

    return DFA("P1", alphabet, [q0,q1,q2,trap], q0, F, d, [q0,q1,q2])

def safety3(alphabet):
    q0 = state('q0')
    q1 = state('q1')
    q2 = state('q2')
    trap = state('T')

    for a in alphabet:
        if a == 'a':
            q0.transit[a] = q1
        elif a == 'c':
            q0.transit[a] = q0
        else:
            q0.transit[a] = trap

        if a == 'a' or a == 'c':
            q1.transit[a] = q1
        elif a == 'b':
            q1.transit[a] = q2

        q2.transit[a] = q2
        trap.transit[a] = trap

    d = lambda s, a: s.transit[a]
    F = lambda s: s.name in ['q0', 'q1', 'q2']

    return DFA("P1", alphabet, [q0,q1,q2,trap], q0, F, d, [q0,q1,q2])

def safety4(alphabet):
    q0 = state('q0')
    q1 = state('q1')
    q2 = state('q2')
    trap = state('T')

    for a in alphabet:
        if a == 'c':
            q0.transit[a] = q1
        elif a == 'a':
            q0.transit[a] = q0
        else:
            q0.transit[a] = trap

        if a == 'a' or a == 'c':
            q1.transit[a] = q1
        elif a == 'b':
            q1.transit[a] = q2

        q2.transit[a] = q2
        trap.transit[a] = trap

    d = lambda s, a: s.transit[a]
    F = lambda s: s.name in ['q0', 'q1', 'q2']

    return DFA("P1", alphabet, [q0,q1,q2,trap], q0, F, d, [q0,q1,q2])

def safety5(alphabet):
    q0 = state('q0')
    q1 = state('q1')
    q2 = state('q2')
    trap = state('T')

    for a in alphabet:
        if a == 'c':
            q0.transit[a] = q1
        elif a == 'a':
            q0.transit[a] = q0
        else:
            q0.transit[a] = trap

        if a == 'a' or a == 'b':
            q1.transit[a] = q1
        elif a == 'c':
            q1.transit[a] = q2

        q2.transit[a] = q2
        trap.transit[a] = trap

    d = lambda s, a: s.transit[a]
    F = lambda s: s.name in ['q0', 'q1', 'q2']

    return DFA("P1", alphabet, [q0,q1,q2,trap], q0, F, d, [q0,q1,q2])

def get_all_properties(alphabet):
    return [
        co_safety1(alphabet),
        co_safety2(alphabet),
        co_safety3(alphabet),
        co_safety4(alphabet),
        co_safety5(alphabet),

        safety1(alphabet),
        safety2(alphabet),
        safety3(alphabet),
        safety4(alphabet),
        safety5(alphabet)
    ]