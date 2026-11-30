def merge(l1, l2):
    # sorted arrays only!
    i = 0
    j = 0
    ret = []
    l1size = len(l1)
    l2size = len(l2)
    while (i < l1size and j < l2size):
        if l1[i] < l2[j]:
            ret.append(l1[i])
            i += 1
        else:
            ret.append(l2[j])
            j += 1
    for k in range(i, l1size):
        ret.append(l1[k])
    for k in range(j, l2size):
        ret.append(l2[k])
    return ret

def bin_ins_search(l, n):
    lsize = len(l)
    k = lsize//2
    incr = lsize//4
    if incr == 0:
        incr = 1
    while (True):
        if l[k] == n:
            return k
        elif l[k] < n:
            try:
                if l[k+1] > n:

                    return k+1
            except:
                return k+2
            k += incr
            if incr > 1:
                incr //= 2
        else:
            try:
                if l[k-1] < n:
                    return k
            except:
                return 0
            k -= incr
            if incr > 1:
                incr //= 2


def ins_sort(l):
    for i in range(0, len(l)-1):
        if l[i] > l[i+1]:
            l.insert(bin_ins_search(l[:i+1], l[i+1]), l[i+1])
            l.pop(i+2)
    return l
def calc_minrun(n):
    x = 0
    while n >= 64:
        x |= n & 1
        n >>= 1
    return n + x

def Reverse(l, a, b):
    return l[0:a] + l[b-1:a-1:-1] + l[b:]

def timsort(l):
    lsize = len(l)
    runs = []
    runs_ind = [0]
    minrun = calc_minrun(lsize)
    size = 0
    start = 0
    increase = True
    for i in range(lsize-1):
        size += 1
        if l[i] <= l[i+1]:
            if not increase:
                increase = True
                l = Reverse(l, start, i+1)
                if size >= minrun:
                    runs_ind.append(i)
                    size = 0
        else:
            if increase:
                start = i+1
                increase = False
                if size >= minrun:
                    runs_ind.append(i)
                    size = 0

    if not increase:
        l = Reverse(l, start, lsize)
        if start == 1:
            l.append(l.pop(0))

    runs_ind.append(-1)
    for i in range(1, len(runs_ind)):
        if i == len(runs_ind) - 1:
            runs.append(l[runs_ind[i - 1]:])
        else:
            runs.append(l[runs_ind[i-1]:runs_ind[i]])



    for i in range(len(runs)):
        runs[i] = ins_sort(runs[i])
    temp = []
    k = len(runs)

    while (k > 1):
        for i in range(0, len(runs), 2):
            try:
                temp.append(merge(runs[i], runs[i+1]))
                k -= 1
            except:
                temp.append(runs[-1])
        runs = temp
        temp = []
    return runs[0]

def sortcheck(l):
    for i in range(1, len(l)):
        if l[i-1] > l[i]:
            return False
    return True



