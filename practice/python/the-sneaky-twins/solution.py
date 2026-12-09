def find_marker_windows(sequence, marker):
  n_marker = len(marker)
  result = []
  for i in range(len(sequence) - n_marker + 1):
    slice = sorted(sequence[i: i+n_marker])
    if slice == sorted(marker):
      result.append(i)

  return result
