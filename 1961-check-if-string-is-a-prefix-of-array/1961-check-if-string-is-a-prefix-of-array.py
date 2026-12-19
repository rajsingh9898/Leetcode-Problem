class Solution:

  def isPrefixString(self, s: str, words: List[str]) -> bool:
    cur = []
    cur_len = 0
    target_len = len(s)

    for w in words:
      cur.append(w)
      cur_len += len(w)
      if cur_len == target_len:
        return "".join(cur) == s
      if cur_len > target_len:
        return False

    return False