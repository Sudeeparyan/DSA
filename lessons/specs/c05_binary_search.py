"""Binary Search."""

from lessons.engine.api import *  # noqa: F401,F403

OUTSIDE = "list(range(left)) + list(range(right + 1, len(nums)))"

lesson(
    "binary-search",
    pattern="Halve the search range",
    statement="""In an ascending list `nums` of unique numbers, locate the position of `target` in
    O(log n) time, or answer −1 when `target` is absent.""",
    args="nums=[2, 5, 8, 11, 14, 17, 20, 23, 26], target=17",
    expected=5,
    why="nums[5] is 17.",
    picture="""Picture looking up a word in a paper dictionary. You open it in the middle. If your word comes
    later in the alphabet, you ignore the whole first half; if it comes earlier, the whole second
    half. Each look throws away half of what is left, so even a list of a million words needs only
    about 20 looks.""",
    idea=[
        "Checking every element is O(n), but that ignores the fact that the array is sorted.",
        "Look at the **middle** element. If it is too small, the target cannot be in the left half at all; if it is too big, it cannot be in the right half.",
        "Either way, half of the remaining elements are discarded with one comparison. Repeating that leaves at most log₂ n steps.",
    ],
    views=[
        Arr("nums", ptrs=["left", "mid", "right"], tones={"dim": OUTSIDE, "cur": "mid"},
            rng=("left", "right", "the target can only be in here")),
        Vars("target"),
    ],
    notes=[
        ("left, right = 0, len(nums) - 1",
         "`left` and `right` mark the part of the array where the target could still be. At first that is everything."),
        ("mid = left + (right - left) // 2",
         "Look at the middle of that part: index {mid}, which holds **{nums[mid]}**."),
        ("return mid", "{nums[mid]} is the target. Found at index **{mid}**.", {"nums.good": "mid"}),
        ("left = mid + 1",
         "{nums[mid]} is **smaller** than {target}. The array is sorted, so the target cannot be at index {mid} or "
         "anywhere left of it. Discard that half: `left` = {left}."),
        ("right = mid - 1",
         "{nums[mid]} is **bigger** than {target}, so the target cannot be at index {mid} or anywhere right of it. "
         "Discard that half: `right` = {right}."),
    ],
    say={
        "def search": (
            "The function we must write. It gets the sorted list `nums` and the `target`, and "
            "returns where the target is, or -1."
        ),
        "left, right = 0, len(nums) - 1": (
            "The part of the list still worth searching runs from `left` to `right`. At first "
            "that is the whole list."
        ),
        "while left <= right": "Repeat while that part still holds at least one number.",
        "mid = left + (right - left) // 2": (
            "The middle position of that part. (`//` divides and drops any remainder, so the "
            "result is a whole position.)"
        ),
        "if nums[mid] == target": "Is the middle number the target?",
        "return mid": "Yes: return its position.",
        "elif nums[mid] < target": "Is the middle number too small?",
        "left = mid + 1": (
            "Then the target can only be to its right: move `left` just past the middle."
        ),
        "right = mid - 1": (
            "Otherwise it is too big, so the target can only be to its left: move `right` just "
            "before the middle."
        ),
        "return -1": (
            "The part to search has become empty, so the target is not in the list: return -1."
        ),
    },
    time=("O(log n)", "Every comparison halves the range that is left."),
    space=("O(1)", "Three index variables."),
    tests=[("nums=[-5, -2, 1, 4, 7, 10], target=7", 4), ("nums=[-5, -2, 1, 4, 7, 10], target=3", -1),
           ("nums=[9], target=9", 0), ("nums=[9], target=4", -1), ("nums=[], target=1", -1)],
)

lesson(
    "search-a-2d-matrix",
    pattern="Binary search over a flattened matrix",
    statement="""A 2D grid `matrix` holds numbers rising across each row, where every row begins
    strictly above the end of the prior row. Decide in O(log(m · n)) time whether `target`
    appears anywhere in the grid.""",
    args="matrix=[[2, 4, 6, 8], [12, 15, 19, 22], [25, 31, 36, 40]], target=19",
    expected=True,
    why="19 sits in row 1, column 2.",
    picture="""Picture cutting the rows off the table and taping them end to end into one long strip. Each row
    starts where the row above ended, so the strip is sorted, and you can search it like a single
    list by halving. Nothing is really cut: a position on the strip is turned back into a row and a
    column with a little arithmetic.""",
    idea=[
        "Read row after row and the whole matrix is **one long sorted list**: each row continues where the previous one ended.",
        "So do an ordinary binary search over positions 0 … rows·cols − 1 of that imaginary list.",
        "Position `p` of the list lives at row `p // cols` and column `p % cols`. No copying into a real list is needed.",
    ],
    views=[
        Grid("matrix", ptrs={"mid": "(mid // cols, mid % cols)"},
             tones={"dim": "[(p // cols, p % cols) for p in list(range(left)) + list(range(right + 1, rows * cols))]",
                    "cur": "(mid // cols, mid % cols)"}),
        Vars("target", "left", "right", "mid", "num"),
    ],
    notes=[
        ("left, right = 0, rows * cols - 1",
         "Read row by row, the matrix is one sorted list of {rows * cols} numbers. Binary-search positions 0 to "
         "{right} of that list."),
        ("num = matrix[mid // cols][mid % cols]",
         "Middle position {mid} → row {mid} // {cols} = {mid // cols}, column {mid} % {cols} = {mid % cols}. "
         "The number there is **{num}**."),
        ("return True", "{num} is the target → **True**.", {"matrix.good": "(mid // cols, mid % cols)"}),
        ("left = mid + 1",
         "{num} is smaller than {target}, so the target can only be **later** in the list. `left` = {left}."),
        ("right = mid - 1",
         "{num} is bigger than {target}, so the target can only be **earlier** in the list. `right` = {right}."),
    ],
    say={
        "def searchMatrix": (
            "The function we must write. It gets the table `matrix` and the `target`, and answers"
            " `True` or `False`."
        ),
        "if not matrix or not matrix[0]": "Is the table empty, or is its first row empty?",
        "return False@1": "Then the target cannot be in it.",
        "rows, cols = len(matrix), len(matrix[0])": "Count the rows and the columns.",
        "left, right = 0, rows * cols - 1": (
            "Search positions 0 to `rows × cols − 1` of the imaginary strip that holds every "
            "number in order."
        ),
        "while left <= right": "Repeat while some positions are still left to search.",
        "mid = left + (right - left) // 2": (
            "The middle position of the part still being searched."
        ),
        "num = matrix[mid // cols][mid % cols]": (
            "Turn that strip position into a row and a column: the row is `mid // cols` (how many"
            " full rows come before it) and the column is `mid % cols` (the remainder)."
        ),
        "if num == target": "Is this the target?",
        "return True": "Yes: answer `True`.",
        "elif num < target": "Is it too small?",
        "left = mid + 1": "Then search only the positions after it.",
        "right = mid - 1": "It is too big: search only the positions before it.",
        "return False@2": (
            "Nothing is left to search, so the target is not there: answer `False`."
        ),
    },
    time=("O(log(m · n))", "A binary search over all m · n cells."),
    space=("O(1)", "A few index variables."),
    tests=[("matrix=[[2, 4, 6, 8], [12, 15, 19, 22], [25, 31, 36, 40]], target=14", False),
           ("matrix=[[-3]], target=-3", True), ("matrix=[[4, 9]], target=9", True), ("matrix=[], target=1", False)],
)

lesson(
    "koko-eating-bananas",
    pattern="Binary search on the answer",
    statement="""Given banana `piles` and `h` hours, each hour lets Koko pick one pile and eat at
    most `k` bananas from it (stopping early if the pile empties). Find the **minimum** integer
    rate `k` to clear all piles inside `h` hours.""",
    args="piles=[2, 5, 8, 12], h=8",
    expected=4,
    why="At rate 4 the piles take 1 + 2 + 2 + 3 = 8 hours. At rate 3 they need 10.",
    picture="""Picture trying out eating speeds instead of searching a list. Speeds come in order: if one speed
    finishes in time, every faster speed does too. So guess the speed in the middle of the possible
    range and work out how many hours it would take. Too slow? Only faster speeds are worth trying.
    Fast enough? Keep it in mind and see whether a slower one also works. Each guess halves the
    range.""",
    idea=[
        "We are not searching the array — we are searching for a **number**: the speed `k`, somewhere between 1 and the largest pile.",
        "Speeds have a clear order: if speed `k` is fast enough, every faster speed is too; if it is too slow, every slower speed is too. That *no, no, no, yes, yes, yes* pattern is what binary search needs.",
        "Test the middle speed by adding up the hours for every pile: pile ÷ k, **rounded up**, because part of an hour still uses the whole hour. Too slow → search the faster half. Fast enough → remember it and search the slower half.",
    ],
    views=[
        Arr("piles", bars=True),
        Arr("[(pile + mid - 1) // mid for pile in piles]", id="hours_each",
            title="hours each pile needs at speed mid"),
        Arr("list(range(1, max(piles) + 1))", id="speeds", title="candidate speeds k", idx=False,
            ptrs={"left": "left - 1", "mid": "mid - 1", "right": "right - 1"},
            tones={"dim": "list(range(left - 1)) + list(range(right, max(piles)))", "cur": "mid - 1"},
            rng=("left - 1", "right - 1", "the answer is one of these")),
        Vars("h", "hours"),
    ],
    notes=[
        ("left, right = 1, max(piles)",
         "The answer is a speed between 1 and {right} (the biggest pile — eating faster than that never helps). "
         "Slow speeds fail and fast speeds work, so we can **binary-search the speed**."),
        ("hours = sum((pile + mid - 1) // mid for pile in piles)",
         "Try speed {mid}. Each pile takes pile ÷ {mid} hours, rounded up: "
         "{[(pile + mid - 1) // mid for pile in piles]}, **{hours} hours** in total. Koko has {h}."),
        ("left = mid + 1",
         "{hours} hours is **too slow**. Speed {mid} fails, and so does every slower speed: `left` = {left}."),
        ("right = mid",
         "{hours} hours is in time, so speed {mid} works. A slower speed might work too, so keep {mid} as a "
         "candidate and look below it: `right` = {right}."),
        ("while left < right", dict(
            no="`left` and `right` have met at {left}: the slowest speed that still works.",
            no_marks={"speeds.good": "left - 1"})),
        ("return left", "The minimum eating speed is **{_ret}** bananas per hour.", {"speeds.good": "left - 1"}),
    ],
    say={
        "def minEatingSpeed": (
            "The function we must write. It gets the banana `piles` and the hours `h`, and "
            "returns the slowest speed that still finishes in time."
        ),
        "left, right = 1, max(piles)": (
            "The answer lies between 1 banana an hour and the biggest pile (eating faster than "
            "that never helps)."
        ),
        "while left < right": "Repeat until the range has shrunk to a single speed.",
        "mid = left + (right - left) // 2": "Try the speed in the middle of the range.",
        "hours = sum((pile + mid - 1) // mid for pile in piles)": (
            "The hours needed at that speed. For each pile, `(pile + mid - 1) // mid` is the pile"
            " divided by the speed, *rounded up*, because part of an hour still uses a whole "
            "hour. `sum` adds them up."
        ),
        "if hours > h": "Does that take more hours than she has?",
        "left = mid + 1": (
            "Too slow: only faster speeds can work, so the range now starts just above `mid`."
        ),
        "right = mid": (
            "Fast enough: `mid` might be the answer, but a slower speed might work too. Keep "
            "`mid` and drop everything faster."
        ),
        "return left": "The range is down to one speed: the slowest one that is fast enough.",
    },
    time=("O(n · log m)", "log m speeds are tested (m = largest pile), and each test adds up all n piles."),
    space=("O(1)", "Only a few numbers are stored."),
    tests=[("piles=[24, 9, 18, 5, 15], h=5", 24), ("piles=[24, 9, 18, 5, 15], h=6", 18),
           ("piles=[4], h=1", 4), ("piles=[5, 5, 5], h=6", 3)],
)

lesson(
    "find-minimum-in-rotated-sorted-array",
    pattern="Binary search against the right end",
    statement="""An ascending list `nums` of unique integers was **shifted** circularly so a leading
    segment wraps around to the end, like `[5,6,7,1,2,3]`. Find its lowest value in O(log n) time.""",
    args="nums=[5, 6, 8, 9, 1, 2, 3]",
    expected=1,
    why="Values climb 5, 6, 8, 9, then fall to 1 — the minimum appears immediately after the fall.",
    picture="""Picture a sorted list that has been cut, with its front part moved to the back: `4 5 6 7 0 1 2`.
    It climbs, drops once, and climbs again, and the smallest number sits right after the drop. Look
    at the middle and compare it with the last number. If the middle is bigger, the drop is
    somewhere to its right. If not, the middle is already past the drop, so the minimum is the
    middle itself or something to its left.""",
    idea=[
        "A rotated sorted array is two rising runs. Every value in the first run is bigger than every value in the second, and the minimum is the first element of the second run.",
        "Compare the middle with the **right end**. If the middle is bigger, the drop — and the minimum — lies to its right.",
        "Otherwise the middle already belongs to the second run, so the minimum is the middle itself or something to its left. Keep halving until one element is left.",
    ],
    views=[
        Arr("nums", bars=True, ptrs=["left", "mid", "right"], tones={"dim": OUTSIDE, "cur": "mid"},
            rng=("left", "right", "the minimum is in here")),
    ],
    notes=[
        ("left, right = 0, len(nums) - 1",
         "The array is two rising runs with one drop between them. The minimum sits right after the drop."),
        ("mid = left + (right - left) // 2",
         "The middle (index {mid}) holds {nums[mid]}; the right end holds {nums[right]}."),
        ("left = mid + 1",
         "{nums[mid]} is bigger than {nums[right]}, so the values **drop** somewhere to the right of `mid`. "
         "The minimum is in that part: `left` = {left}."),
        ("right = mid",
         "{nums[mid]} is not bigger than {nums[was.right]}, so everything from `mid` to the old right end only rises. "
         "The minimum is `mid` itself or further left: `right` = {right}."),
        ("while left < right", dict(
            no="`left` and `right` have met on index {left}.", no_marks={"nums.good": "left"})),
        ("return nums[left]", "The smallest element is `nums[{left}]` = **{_ret}**.", {"nums.good": "left"}),
    ],
    say={
        "def findMin": (
            "The function we must write. It gets the rotated list `nums` and returns its smallest"
            " number."
        ),
        "left, right = 0, len(nums) - 1": "Search the whole list at first.",
        "while left < right": "Repeat until the search has narrowed down to one position.",
        "mid = left + (right - left) // 2": (
            "The middle position of the part still being searched."
        ),
        "if nums[mid] > nums[right]": (
            "Is the middle number bigger than the last number of the range? Then the drop lies to"
            " the right of the middle."
        ),
        "left = mid + 1": "So the minimum is somewhere after `mid`.",
        "right = mid": (
            "Otherwise the middle is past the drop: the minimum is `mid` itself or to its left. "
            "Keep `mid` in the range."
        ),
        "return nums[left]": "One position is left, and it holds the smallest number.",
    },
    time=("O(log n)", "Half of the remaining range is discarded at every step."),
    space=("O(1)", "Three index variables."),
    tests=[("nums=[7, 8, 10, 2, 4]", 2), ("nums=[-5, -2, 0, 3]", -5), ("nums=[9, 4]", 4), ("nums=[42]", 42)],
)

lesson(
    "search-in-rotated-sorted-array",
    pattern="Binary search: one half is always sorted",
    statement="""Given a circularly shifted list `nums` of distinct ascending numbers (such as
    `[5,6,7,1,2,3]`), find the position of `target` in O(log n) time, or −1 when missing.""",
    args="nums=[7, 9, 11, 1, 2, 3, 5, 6], target=11",
    expected=2,
    why="nums[2] is 11.",
    picture="""Picture the same cut-and-moved sorted list. Split it in the middle and at least one half is
    still neatly sorted, because the single drop can only be in one of them. For the sorted half it
    is easy to tell whether the target could be inside: check whether it lies between that half's
    two end values. If it does, search there. If not, it can only be in the other half.""",
    idea=[
        "Cut a rotated array in the middle and **at least one of the two halves is perfectly sorted** — the drop can only be in one of them.",
        "Find the sorted half by comparing its two ends. A sorted half is easy to reason about: the target is inside it exactly when it lies between those two end values.",
        "If the target is in the sorted half, search there. If not, it can only be in the other half. Either way, half of the array is discarded.",
    ],
    views=[
        Arr("nums", bars=True, ptrs=["left", "mid", "right"], tones={"dim": OUTSIDE, "cur": "mid"},
            rng=("left", "right", "the target can only be in here")),
        Vars("target"),
    ],
    notes=[
        ("mid = left + (right - left) // 2", "The middle (index {mid}) holds **{nums[mid]}**."),
        ("return mid", "{nums[mid]} is the target. Found at index **{mid}**.", {"nums.good": "mid"}),
        ("if nums[left] <= nums[mid]", dict(
            yes="`nums[left]` = {nums[left]} is not bigger than `nums[mid]` = {nums[mid]}, so the **left half** "
                "(indexes {left}–{mid}) is in sorted order.",
            no="`nums[left]` = {nums[left]} is bigger than `nums[mid]` = {nums[mid]}: the drop is on the left, so "
               "the **right half** (indexes {mid}–{right}) is the sorted one.",
            yes_marks={"nums.win": "range(left, mid)"},
            no_marks={"nums.win": "range(mid + 1, right + 1)"})),
        ("left = mid + 1@1",
         "That sorted half runs from {nums[was.left]} to {nums[mid]}, and {target} is **not** in that range. "
         "So it must be in the other half: `left` = {left}."),
        ("right = mid - 1@2",
         "That sorted half runs from {nums[mid]} to {nums[was.right]}, and {target} is **not** in that range. "
         "So it must be in the other half: `right` = {right}."),
    ],
    say={
        "def search": (
            "The function we must write. It gets the rotated list `nums` and the `target`, and "
            "returns the target's position, or -1."
        ),
        "left, right = 0, len(nums) - 1": "Search the whole list at first.",
        "while left <= right": "Repeat while some positions are still left to search.",
        "mid = left + (right - left) // 2": "The middle position.",
        "if nums[mid] == target": "Is the middle number the target?",
        "return mid": "Yes: return its position.",
        "if nums[left] <= nums[mid]": (
            "Is the left half (from `left` to `mid`) sorted? It is when its first number is not "
            "bigger than its last."
        ),
        "if nums[left] <= target < nums[mid]": (
            "Does the target lie between the two ends of that sorted left half?"
        ),
        "right = mid - 1@1": "Yes: search only the left half.",
        "left = mid + 1@1": "No: then it can only be in the right half.",
        "if nums[mid] < target <= nums[right]": (
            "Otherwise the right half is the sorted one. Does the target lie between its two "
            "ends?"
        ),
        "left = mid + 1@2": "Yes: search only the right half.",
        "right = mid - 1@2": "No: then it can only be in the left half.",
        "return -1": "Nothing is left to search: the target is not in the list.",
    },
    time=("O(log n)", "Each step identifies the sorted half and discards one half."),
    space=("O(1)", "Three index variables."),
    tests=[("nums=[5, 6, 8, 9, 1, 2, 3], target=1", 4), ("nums=[5, 6, 8, 9, 1, 2, 3], target=4", -1),
           ("nums=[-3], target=2", -1), ("nums=[8, 2, 5], target=5", 2), ("nums=[8, 2, 5], target=8", 0)],
)

lesson(
    "time-based-key-value-store",
    pattern="Hash map of time-sorted lists + binary search",
    statement="""Build a versioned key-value map with two operations: `set(key, value, timestamp)`
    stores a value for `key` at `timestamp`, and `get(key, timestamp)` yields the entry recorded
    at the **highest time ≤ timestamp** (or `""` when none exists), assuming `set` times strictly rise.""",
    ops=["TimeMap()", "set('mode', 'slow', 2)", "set('mode', 'fast', 6)", "set('mode', 'max', 9)",
         "get('mode', 7)", "get('mode', 9)", "get('mode', 1)"],
    expected=[None, None, None, None, "fast", "max", ""],
    why="At time 7 the newest entry is from time 6. At time 1 no entry had been stored.",
    picture="""Picture a separate notebook for every key. Each new value is written on the next line, together
    with its time, and times only grow, so every notebook is in time order. To answer *what was the
    value at time t?*, open that key's notebook in the middle and keep halving until you reach the
    last line written at or before `t`.""",
    idea=[
        "Keep, for every key, a list of (timestamp, value) pairs. Because timestamps only increase, each list is **already sorted** by time.",
        "`get` needs the last pair whose timestamp is ≤ the one asked for — a search in a sorted list, so use binary search.",
        "When the search ends without an exact hit, `right` has stopped on the last entry that is not too new. If `right` fell off the left edge, there is no such entry.",
    ],
    views=[
        HMap("self.data", id="data", title="data  (key → list of (timestamp, value))"),
        Arr("values", title="values for this key  (timestamp:value)", ptrs=["left", "mid", "right"],
            text=lambda v: f"{v[0]}:{v[1]}",
            tones={"dim": "list(range(left)) + list(range(right + 1, len(values)))", "cur": "mid"},
            rng=("left", "right", "still possible")),
        Vars("timestamp"),
    ],
    notes=[
        ("self.data = defaultdict(list)",
         "For every key we keep a list of (timestamp, value) pairs. Timestamps only go up, so each list stays "
         "**sorted by time** without any extra work."),
        ("self.data[key].append((timestamp, value))",
         "Append ({timestamp}, `{value}`) to the list for `{key}`.", {"data.cur": "key"}),
        ("left, right = 0, len(values) - 1",
         "We want the entry with the **latest timestamp that is ≤ {timestamp}**. The list is sorted by "
         "timestamp, so binary-search it."),
        ("mid = left + (right - left) // 2", "The middle entry (index {mid}) has timestamp {values[mid][0]}."),
        ("return values[mid][1]",
         "That is exactly the timestamp asked for. Return its value `{_ret}`.", {"values.good": "mid"}),
        ("left = mid + 1",
         "{values[mid][0]} ≤ {timestamp}: this entry is old enough to be the answer, but a later one might be "
         "too. Look right: `left` = {left}."),
        ("right = mid - 1",
         "{values[mid][0]} > {timestamp}: this entry was set too late. Look left: `right` = {right}."),
        ("return values[right][1]",
         "The search is over and `right` = {right} rests on the last entry that is not newer than {timestamp}. "
         "Return its value `{_ret}`.",
         {"values.good": "right"}),
        ('return ""',
         "`right` fell off the left edge: every entry is newer than {timestamp}, so nothing had been set yet. "
         "Return an empty string."),
    ],
    say={
        "class TimeMap": (
            "The problem asks for a class called `TimeMap`: a store that remembers every value a "
            "key has had, with its time."
        ),
        "def __init__": "Runs once, when the store is created (`TimeMap()`).",
        "self.data = defaultdict(list)": (
            "A dictionary from each key to a list of `(time, value)` pairs. `defaultdict(list)` "
            "gives a new key an empty list by itself."
        ),
        "def set": "Called for `set(key, value, timestamp)`.",
        "self.data[key].append((timestamp, value))": (
            "Add the pair to the end of this key's list. Times only increase, so the list stays "
            "sorted by time."
        ),
        "def get": (
            "Called for `get(key, timestamp)`: the value at the latest time that is not after "
            "`timestamp`."
        ),
        "values = self.data[key]": "This key's list of `(time, value)` pairs.",
        "left, right = 0, len(values) - 1": "Search the whole list at first.",
        "while left <= right": "Repeat while some entries are still left to search.",
        "mid = left + (right - left) // 2": "The middle entry.",
        "if values[mid][0] == timestamp": (
            "Was the middle entry set at exactly that time? (`[0]` is the time, `[1]` the value.)"
        ),
        "return values[mid][1]": "Yes: return its value.",
        "elif values[mid][0] < timestamp": "Was it set earlier than the time asked for?",
        "left = mid + 1": "Then a later entry might still be allowed: search after it.",
        "right = mid - 1": "It was set too late: search before it.",
        "if right >= 0": (
            "The search ended without an exact match, and `right` has stopped on the last entry "
            "that is not too late. Is there such an entry?"
        ),
        "return values[right][1]": "Yes: return its value.",
        'return ""': "No entry is old enough: return an empty string.",
    },
    time=("O(log n) per get", "`set` appends in O(1); `get` binary-searches the n entries of one key."),
    space=("O(n)", "Every value ever set is stored."),
    tests=[
        (["TimeMap()", "set('k', 'v1', 2)", "get('k', 2)", "get('k', 5)", "set('k', 'v2', 7)",
          "get('k', 7)", "get('k', 8)", "get('other', 8)"],
         [None, None, "v1", "v1", None, "v2", "v2", ""]),
        (["TimeMap()", "set('a', 'x', 10)", "set('a', 'y', 20)", "get('a', 5)", "get('a', 15)"],
         [None, None, None, "", "x"]),
    ],
)

lesson(
    "median-of-two-sorted-arrays",
    pattern="Binary search on the partition",
    statement="""You receive two **ascending** lists `nums1` and `nums2`. Compute the overall median
    across their combined elements in O(log(m + n)) time without performing a full merge.""",
    args="nums1=[2, 4, 10], nums2=[3, 6, 12]",
    expected=5.0,
    why="Combined the numbers are 2, 3, 4, 6, 10, 12. The middle pair is 4 and 6, averaging to 5.",
    picture="""Picture two sorted rows of numbers, and you want the middle of all of them together. Draw a cut
    across each row so that the numbers left of the two cuts make up exactly half of all the
    numbers. The cuts are right when every number left of either cut is no bigger than every number
    right of the other cut. Once the cut in the first row is chosen, the cut in the second is
    forced, so only one cut has to be found, by halving.""",
    idea=[
        "The median splits all the numbers into a **left half** and a **right half** of equal size, with everything on the left ≤ everything on the right.",
        "Cut `nums1` at some point; the cut in `nums2` is then forced, because the left side must hold exactly half of all the numbers. So there is only one thing to search for: where to cut `nums1`.",
        "A cut is correct when the last left number of each array is ≤ the first right number of the *other* array. If `nums1`'s left part is too big, move its cut left; otherwise move it right. That is a binary search on the shorter array.",
    ],
    views=[
        Arr("nums1", tones={"win": "range(partition1)"}, rng=("0", "partition1 - 1", "left part")),
        Arr("nums2", tones={"win": "range(partition2)"}, rng=("0", "partition2 - 1", "left part")),
        Vars("partition1", "partition2", "maxLeft1", "minRight1", "maxLeft2", "minRight2"),
    ],
    notes=[
        ("m, n = len(nums1), len(nums2)",
         "We cut **both** arrays so that the two left parts together hold half of all {m + n} numbers. If every "
         "left number is ≤ every right number, the median sits exactly at the cut."),
        ("partition2 = (m + n + 1) // 2 - partition1",
         "Try cutting `nums1` after {plural(partition1, 'number')}. The left side needs {(m + n + 1) // 2} numbers "
         "in total, so `nums2` must be cut after {partition2}."),
        ("minRight2 = float(",
         "Next to the cuts: `nums1` is split {maxLeft1} | {minRight1}, and `nums2` is split {maxLeft2} | {minRight2}."),
        ("if maxLeft1 <= minRight2 and maxLeft2 <= minRight1", dict(
            yes="{maxLeft1} ≤ {minRight2} and {maxLeft2} ≤ {minRight1}: every left number is ≤ every right number. "
                "The cut is **correct**.",
            no=[
                ("maxLeft1 > minRight2",
                 "{maxLeft1} > {minRight2}: a number in `nums1`'s left part is too big to be on the left. "
                 "Its cut is too far **right**."),
                (None,
                 "{maxLeft2} > {minRight1}: `nums2`'s left part holds a number bigger than one on the right of "
                 "`nums1`. The cut in `nums1` is too far **left**."),
            ])),
        ("low = partition1 + 1", "Move the cut in `nums1` to the right: `low` = {low}."),
        ("return (max(maxLeft1, maxLeft2) + min(minRight1, minRight2)) / 2",
         "There are {m + n} numbers (even), so the median is the average of the two middle ones: the largest on "
         "the left, max({maxLeft1}, {maxLeft2}) = {max(maxLeft1, maxLeft2)}, and the smallest on the right, "
         "min({minRight1}, {minRight2}) = {min(minRight1, minRight2)} → **{_ret}**."),
    ],
    say={
        "def findMedianSortedArrays": (
            "The function we must write. It gets two sorted lists and returns the median of all "
            "their numbers together."
        ),
        "if len(nums1) > len(nums2)": "Is `nums1` the longer list?",
        "nums1, nums2 = nums2, nums1": (
            "Then swap the two, so that we always search the shorter one (it has fewer places to "
            "cut)."
        ),
        "m, n = len(nums1), len(nums2)": "`m` and `n` are the two lengths.",
        "low, high = 0, m": (
            "The cut in `nums1` can go anywhere from before its first number (0) to after its "
            "last (`m`)."
        ),
        "while low <= high": "Repeat while there are cut positions left to try.",
        "partition1 = (low + high) // 2": (
            "Try the cut in the middle of that range: `partition1` numbers of `nums1` go to the "
            "left half."
        ),
        "partition2 = (m + n + 1) // 2 - partition1": (
            "The left half must hold half of all the numbers (rounded up), so `nums2` supplies "
            "the rest: its cut is forced."
        ),
        'maxLeft1 = float("-inf") if': (
            "The last number left of the cut in `nums1`. If the cut is at the very start there is"
            " none, so use minus infinity, which is smaller than anything."
        ),
        'minRight1 = float("inf") if': (
            "The first number right of the cut in `nums1`, or infinity if the cut is at the very "
            "end."
        ),
        'maxLeft2 = float("-inf") if': (
            "The last number left of the cut in `nums2` (or minus infinity)."
        ),
        'minRight2 = float("inf") if': (
            "The first number right of the cut in `nums2` (or infinity)."
        ),
        "if maxLeft1 <= minRight2 and maxLeft2 <= minRight1": (
            "Is every number on the left no bigger than every number on the right? The rows are "
            "sorted already, so only these two cross-checks are needed."
        ),
        "if (m + n) % 2 == 0": (
            "Yes, the cuts are right. Is the total count even? (`%` gives the remainder after "
            "dividing.)"
        ),
        "return (max(maxLeft1, maxLeft2) + min(minRight1, minRight2)) / 2": (
            "Even: the median is halfway between the biggest number on the left and the smallest "
            "on the right."
        ),
        "return max(maxLeft1, maxLeft2)": (
            "Odd: the left half holds the extra number, so the median is the biggest number on "
            "the left."
        ),
        "elif maxLeft1 > minRight2": (
            "Is the last left number of `nums1` too big for the right side of `nums2`?"
        ),
        "high = partition1 - 1": "Then the cut in `nums1` is too far right: search further left.",
        "low = partition1 + 1": "Otherwise it is too far left: search further right.",
        "raise ValueError": (
            "Never reached for sorted lists. It stops the program with an error if the lists were"
            " not sorted."
        ),
    },
    time=("O(log(min(m, n)))", "The binary search runs only over cut positions of the shorter array."),
    space=("O(1)", "A handful of numbers."),
    tests=[("nums1=[2, 5], nums2=[4]", 4.0), ("nums1=[-5, -1], nums2=[2, 6]", 0.5), ("nums1=[], nums2=[7]", 7.0),
           ("nums1=[3, 7, 11], nums2=[1, 5, 9]", 6.0), ("nums1=[8, 9, 10, 11], nums2=[2, 4]", 8.5),
           ("nums1=[5, 5], nums2=[5, 5]", 5.0)],
)

# end of c05_binary_search
