#!/usr/bin/env python3
"""Three 4-tile additive pattern database tables with min-cost matching heuristic."""
import base64, zlib, sys, os
_PK_P0 = 'eNrtm+tu5DAIRreTy9ynu/v+D7t0Gsn4c1T2L+FIUeVaQO0AbpA56zJP53WZL/bj+vVjnk6rm7NfP/yc/XqyH5ONZvt18bq3zUBgz+uuXve+GQjsed2z131sBgJ7XvfyH/v95efs1w95B6nfX7zfk+13sjXP9neX2bZ/srnJ5mabW+L9Nl37k0uvu6zxfpuuLXftdddzvN+ma+4+97rni/pD/av71fWrP0Z7vbyuf8cfYq+X1/XvxLPY6+X92MSv2fPX6z43A4E9r3tdOf9S52+836Zr7h7i/wD5q/Es9np5PzbxW/b89bqvzUBgz+veOP9y52+836Zr7h7i/wD5q/Es9np5Pzbxe/b89bqfm4HAnte9c/7lzt94v03X3D3E/wHyV+NZ7PXyfmziD+pfWZ+NLeQnC9vZQm+xz98PP2fl8MnmJpubbW6sf52uhd66Y6/prjvfz07Xwva8Y6/pnnf+/zpdC/nLjr2me3nXv71/h/1Ott/Z1rzY310XK4cne2Z7lum7/g3eX9O1UF473e/v5+D9NV0L5XOn+/3/N3h/TddC/9Lp2sRQ74t/db+6/qFeEP+qvK5/+N4Q/6q8rn+IZ/WvyPuxPTfq39z5O+zX6dq/u+uOvaZ7fde/qfM3fn9N18J9iP8D5G8fz+pfkfdje+7Uv7nzd9iv073bxI69pnt717+p8zd+f03Xwn2I/wPkbx/P6l+R92N7HtS/ufN32K/TfdjEjr2me3/Xv6nzN35/TdfCfYj/A+RvH8/qX5H3Y3ue3P9Wr3/Fv7LfaP2Df0U+Wv/gX5GP1j/4V+Sj80fjOar3df0az5G8rl/jOZLX9Q/xHMjrecL9b/X6N3f+Dv4V+ej7IX/+SjwH8vo9wP1v9fo3d/4O/hX56Ps/f/5KPAfy+v3P/W/1+jd3/g7+FXk/tnDfqX+z56/EcyDvx/a8qvc/V7//rV7/Vv/+r97/XP3+t3r8V//+r97/XP3+t3r8V//+p/+5+v1v7fjPvn6N50jej+35pP+P/mf4X/hf+v84/+B/4X/hfzn/4H/r1L/Z89fr/t4MBPa87oPzL3f+xvttuo+vfgCtl/Pnr8az2Ovl/djEn9S/8L/wv/C/1L/wv/C/8L/wv/C/8L917n+pf3Pn77Bfp/u0iR17Tffxrn9T52/8/n7u/z9A/vbxrP4N+x/gf+F/4X/hf+F/4X/hf+F/4X/hf+F/q/Q/c/9bvf7Nnb+Df0Xejy3c6f+X/n/4X/hf+F/4X/hf+F/4X/hf+F/4X/jfUvxv9f7n4ve/teM/+/o1niN5P7bnN/1/9D/D/8L/0v/H+Qf/C/8L/8v5B/9bp/7Nnr9e989mILDndZ+cf7nzN95v031+9QNovZw/fzWexV4v78cm/qL+hf+F/4X/pf6F/4X/hf+F/4X/hf+tc/9L/Zs7f4f9Ot2XTezYa7rPd/2bOn/j9/dz//8B8rePZ/Vv2P8A/wv/C/8L/wv/C/8L/wv/C/8L/wv/W6X/mfvf6vVv7vwd/CvyfmzhTv+/9P/D/8L/wv/C/8L/wv/C/8L/wv/C/8L/luJ/q/c/F7//rR3/2dev8RzJ+7E9f+j/o/8Z/hf+l/4/zj/4X/hf+F/OP/jfOvVv9vz1un83A4E9r/vi/Mudv/F+m+7rqx9A6+X8+avxLPZ6eT828U/qX/hf+F/4X+pf+F/4X/hf+F/4X/jfOve/1L+583fYr9P9tIkde0339a5/U+dv/P5+7v8/QP728az+Dfsf4H/hf+F/4X/hf+F/4X/hf+F/4X/hf6v0P3P/W73+zZ2/g39F3o8t3On/l/5/+F/4X/hf+F/4X/hf+F/4X/hf+F/431L8b/X+5+L3v7XjP/v6NZ4jeT+25+8/I4kEeQ=='
_PK_P1 = 'eNrtnduO4zAIhqennDqd93/chSbMNjhad8UFlfiktE1dgw0G/yEx7jJPoxzDIm93edNzOW5WpudyXK1MPgb5qmVab3yj/lWOi5UprXy9Go8l2L7SGO23vL3Bb3zp+xTt/xv1L3KcrUxp5evFeGTrr9/ecNNe6+f6622Q5rVM+Dx12ZH3JvJq2cpDaUX8q/GItt+XdxyMdv11GP/2fS141YfXr2/P07f19+Pr5T3QX6h9b88tPy+v9tlopxn7j/X/jfpnOU5WprTy9Ww8svUX9d++vFeRV8tWHkor4l+MR/b8EfXftv5+fL28B/pLnT8W8J/5D/wvi/9R/8n2X6Ux2oe8vcFveun7zPwX859s/+3LO41Gu/66t/+o/3zA9fvOnlt+Xl7ts9E+zQX8e/1dXlpJP6eNQBu1MjVoBTX9HMYD/GvrX1VoK1NavSg2HtH2G3nlZbTzpgDHb/zt+6qeTv/HQWFLP7Vzcj5e1KbVLlf8249vI+9w08te46G0Z8XEjUe0/b7+ptFoVTlK89t3KWj81enXt+fpG7x34+vlPdBfqP1mvnDj28irfTZa8X/i35j/9u1f4l/VwVamtGfVwcYje/6I+m8zvo28N5FXy1YeSnvSmHjjkT1/RP23iffd+Hp5D/SXOn+A/+A/+F8X/4l/Y/6T7b+NvPIy2mVTgOM3/fZ9VU/If7L9t6+/eTJaVY63/6j/fMD1+z7ed+PbyKt9Ntp5uXP/tzr+Of269nr0zfg6efv6i7XfjK+r3/N/b089f/X03p57eH+gv1D73p579b3/8/y3evwb899mfJ28ff3lzh9R//X23Iv3D/SXOn+A/+A/+F8X/3n+Wz3+jflPtv824+vq68vOxdwb+4/6T/71+96eu/G+0pjvL/fv6uufqt//rY5/1f2/+vrn6s9/q8e/3P8D/8F/8L8q/ldf/1z9+S/xb/T6Odt/nT136j9ptnM5Hqz/Y/0z+b9141/sP9b/N+qf5PiyMqWVryfjka2/qP/25b2IvFq28lBaEf9sPLLnj6j/tvX34+vlPdBf6vwB/jP/gf/s/8H6f+Y/9v+od/8b/CP/l/zfus9/iX9j/tu3f4l/VQdbmdKeVAcbj+z5I+q/zfg28l5FXi1beSjtl8bEG4/s+SPqv02878bXy3ugv9T5A/wH/8F/9v8g/mX/D/b/qLf+i/u/5P+S/1t3/TPPf6vHvzH/bcbXydvXX+78EfVfb8+9eP9Af6nzB/gP/oP/7P/B/h/s/8H+HxXzn8j/Jf+X/N+q/l99/XP157/V41/u/4H/4D/4z/4f7P/B/h/s/1Ft/wPyf1j/RP5PXfzD/ln/TP4v+b/gP/Mf+F8P/6P+k+2/SmO0D3l7g99uv0Dmv/L//1B6/0vwj/wf8n/q3v8l/iX/l/xf8n/Bf/Af/K+H/8S/Mf/J9t9G3kXXua+0y6YAx2/3/wD8/2Ht/3/g/i/5P+T/lF7/R/4v+b/k/5L/C/6D/+B/Mfzn+W/1+DfmP9n+24yvq68vOxdzZ/1/8/+H5P+Q/0P+T1X/J/+X/F/yf8n/Bf/Bf/C/Hv5XX/9c/fkv8W/0+jnbf509d+o/aSz3//79IP+H9U/k/9TFP+yf9c/k/5L/C/4z/4H/9fA/6j/Z/qs0Rvsjb2/wm1/6vjD/xfwn23/78s6T0S7bggiX/x7ynw+4ft/Zc8vPy/tcM7HRPs0F/CP/h/yfovd/iX/J/yX/l/xf8B/8B//r4T/xb8x/sv23kfeu69xX2vumAMdv/u37crD/23/6T7b/9vX37/X/Uf/5gOv3fbzvxre7HoD7v+T/kP9Tef0f+b/k/5L/S/4v+A/+g//8/1e157/F49+Y/2T7bzO+rr6+7FzMnfX/bv0/+T/k/5D/U9f/yf8l/5f8X/J/wX/wH/yvh//V1z9Xf/5L/Bu9fs72X2fPnfpPGsv9/378/AEiwwRb'
_PK_P2 = 'eNrtnduO4yAMhmd6SE8z8/6Pu/5DWCkGlVRc+MKfNiuIhce1sfPXAdO/35+XXU+7Hmpr36672tq366bW/j+teditaI8D49e+XYvaymu3ot0PjF/7dl3VVl67Fe02Kz/68x8Yv/btuqitvHYr2jIrf8z/NH0fxiPa+u9p/YexivYYyyu8Nn5RW3lNvGj3sb6F18Zf1VZeU1+026x8789+fr2+NvxVaWrb8Xv7enn+77Xj9/Pr9e3Yb0o+/h/7+Q+MX/t2ndVWXrsV7TorPzp+x/oWXht/UVt5TX3Rlln50fHbjt/Pr9e3Y78p+fh/7Oc/MH7t23VSW3ntVrTLrPzo+B3rW3ht/Flt5TX1RbvOyo+O33b8fn69vh37TckH/3n+gf958Z/4d/xGeFpHiaDa2pdjPEqC+JQTyJBqG3nt+LWviblvCaV4NTG3eyd+2vFrX45x2xxSvHKMpWe/D+WP+V9P/REx3jeC0mCFwq3kv4PPX3j1wW8bQbxyxaXEz35+G30Lrzx52QjiVShclyP2ey+/iX83v15fu/2ptPv6LsDFn7Ovl+f/XhOvbn69vh37TckH/2Ljd+z/pa8vhsv2QBevvhhee/b7UH50/Dbz2+hbeIWE140gXn0VvlyP2O+9/Oj4bfDeza/Xt2O/Kfnkv7HxO/b/0r/IBtsXQvGeZYOe/T6UHx2/zfw2+hZeZcKXjSDek3LiyxH7vZcfHb9Nvu/m1+vbsd+UfPAf/Af/8+I/67/Z8183v05fS3dflfYoL0Rc/uvs6+SN7NfMr9N3bL85+d6fR/m+3f5W2to6fxo9L/zf8/48iteO/abk8/43O/7Fxm8zv07fsf3m5EfHr/fnEd537Dcln/Xf7PlvbPw28+v0HdtvTn50/Hp/HuX7HftNyQf/wX/wPy/+Z9//nH39N3v+6/15pK/d/lXa2gbbb1Z+9v1P2d//Zse/7M+/7Pufs6//Zs9/ef8H/oP/4H9W/Gf/P/ufqP+h/hf/Z/8z9b/58l/8P/bzHxi/9u36Vlt57Va086z86Pgd61t4bfxJbeU19UW7zMqPjt92/H5+vb4d+03JB/95/oH/efGf+Kf+h/of6n/BP+p/qf/Nt/5L/hsbv2P/L/2zbLB9IRTvSTbo2e9D+dHx28xvo2/hVSZ83gji/VZOfD5iv/fyo+O3yffd/Hp9O/abkg/+g//gf178Z/2X+h/qf6j/pf6X+l/qf/Ptf2b9N3v+Gxu/zfw6fcf2m5MfHb/en0f5fsd+U/LBf/Af/M+L/9T/UP9D/Q/1v9T/Uv9L/W++51/2/c/Z13+z57+8/wP/wX/wPyv+s/+f/U/U/1D/i/+z/5n633z5L/4f+/kPjF/7dn2prbx2K9ppVn50/I71Lbw2/ltt5TX1RTvPyo+O33b8fn69vh37TckH/3n+gf958Z/4p/6H+h/qf8E/6n+p/823/kv+Gxu/Y/8v/ZNssH0hFO+3bNCz34fyo+O3md9G38KrTPi0EcT7pZz4dMR+7+VHx2+T77v59fp27DclH/wH/8H/vPjP+i/1P9T/UP9L/S/1v9T/5tv/zPpv9vw3Nn6b+XX6ju03Jz86fr0/j/L9jv2m5IP/4D/4nxf/qf+h/of6H+p/qf+l/pf633zPv+z7n7Ov/2bPf3n/B/6D/+B/Vvz//Xn9PwNA7YHzAHbnBUafHzArn/MP0v/+Q+rzL/F/6p84/4PzP/B/9j9T/5sv/wX/ef6B/3nxn/h3/EaoZwCU0+Gb8wB2vw8QfX7ArHx+/zD37z+Af5z/wfkfnP9B/kv9L/W/+dZ/wX/wH/zPi/+s/2bPf938On31k3eVtv1cnv/9udDzA2blZ9//z/tfzv/g/A/O/6D+l/pf6n/z7X8G/8F/8D8v/mff/5x9/Td7/uv9eaSv3f5W2toG229WPud/cP4H539w/gf1v9T/Uv+b8v0f+A/+g/9J8f8fIvsEWw=='
# Decompress tables at import time
_TABLES = {}
for _pn in ('P0', 'P1', 'P2'):
    _compressed = globals()[f'_PK_{_pn}']
    _TABLES[_pn] = zlib.decompress(base64.b64decode(_compressed))

_PART_TILES = ((1, 2, 3, 4), (5, 6, 7, 8), (9, 10, 11, 12))

_NEIGHBORS = (
    [1, 4],
    [0, 2, 5],
    [1, 3],
    [2, 6],
    [0, 5, 9],
    [1, 4, 7, 8],
    [4, 6, 10],
    [5, 7, 11],
    [3, 8, 12],
    [2, 7, 13],
    [6, 9, 14],
    [7, 10, 15],
    [8, 13],
    [9, 12, 14],
    [10, 11, 15],
    [11, 12, 14]
)

_GOAL = tuple(range(16))


def _table_cost(pos_map):
    total = 0
    for part_idx in range(3):
        tiles_in_part = _PART_TILES[part_idx]
        index = 0
        bases = 1
        for t in tiles_in_part:
            p = pos_map[t]
            index += p * bases
            bases *= 16
        total += _TABLES['P' + str(part_idx)][index]
    return total


def solve_board(board):
    blank = board.index(0)
    pos = [0] * 16
    for i in range(16):
        pos[board[i]] = i
    h = _table_cost(pos)
    if h == 0:
        return 0
    LIMIT_START = h
    best_upper = float('inf')
    result = [None]

    def search(limit, bpos, prev_pos, depth):
        nonlocal best_upper
        if result[0] is not None:
            return
        if depth == limit:
            u = _table_cost(pos)
            if u > 0 and depth + u < best_upper:
                best_upper = depth + u
            return
        f_val = depth + _table_cost(pos)
        if f_val > limit:
            u = _table_cost(pos)
            if depth + u < best_upper:
                best_upper = min(best_upper, depth + u)
            return
        for nb in _NEIGHBORS[bpos]:
            if prev_pos == nb and depth > 0:
                continue
            swapped_tile = board[nb]
            board[bpos], board[nb] = board[nb], board[bpos]
            pos[swapped_tile] = bpos
            search(limit, nb, bpos, depth + 1)
            if result[0] is not None:
                return
            board[nb], board[bpos] = board[bpos], board[nb]
            pos[swapped_tile] = nb

    LIMIT = LIMIT_START
    while LIMIT <= 60 and result[0] is None:
        search(LIMIT, blank, -1, 0)
        if best_upper == float('inf'):
            break
        LIMIT = min(best_upper, LIMIT + (best_upper - LIMIT))
    return result[0] if result[0] is not None else -1


def main():
    inp_dir = '/input'
    out_dir = '/output'
    files = os.listdir(inp_dir)
    if not files:
        return
    input_path = os.path.join(inp_dir, files[0])
    with open(input_path, 'r') as fh:
        tokens = [int(x) for x in fh.read().split()]
    boards = []
    i = 0
    while i + 15 < len(tokens):
        boards.append(tokens[i:i+16])
        i += 16
    answers = []
    for board in boards:
        b = list(board)
        a = solve_board(b)
        answers.append(str(a))
    base = os.path.splitext(os.path.basename(input_path))[0]
    output_path = os.path.join(out_dir, base + '.out')
    with open(output_path, 'w') as fh:
        for a in answers:
            fh.write(a + chr(10))


if __name__ == '__main__':
    main()
