import os

# Draft candidates (judged on: on-topic 1% moment, instant recognition,
# unexpected turn, warm/self-recognising, tight one-breath wording):
# 1. "At 1% I stop scrolling and start triage: maps, Mum, and one last look
#    at the photo I was pretending not to zoom into."
#    - Recognisable triage, but the turn is soft and it runs long.
# 2. "At 1%, every notification is a tiny theft: thanks, weather app, I
#    needed to know it's raining where I'm standing."
#    - Specific and warm; strong, but 'tiny theft' needs a beat to parse.
# 3. "My phone hits 1% and I close apps like I'm defusing a bomb made of
#    group chats."
#    - Vivid image, though app-closing panic is a fairly stock beat.
# 4. "The last 1% always dies mid-'I'm outside, where are-' leaving me to
#    wave at strangers like I invented the meeting."
#    - Very lived-in hurried-text moment; ending image is a touch muddy.
# 5. "At 1% I type faster than I ever have: 'outside, blue jacket, if I
#    vanish follow the-' then enjoy nature involuntarily."
#    - Good urgency, but two jokes compete and dilute each other.
# 6. "At 1%, I don't save battery, I perform CPR on settings: brightness
#    down, Bluetooth off, hope up, dignity gone."
#    - Tight list rhythm; CPR/settings angle is familiar.
# 7. "At 1% I negotiate with my phone like a hostage negotiator: 'Stay with
#    me, the charger is right there.'"
#    - Instantly recognisable pleading, but no unexpected reveal yet.
# 8. "At 1% my phone becomes honest: '1%' means say goodbye to whoever
#    you're mid-argument with."
#    - Warm and neat, but the turn is gentle rather than surprising.
# 9. "At 1% I forgive everyone, dim the screen, and promise to buy a cable
#    that isn't held together by hope."
#    - Specific cable detail; three beats spread the laugh thin.
# 10. "At 1% I whisper 'stay with me' and my phone uses its last energy on
#     an app update."
#     - Best bones: pleading + betrayal reveal. Needs the unused-app
#       detail sharpened and the wording tightened to land in one breath.

# Revision: 'dying breath' raises the pleading stakes, and 'never opened'
# makes the betrayal exact and lived-in; punch word lands last.
TEXT = "At 1% I whisper 'stay with me' to my phone, and it spends its dying breath updating an app I have never opened."

assert 1 <= len(TEXT) <= 140
assert "\n" not in TEXT

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT + "\n")
