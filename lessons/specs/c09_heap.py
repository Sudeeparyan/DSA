"""Heap / Priority Queue."""

from lessons.engine.api import *  # noqa: F401,F403

lesson(
    "last-stone-weight",
    pattern="Max-heap: repeatedly take the largest",
    statement="""Smash the **two heaviest** positive-weight stones `x â‰¥ y` each round: equal weights
    vanish, while unequal weights destroy `y` and leave `x âˆ’ y`. Report the sole survivor's weight,
    or `0` when all vanish.""",
    args="stones=[3, 9, 5, 2, 6, 2]",
    expected=1,
    why="9 vs 6 â†’ 3,  5 vs 3 â†’ 2,  3 vs 2 â†’ 1,  2 vs 2 â†’ gone. One stone of weight 1 survives.",
    picture="""Picture a pile of stones where you can always grab the heaviest at once. Each turn, take the two
    heaviest and smash them together. If they weigh the same, both are gone; if not, a smaller stone
    of the difference goes back on the pile. Python's heap always hands out the *smallest* item
    first, so the code stores every weight with a minus sign: then the heaviest stone is the
    smallest number.""",
    idea=[
        "Every turn we need the two heaviest stones *right now* â€” and the list keeps changing as new stones are pushed back.",
        "Re-sorting after every smash is wasteful. A **max-heap** hands us the largest item in O(log n) and accepts new items in O(log n).",
        "Python only has a min-heap, so store each weight as a **negative** number: the heaviest stone becomes the smallest value and sits on top.",
    ],
    views=[
        Heap("max_heap", title="max-heap  (heaviest stone on top)", neg=True, tones={"cur": "0"}),
        Vars("x", "y"),
    ],
    notes=[
        ("max_heap = [-stone for stone in stones]",
         "Python's `heapq` is a **min**-heap. Storing every weight as a negative number turns it into a "
         "max-heap. (The picture shows the real, positive weights.)"),
        ("heapq.heapify(max_heap)",
         "Heapify rearranges the list into a heap in O(n). The heaviest stone, **{-max_heap[0]}**, is now on top."),
        ("x = -heapq.heappop(max_heap)", "Pop the heaviest stone: `x` = **{x}**."),
        ("y = -heapq.heappop(max_heap)", "Pop the next heaviest: `y` = **{y}**. Smash {x} against {y}."),
        ("if x != y", dict(
            no="Both stones weigh {x}, so they destroy each other completely. Nothing goes back into the heap.")),
        ("heapq.heappush(max_heap, -(x - y))",
         "They differ, so the lighter one is destroyed and {x} âˆ’ {y} = **{x - y}** is left. Push that back into the heap."),
        ("while len(max_heap) > 1", dict(
            no="Fewer than two stones remain, so there is nothing left to smash.")),
        ("return -max_heap[0] if max_heap else 0",
         "{'One stone is left with weight ' + str(-max_heap[0]) if max_heap else 'No stones are left'} â†’ return **{_ret}**."),
    ],
    say={
        "def lastStoneWeight": (
            "The function we must write. It gets the stone weights and returns the weight of the "
            "last stone left, or 0."
        ),
        "max_heap = [-stone for stone in stones]": (
            "A list of the weights with a minus sign in front of each. Python's heap always gives"
            " the smallest number first, and with minus signs the heaviest stone is the smallest."
        ),
        "heapq.heapify(max_heap)": (
            "Arrange the list into a heap in one go, so the heaviest stone is at the front."
        ),
        "while len(max_heap) > 1": "Repeat while at least two stones are left.",
        "x = -heapq.heappop(max_heap)": (
            "Take out the heaviest stone. The minus sign in front turns the stored `-8` back into"
            " `8`."
        ),
        "y = -heapq.heappop(max_heap)": "Take out the next heaviest.",
        "if x != y": "Do the two weigh different amounts?",
        "heapq.heappush(max_heap, -(x - y))": (
            "Then a stone of the difference, `x âˆ’ y`, survives: put it back (with its minus "
            "sign)."
        ),
        "return -max_heap[0] if max_heap else 0": (
            "If a stone is left, return its weight (minus sign removed); if none is left, return "
            "0."
        ),
    },
    time=("O(n log n)", "At most n smashes, and each one does a few heap pushes/pops costing O(log n)."),
    space=("O(n)", "The heap holds every stone."),
    tests=[("stones=[4]", 4), ("stones=[5, 5]", 0), ("stones=[1, 4, 8, 2]", 1)],
)

lesson(
    "kth-largest-element-in-a-stream",
    pattern="Min-heap of size k",
    statement="""Build a stream tracker initialized with `k` and starting values; each `add(val)`
    inserts one integer and returns the `k`-th largest seen overall.""",
    ops=["KthLargest(3, [7, 11])", "add(4)", "add(9)", "add(15)", "add(6)"],
    expected=[None, 4, 7, 9, 9],
    why="After adding 6 the numbers are 4, 6, 7, 9, 11, 15 â€” the third largest is 9.",
    picture="""Picture a club with only `k` seats that always holds the `k` biggest numbers seen so far, and
    its doorkeeper knows the smallest member at a glance. Each new number takes a seat; if that
    makes one too many, the smallest member leaves. The smallest member still inside is exactly the
    `k`-th biggest number.""",
    idea=[
        "Only the **k largest** numbers matter. Anything smaller than all of them can never become the k-th largest later, because numbers are only ever added.",
        "Keep exactly those k numbers in a **min-heap**. Its top is the smallest of the k largest â€” which is precisely the k-th largest overall.",
        "To add a number: push it, and if the heap now holds k + 1 numbers, pop the smallest. The answer is the new top.",
    ],
    views=[
        Heap("self.min_heap", id="heap", title="min_heap  (the k largest so far; the smallest of them on top)",
             tones={"cur": "0"}),
        Vars(("k", "self.k"), "val"),
    ],
    notes=[
        ("self.k = k",
         "The heap will hold only the **k = {k} largest** numbers. The starting numbers are added one by one "
         "through the same `add` method."),
        ("heapq.heappush(self.min_heap, val)", "Push {val} into the min-heap."),
        ("if len(self.min_heap) > self.k", dict(
            no="The heap holds {plural(len(self.min_heap), 'number')} â€” not more than k = {self.k} â€” so nothing is removed.")),
        ("heapq.heappop(self.min_heap)", dict(
            pre="Now it holds {len(self.min_heap)}: one more than k = {self.k}. The smallest, **{self.min_heap[0]}**, "
                "can never be among the {self.k} largest again. Pop it.")),
        ("return self.min_heap[0]", dict(
            post="The heap holds the {self.k} largest numbers so far, and its top is the smallest of them: the "
                 "{ordinal(self.k)} largest overall is **{_ret}**.",
            when="_depth == 1")),
    ],
    say={
        "class KthLargest": "The problem asks for a class called `KthLargest`.",
        "def __init__": "Runs once, when it is created with `k` and the starting numbers.",
        "self.min_heap = []": (
            "A heap holding the `k` biggest numbers seen so far, the smallest of them at the "
            "front."
        ),
        "self.k = k": "Remember `k`.",
        "for num in nums": "Feed in the starting numbers one by one.",
        "self.add(num)": "Each goes through the same `add` as every later number.",
        "def add": (
            "Called for `add(val)`: take in a number and report the `k`-th biggest so far."
        ),
        "heapq.heappush(self.min_heap, val)": "Put the new number into the heap.",
        "if len(self.min_heap) > self.k": "Does the heap now hold more than `k` numbers?",
        "heapq.heappop(self.min_heap)": (
            "Then remove the smallest: it cannot be among the `k` biggest."
        ),
        "return self.min_heap[0]": (
            "The front of the heap (`[0]`) is the smallest of the `k` biggest numbers, which is "
            "the `k`-th biggest overall."
        ),
    },
    time=("O(log k) per add", "One push and at most one pop on a heap of size k."),
    space=("O(k)", "The heap never keeps more than k numbers."),
    tests=[
        (["KthLargest(2, [5, 1, 8])", "add(3)", "add(10)", "add(6)"], [None, 5, 8, 8]),
        (["KthLargest(1, [])", "add(-7)", "add(-2)", "add(-5)"], [None, -7, -2, -2]),
    ],
)

lesson(
    "k-closest-points-to-origin",
    pattern="Heap ordered by distance",
    statement="""Given `k` and 2D coordinates `[x, y]`, output whichever `k` points lie nearest to
    `(0, 0)` in any order.""",
    args="points=[[2, 3], [-4, 1], [1, -2], [3, 4]], k=2",
    expected=[[1, -2], [2, 3]],
    unordered=1,
    why="Squared distances are 13, 17, 5 and 25, so the two closest points are (1, -2) and (2, 3).",
    picture="""Picture everyone standing on a map, each holding a tag that says how far they are from the
    centre. Put all the tags into a heap, which can always hand you the smallest tag next. Take out
    the first `k` tags: those people are the `k` closest. The distance is measured as xÂ² + yÂ².
    Taking its square root would not change who is closest, so that step is skipped.""",
    idea=[
        "The distance from (x, y) to the origin is âˆš(xÂ² + yÂ²). To *compare* distances the square root is not needed: xÂ² + yÂ² orders the points the same way.",
        "We need the k smallest distances, not a full sort.",
        "Put every (distance, point) pair in a **min-heap** and pop k times. Each pop hands back the closest point that is still left.",
    ],
    views=[
        Arr("points", text=lambda p: f"({p[0]},{p[1]})"),
        Heap("min_heap", title="min_heap of  distanceÂ² : point", tones={"cur": "0"},
             text=lambda e: f"{e[0]}: ({e[1][0]},{e[1][1]})"),
        Items("result", title="result", text=lambda p: f"({p[0]},{p[1]})"),
    ],
    notes=[
        ("min_heap = [(distance(point), point) for point in points]",
         "For every point compute xÂ² + yÂ² â€” the squared distance to the origin â€” and pair it with the point: "
         "{[d for d, _ in min_heap]}."),
        ("heapq.heapify(min_heap)", "Heapify: the pair with the **smallest distance** is now on top."),
        ("result.append(heapq.heappop(min_heap)[1])",
         "Pop the closest point that is still in the heap: **({result[-1][0]}, {result[-1][1]})**, at squared "
         "distance {distance(result[-1])}.",
         {"result.good": "-1"}),
        ("return result", "After {k} pops we have the {k} closest points: **{_ret}**."),
    ],
    say={
        "def kClosest": (
            "The function we must write. It gets the `points` and `k`, and returns the `k` points"
            " closest to (0, 0)."
        ),
        "def distance(point)": "A helper that measures how far a point is from the centre.",
        "return point[0] ** 2 + point[1] ** 2": (
            "xÂ² + yÂ² (`**` means *to the power of*). This squared distance puts the points in the"
            " same order as the real distance, so no square root is needed."
        ),
        "min_heap = [(distance(point), point) for point in points]": (
            "Pair every point with its distance: `(distance, point)`."
        ),
        "heapq.heapify(min_heap)": (
            "Arrange the pairs into a heap, so the smallest distance is at the front."
        ),
        "result = []": "The closest points, as we take them out.",
        "for _ in range(k)": "Repeat `k` times.",
        "result.append(heapq.heappop(min_heap)[1])": (
            "Take out the pair with the smallest distance and keep its point (`[1]` is the second"
            " item of the pair)."
        ),
        "return result": "Return the `k` closest points.",
    },
    time=("O(n + k log n)", "Heapify is O(n); each of the k pops costs O(log n)."),
    space=("O(n)", "The heap holds every point."),
    tests=[("points=[[0, 2], [-3, 1]], k=1", [[0, 2]]), ("points=[[4, -1], [2, 2], [-1, 3]], k=2", [[2, 2], [-1, 3]])],
)

lesson(
    "kth-largest-element-in-an-array",
    pattern="Min-heap of size k",
    statement="""Find the **k-th largest** value inside `nums` when arranged descending (counting
    duplicates, not just unique values).""",
    args="nums=[7, 1, 9, 4, 12, 3], k=3",
    expected=7,
    why="Sorted from the largest: 12, 9, 7, 4, 3, 1 â€” the third one is 7.",
    picture="""Picture a podium with exactly `k` places that always knows who stands on its lowest place. Walk
    through the numbers and let each one onto the podium. Whenever that makes one too many, the
    lowest steps off. At the end the `k` biggest numbers are on the podium, and the lowest of them
    is the `k`-th biggest.""",
    idea=[
        "Sorting the whole array works in O(n log n), but we only care about the top k.",
        "Keep a **min-heap that never holds more than k numbers**: the k largest seen so far.",
        "Push every number; whenever the heap has k + 1 numbers, pop the smallest. At the end the top of the heap is the smallest of the k largest â€” the k-th largest.",
    ],
    views=[
        Arr("nums", ptrs={"num": "at('for num in nums')"},
            tones={"dim": "range(upto('for num in nums'))", "cur": "at('for num in nums')"}),
        Heap("min_heap", title="min_heap  (the k largest so far)", tones={"cur": "0"}),
        Vars("k"),
    ],
    notes=[
        ("min_heap = []",
         "The heap will hold only the **k = {k} largest** numbers seen so far. Being a min-heap, the smallest "
         "of them sits on top, ready to be thrown out."),
        ("heapq.heappush(min_heap, num)",
         "Next number: **{num}**. Push it onto the heap â€” it might be one of the {k} largest."),
        ("if len(min_heap) > k", dict(
            no="The heap holds {plural(len(min_heap), 'number')} â€” not more than k = {k} â€” so everything stays.")),
        ("heapq.heappop(min_heap)", dict(
            pre="The heap holds {len(min_heap)} numbers, one too many. The smallest, **{min_heap[0]}**, cannot be among the "
                "{k} largest. Pop it.")),
        ("return min_heap[0]",
         "The heap now holds the {k} largest numbers, and its top is the smallest of them: the {ordinal(k)} largest is **{_ret}**."),
    ],
    say={
        "def findKthLargest": (
            "The function we must write. It gets the list `nums` and `k`, and returns the `k`-th "
            "biggest number."
        ),
        "min_heap = []": (
            "A heap that keeps the `k` biggest numbers seen so far, the smallest of them at the "
            "front."
        ),
        "for num in nums": "Go through the numbers one at a time.",
        "heapq.heappush(min_heap, num)": "Put this number into the heap.",
        "if len(min_heap) > k": "Does the heap now hold more than `k` numbers?",
        "heapq.heappop(min_heap)": (
            "Then remove the smallest: it cannot be among the `k` biggest."
        ),
        "return min_heap[0]": "The smallest of the `k` biggest numbers is the `k`-th biggest.",
    },
    time=("O(n log k)", "Each of the n numbers costs one push (and maybe one pop) on a heap of size k."),
    space=("O(k)", "The heap never holds more than k + 1 numbers."),
    tests=[("nums=[4, 4, 2, 8, 5, 9], k=2", 8), ("nums=[6], k=1", 6), ("nums=[5, 5, 5, 5], k=3", 5)],
)

lesson(
    "task-scheduler",
    pattern="Greedy with a max-heap: most frequent task first",
    statement="""Schedule every lettered task on a single CPU (one slot each) so identical tasks
    stay separated by at least `n` cooldown slots, leaving idle gaps when necessary. Compute the
    minimum total slots.""",
    args="tasks=['K', 'K', 'K', 'L', 'L', 'L', 'M', 'M', 'M'], n=3",
    expected=11,
    why="One optimal run is K L M idle K L M idle K L M â€” eleven slots.",
    picture="""Picture planning a timetable in rounds of `n + 1` time slots. Two runs of the same task must be
    at least `n` slots apart, so each task appears at most once per round. In each round, run the
    tasks with the most work left first, since they are the ones at risk of running out of rounds.
    If a round has more slots than there are different tasks left, the extra slots are spent idle.
    The very last round only needs as many slots as it has tasks.""",
    idea=[
        "The task with the most runs left is the bottleneck: its runs must be spread out, so it should be started as early and as often as allowed.",
        "Work in blocks of `n + 1` slots. Inside one block each task runs at most once â€” that automatically keeps equal tasks `n` slots apart.",
        "Fill each block with the tasks that have the most runs left (a max-heap gives them). A full block costs `n + 1` slots, idle ones included; only the very last block costs just the slots it actually used.",
    ],
    views=[
        HMap("task_counts", title="task_counts"),
        Heap("max_heap", title="max_heap  (runs left; biggest on top)", neg=True, tones={"cur": "0"}),
        Arr("temp", title="temp  (runs left for the tasks used in this block)", text=lambda c: str(-c), idx=False),
        Vars("n", "cooldown"),
    ],
    notes=[
        ("task_counts = Counter(tasks)", "Count how many times each task has to run."),
        ("heapq.heapify(max_heap)",
         "From here on only the **counts** matter, not the letters. They go into a max-heap (stored as negative "
         "numbers), so the task with the most runs left is always on top."),
        ("temp = []",
         "Start a block of n + 1 = {n + 1} slots. Within one block every task may run at most once, which keeps "
         "two runs of the same task at least {n} slots apart."),
        ("temp.append(heapq.heappop(max_heap) + 1)",
         "Next slot: run the task with the most runs left. It had {-temp[-1] + 1} to go; now {-temp[-1]}."),
        ("if max_heap:@1", dict(
            no="Every available task has already run in this block, so nothing can run in this slot.")),
        ("cooldown += n + 1",
         "The tasks that still have runs left went back into the heap. More work is coming, so this block counts "
         "in full â€” idle slots included: time so far **{cooldown}**."),
        ("cooldown += len(temp)",
         "No task has runs left, so this was the last block. It only costs the {plural(len(temp), 'slot')} actually used: "
         "total **{cooldown}**."),
        ("return cooldown", "The CPU needs **{_ret}** time slots."),
    ],
    say={
        "def leastInterval": (
            "The function we must write. It gets the `tasks` and the cooling time `n`, and "
            "returns how many time slots are needed."
        ),
        "task_counts = Counter(tasks)": "Count how many times each task has to run.",
        "max_heap = [-count for count in task_counts.values()]": (
            "A list of those counts with minus signs, so that the heap (which gives the smallest "
            "first) gives the biggest count first."
        ),
        "heapq.heapify(max_heap)": "Arrange the list into a heap.",
        "cooldown = 0": "The number of time slots used so far.",
        "while max_heap": "Repeat while some task still has runs left.",
        "temp = []": "The tasks run in this round.",
        "for _ in range(n + 1)": "A round has `n + 1` slots: after that, a task may run again.",
        "if max_heap@1": "Is there another different task to run in this slot?",
        "temp.append(heapq.heappop(max_heap) + 1)": (
            "Take the task with the most runs left and run it once. Its count is stored with a "
            "minus sign, so `+ 1` means *one fewer run left*."
        ),
        "for count in temp": "Look at each task run in this round.",
        "if count < 0": (
            "Does it still have runs left? (Still below 0, because of the minus sign.)"
        ),
        "heapq.heappush(max_heap, count)": "Then put it back into the heap for a later round.",
        "if max_heap@2": "After this round, is any work still left?",
        "cooldown += n + 1": "Then this round used all `n + 1` slots, idle ones included.",
        "cooldown += len(temp)": (
            "No, this was the last round: it needs only one slot per task in it."
        ),
        "return cooldown": "Return the total number of slots.",
    },
    time=("O(T Â· n)", "T = number of tasks, n = the gap. Counting takes O(T). The loop then walks every slot of every "
                      "block, idle ones included, and there can be as many blocks as the most common task has runs. "
                      "The heap never holds more than 26 letters, so each heap operation is effectively O(1). "
                      "(A formula based only on the most common task gets the same answer in O(T).)"),
    space=("O(1)", "At most 26 counts."),
    tests=[("tasks=['P', 'P', 'Q', 'Q'], n=0", 4),
           ("tasks=['M','M','M','M','N','O','P'], n=2", 10), ("tasks=['Z'], n=3", 1)],
)

lesson(
    "design-twitter",
    pattern="Hash maps + a heap that merges each person's newest tweets",
    statement="""Build a micro-blog feed supporting `postTweet`, `follow`, `unfollow`, and
    `getNewsFeed(userId)`, returning up to 10 most recent tweet IDs from `userId` and their
    followees ordered newest to oldest.""",
    code="""
    import heapq

    class Twitter:
        def __init__(self):
            self.user_tweets = {}  # user -> list of (time, tweetId), oldest first
            self.user_followees = {}  # user -> set of the people they follow
            self.timestamp = 0

        def postTweet(self, userId: int, tweetId: int) -> None:
            self.timestamp += 1
            if userId not in self.user_tweets:
                self.user_tweets[userId] = []
            self.user_tweets[userId].append((self.timestamp, tweetId))

        def getNewsFeed(self, userId: int) -> List[int]:
            feed = []
            heap = []  # (-time, tweetId, user, index of that user's next older tweet)

            # Each person enters with their newest tweet only
            for user in self.user_followees.get(userId, set()) | {userId}:
                tweets = self.user_tweets.get(user, [])
                if tweets:
                    last = len(tweets) - 1
                    time, tweet_id = tweets[last]
                    heap.append((-time, tweet_id, user, last - 1))
            heapq.heapify(heap)

            # Take the newest tweet overall, then let that person's next older tweet compete
            while heap and len(feed) < 10:
                time, tweet_id, user, older = heapq.heappop(heap)
                feed.append(tweet_id)
                if older >= 0:
                    time, tweet_id = self.user_tweets[user][older]
                    heapq.heappush(heap, (-time, tweet_id, user, older - 1))

            return feed

        def follow(self, followerId: int, followeeId: int) -> None:
            if followerId != followeeId:
                if followerId not in self.user_followees:
                    self.user_followees[followerId] = set()
                self.user_followees[followerId].add(followeeId)

        def unfollow(self, followerId: int, followeeId: int) -> None:
            if followerId in self.user_followees:
                self.user_followees[followerId].discard(followeeId)
    """,
    ops=["Twitter()", "postTweet(3, 12)", "follow(3, 8)", "postTweet(8, 19)", "postTweet(3, 25)", "getNewsFeed(3)",
         "unfollow(3, 8)", "getNewsFeed(3)"],
    expected=[None, None, None, None, None, [25, 19, 12], None, [25, 12]],
    why="While user 3 follows user 8, tweet 19 sits between user 3's own tweets in time order. After unfollowing, it disappears from the feed.",
    picture="""Picture each user keeping their tweets in a notebook, newest at the bottom, each with the time
    it was posted. To build someone's feed, look at the newest tweet of each person they follow, and
    their own. A heap shows which of those is the newest overall. Take it, then let that person's
    next older tweet join the comparison. Repeat until the feed has 10 tweets.""",
    idea=[
        "Two hash maps hold everything: each user's own tweets (oldest first), and the set of people each user follows.",
        "*Most recent* needs an order across users, so a global counter stamps every tweet with a **timestamp**.",
        "A feed needs only the 10 newest tweets, so do not gather and sort everything. Each person's list is already in time order: put just their **newest** tweet into a max-heap, take the newest overall, and replace it with that person's next older tweet. This is the *merge k sorted lists* idea.",
    ],
    views=[
        HMap("self.user_tweets", id="tweets", title="user_tweets  (user â†’ tweets written as id@time)",
             val=lambda ts: " ".join(f"{tid}@{t}" for t, tid in ts)),
        HMap("self.user_followees", id="follows", title="user_followees  (user â†’ who they follow)"),
        Heap("heap", title="heap  (one candidate per person: id@time, newest on top)",
             text=lambda e: f"{e[1]}@{-e[0]}", tones={"cur": "0"}),
        Items("feed", title="feed  (newest first)"),
    ],
    notes=[
        ("self.timestamp = 0",
         "Three pieces of state: every user's tweets, who each user follows, and a clock that ticks once per "
         "tweet so that tweets can be ordered by time."),
        ("self.user_tweets[userId].append((self.timestamp, tweetId))",
         "The clock ticks to {self.timestamp}. Store tweet {tweetId} for user {userId}, stamped with that time.",
         {"tweets.cur": "userId"}),
        ("heap.append((-time, tweet_id, user, last - 1))", [
            ("user == userId",
             "User {userId}'s own newest tweet is {tweet_id} (time {time}). It becomes that user's candidate for the feed."),
            (None,
             "User {userId} follows user {user}, whose newest tweet is {tweet_id} (time {time}). "
             "It becomes user {user}'s candidate."),
         ],
         {"tweets.cur": "user", "follows.cur": "userId"}),
        ("heapq.heapify(heap)",
         "The heap holds **one candidate per person** â€” their newest tweet â€” with the newest of all on top. "
         "Older tweets wait in their lists."),
        ("feed.append(tweet_id)",
         "The top of the heap is the newest tweet that is not in the feed yet: tweet {tweet_id}. Take it.",
         {"feed.good": "-1"}),
        ("if older >= 0", dict(
            no="User {user} has no older tweet, so nobody takes its place in the heap.")),
        ("heapq.heappush(heap, (-time, tweet_id, user, older - 1))",
         "User {user}'s next older tweet, {tweet_id} (time {time}), now competes in its place.",
         {"tweets.cur": "user"}),
        ("return feed", "The feed, newest first (never more than 10 tweets): **{_ret}**."),
        ("self.user_followees[followerId].add(followeeId)", "User {followerId} now follows user {followeeId}.",
         {"follows.cur": "followerId"}),
        ("self.user_followees[followerId].discard(followeeId)",
         "User {followerId} no longer follows user {followeeId}.", {"follows.cur": "followerId"}),
    ],
    say={
        "class Twitter": "The problem asks for a class called `Twitter`.",
        "def __init__": "Runs once, when it is created.",
        "self.user_tweets = {}": (
            "A dictionary from each user to their tweets: a list of `(time, tweetId)` pairs, "
            "oldest first."
        ),
        "self.user_followees = {}": (
            "A dictionary from each user to the set of people they follow."
        ),
        "self.timestamp = 0": (
            "A clock that goes up by one with every tweet, so tweets can be ordered by time."
        ),
        "def postTweet": "Called for `postTweet(userId, tweetId)`.",
        "self.timestamp += 1": "Move the clock on.",
        "if userId not in self.user_tweets": "Is this the user's first tweet?",
        "self.user_tweets[userId] = []": "Then start an empty list for them.",
        "self.user_tweets[userId].append((self.timestamp, tweetId))": (
            "Add the tweet, with its time, to the end of their list."
        ),
        "def getNewsFeed": (
            "Called for `getNewsFeed(userId)`: the 10 newest tweets by the user and the people "
            "they follow."
        ),
        "feed = []": "The tweet ids for the feed, newest first.",
        "heap = []": (
            "A heap of candidate tweets: `(-time, tweetId, user, index of that user's next older "
            "tweet)`. The minus sign puts the newest first."
        ),
        "for user in self.user_followees.get(userId, set()) | {userId}": (
            "Go through everyone the user follows, plus the user themselves (`|` joins two sets)."
        ),
        "tweets = self.user_tweets.get(user, [])": (
            "That person's tweets (an empty list if they have none)."
        ),
        "if tweets": "Do they have any tweets?",
        "last = len(tweets) - 1": "The position of their newest tweet: the last one in the list.",
        "time, tweet_id = tweets[last]": "Read its time and id.",
        "heap.append((-time, tweet_id, user, last - 1))": (
            "Add it as a candidate, remembering where this person's next older tweet is."
        ),
        "heapq.heapify(heap)": "Arrange the candidates into a heap, newest first.",
        "while heap and len(feed) < 10": (
            "Repeat while there are candidates and the feed has fewer than 10 tweets."
        ),
        "time, tweet_id, user, older = heapq.heappop(heap)": "Take out the newest candidate.",
        "feed.append(tweet_id)": "Add it to the feed.",
        "if older >= 0": "Does that person have an older tweet left?",
        "time, tweet_id = self.user_tweets[user][older]": "Read that older tweet.",
        "heapq.heappush(heap, (-time, tweet_id, user, older - 1))": (
            "Put it into the heap as a new candidate."
        ),
        "return feed": "Return the feed.",
        "def follow": "Called for `follow(followerId, followeeId)`.",
        "if followerId != followeeId": (
            "People do not follow themselves; their own tweets are always in their feed anyway."
        ),
        "if followerId not in self.user_followees": "Does the follower have no set yet?",
        "self.user_followees[followerId] = set()": "Then start an empty one.",
        "self.user_followees[followerId].add(followeeId)": "Add the person they now follow.",
        "def unfollow": "Called for `unfollow(followerId, followeeId)`.",
        "if followerId in self.user_followees": "Does the follower follow anyone at all?",
        "self.user_followees[followerId].discard(followeeId)": (
            "Remove that person from the set. (`discard` does nothing if they were not in it.)"
        ),
    },
    time=("O(f) per feed", "f = the number of people in the feed (the user and everyone they follow). Building the heap "
                           "from one tweet per person is O(f); after that at most 10 tweets are taken out, each in "
                           "O(log f). Posting and (un)following are O(1)."),
    space=("O(U + T)", "One entry per user, plus every tweet ever posted. A feed's heap holds at most one tweet per person."),
    tests=[
        (["Twitter()", "postTweet(4, 11)", "postTweet(4, 14)", "getNewsFeed(4)", "follow(5, 4)", "getNewsFeed(5)",
          "unfollow(5, 4)", "getNewsFeed(5)", "follow(4, 4)", "unfollow(6, 4)"],
         [None, None, None, [14, 11], None, [14, 11], None, [], None, None]),
        (["Twitter()"] + [f"postTweet({4 + i % 2}, {200 + i})" for i in range(12)] + ["follow(4, 5)", "getNewsFeed(4)",
          "getNewsFeed(5)"],
         [None] * 13 + [None, [211, 210, 209, 208, 207, 206, 205, 204, 203, 202], [211, 209, 207, 205, 203, 201]]),
    ],
)

lesson(
    "find-median-from-data-stream",
    pattern="Two heaps: smaller half and larger half",
    statement="""Implement a streaming tracker with `addNum` and `findMedian` that reports the
    middle number so far, or the mean of the two middle numbers when the count is even.""",
    ops=["MedianFinder()", "addNum(7)", "addNum(3)", "findMedian()", "addNum(10)", "findMedian()", "addNum(4)",
         "findMedian()"],
    expected=[None, None, None, 5.0, None, 7, None, 5.5],
    why="After 7, 3: median (3 + 7) / 2 = 5.0. After 10: middle of 3, 7, 10 is 7. After 4: (4 + 7) / 2 = 5.5.",
    picture="""Picture the numbers split into two piles: a *small* pile and a *big* pile, with every small
    number at most every big number. Keep the piles the same size, or the small pile one bigger.
    Then the middle is always on top: the largest number of the small pile, or the average of that
    and the smallest number of the big pile. Each pile is a heap, so its top number is always ready.""",
    idea=[
        "Re-sorting after every insertion is too slow. But the median only depends on the **middle** of the sorted order.",
        "Split the numbers into a smaller half and a larger half. Keep the smaller half in a max-heap (its largest on top) and the larger half in a min-heap (its smallest on top). The middle values are then always at the two tops.",
        "After every insertion, rebalance so the halves differ in size by at most one (the smaller half may hold the extra number). The median is that extra top, or the average of both tops.",
    ],
    views=[
        Heap("self.max_heap", id="small", neg=True, title="max_heap  (smaller half â€” its largest on top)",
             tones={"cur": "0"}),
        Heap("self.min_heap", id="large", title="min_heap  (larger half â€” its smallest on top)",
             tones={"cur": "0"}),
        Vars("num"),
    ],
    notes=[
        ("self.max_heap = []",
         "The numbers are kept in two halves. `max_heap` holds the **smaller half** with its largest on top; "
         "`min_heap` holds the **larger half** with its smallest on top. The median is always at those tops."),
        ("heapq.heappush(self.max_heap, -num)", [
            ("len(self.max_heap) == 1 and not self.min_heap", "The first number, {num}, goes into the smaller half."),
            (None, "{num} is not larger than the top of the smaller half, so it belongs in the **smaller half**."),
        ]),
        ("heapq.heappush(self.min_heap, num)",
         "{num} is larger than {-self.max_heap[0]}, the top of the smaller half, so it belongs in the **larger half**."),
        ("heapq.heappush(self.min_heap, -heapq.heappop(self.max_heap))",
         "The smaller half now has two more numbers than the larger half. Rebalance: its largest, **{self.min_heap[0]}**, "
         "moves over to the larger half."),
        ("heapq.heappush(self.max_heap, -heapq.heappop(self.min_heap))",
         "The larger half now has more numbers. Rebalance: its smallest, **{-self.max_heap[0]}**, moves over to "
         "the smaller half."),
        ("return (-self.max_heap[0] + self.min_heap[0]) / 2",
         "Both halves hold the same amount, so the median is the average of the two tops: "
         "({-self.max_heap[0]} + {self.min_heap[0]}) / 2 = **{_ret}**."),
        ("return -self.max_heap[0]",
         "The smaller half holds one extra number, and its top is the middle value: **{_ret}**."),
    ],
    say={
        "class MedianFinder": "The problem asks for a class called `MedianFinder`.",
        "def __init__": "Runs once, when it is created.",
        "self.min_heap = []": (
            "The pile of *bigger* numbers. As a min-heap it shows its smallest number at the "
            "front."
        ),
        "self.max_heap = []": (
            "The pile of *smaller* numbers, stored with minus signs so that the heap shows its "
            "biggest number at the front."
        ),
        "def addNum": "Called for `addNum(num)`.",
        "if not self.max_heap or num <= -self.max_heap[0]": (
            "Is the small pile empty, or is the new number no bigger than the small pile's "
            "biggest (`-self.max_heap[0]`)?"
        ),
        "heapq.heappush(self.max_heap, -num": (
            "Then it belongs in the small pile (stored with a minus sign)."
        ),
        "heapq.heappush(self.min_heap, num": "Otherwise it belongs in the big pile.",
        "if len(self.max_heap) > len(self.min_heap) + 1": (
            "Is the small pile now more than one bigger than the big pile?"
        ),
        "heapq.heappush(self.min_heap, -heapq.heappop(self.max_heap))": (
            "Then move its biggest number over to the big pile."
        ),
        "elif len(self.min_heap) > len(self.max_heap)": (
            "Or is the big pile now bigger than the small pile?"
        ),
        "heapq.heappush(self.max_heap, -heapq.heappop(self.min_heap))": (
            "Then move its smallest number over to the small pile."
        ),
        "def findMedian": "Called for `findMedian()`.",
        "if len(self.max_heap) == len(self.min_heap)": (
            "Are the two piles the same size (an even count)?"
        ),
        "return (-self.max_heap[0] + self.min_heap[0]) / 2": (
            "Then the median is the average of the two middle numbers: the small pile's biggest "
            "and the big pile's smallest."
        ),
        "return -self.max_heap[0]": (
            "Otherwise the small pile holds the one extra number, and its biggest is the median."
        ),
    },
    time=("O(log n) per add, O(1) per median", "Adding does a constant number of heap pushes and pops; the median just reads the tops."),
    space=("O(n)", "Every number is stored in one of the two heaps."),
    tests=[
        (["MedianFinder()", "addNum(-4)", "addNum(6)", "findMedian()", "addNum(9)", "findMedian()"],
         [None, None, None, 1.0, None, 6]),
    ],
)

# end of c09_heap
