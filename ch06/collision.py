"""See which requests produce indistinguishable messages.
Book: Chapter 6, section 6.4
Run: python -m ch06.collision
"""
from ch06.desk import Desk, Repository, observe


# region: collision
def compare(red_cents):
    repo = Repository({("blue", "I7"): 4000, ("red", "I7"): red_cents})
    prompt = "Check I7."
    blue = observe(prompt, Desk("blue", "I7", repo))
    red = observe(prompt, Desk("red", "I7", repo))
    return blue == red, repo.reads
# endregion


if __name__ == "__main__":
    for value in (4000, 4100):
        same, reads = compare(value)
        print("red cents", value, "same observation", same)
        print("reads", reads)
        assert same == (value == 4000)
        assert reads == [("blue", "I7"), ("red", "I7")]
