class Solution:
    def solveSudoku(self, board: List[List[str]]) -> None:
        m = n = 9
        rows = [0] * n
        cols = [0] * n
        boxes = [0] * n
        empty= []

        for i in range(m):
            for j in range(n):
                if board[i][j] == ".":
                    empty.append((i, j))
                else:
                    bit = 1 << (int(board[i][j]) - 1)
                    grp = (i // 3) * 3 + (j // 3)
                    rows[i] |= bit
                    cols[j] |= bit
                    boxes[grp] |= bit

        full_mask = (1 << n) - 1

        def btrk(rem: list[tuple[int, int]]) -> bool:
            if not rem:
                return True

            best_idx = -1
            best_mask = 0
            best_cnt = n + 1

            for idx, (r, c) in enumerate(rem):
                grp = (r // 3) * 3 + (c // 3)
                used = rows[r] | cols[c] | boxes[grp]
                cands = full_mask & ~used
                cnt = cands.bit_count()

                if cnt == 0:
                    return False
                if cnt < best_cnt:
                    best_cnt = cnt
                    best_mask = cands
                    best_idx = idx
                    if cnt == 1:
                        break

            r, c = rem[best_idx]
            grp = (r // 3) * 3 + (c // 3)
            nxt = rem[:best_idx] + rem[best_idx + 1 :]

            mask = best_mask
            while mask:
                lsb = mask & -mask
                num = str(lsb.bit_length())
                board[r][c] = num

                rows[r] |= lsb
                cols[c] |= lsb
                boxes[grp] |= lsb

                if btrk(nxt):
                    return True

                rows[r] ^= lsb
                cols[c] ^= lsb
                boxes[grp] ^= lsb
                board[r][c] = "."
                mask ^= lsb

            return False

        btrk(empty)