"""Stream the exact two residue tables used by the finite triangle."""
from eight_uniform import tables


def emit():
    for r in [1,3]:
        rows=tables(r)
        assert set(rows)==set(range(9))
        for i,p in rows.items():
            for (j,v,k),c in p.items():
                print(r,i,j,v,k,c)


if __name__=='__main__':emit()
