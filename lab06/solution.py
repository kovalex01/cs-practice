def count_by_extension(paths) -> dict:
    list={}
    for x in paths:
        if x.count('.')==1:
            name, r= x.rsplit('.',1)
        else:
            name = x
            r = ""
        print(name, "123",  r)
        list[r] = list.get(r, 0) + 1
    return list
def deepest_path(paths):
    paths = sorted(paths)
    mx = 0
    v=''
    for x in paths:
        mx = max(mx, x.count('/'))
    for x in paths:
        if x.count('/')==mx:
            v=x
            break
    return v
def human_size(x):


paths = ["docs/report.PDF", "notes.txt", "docs/img/logo.png", "Makefile"]

#print(count_by_extension(paths))
print(deepest_path(paths))