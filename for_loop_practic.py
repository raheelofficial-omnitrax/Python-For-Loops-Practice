# =====================================================
# 🐍 Python For Loops Practice
#
# Topics:
# - For loops
# - Range function
# - Reverse iteration
# - Step parameter
# - Iterating through strings
# - Break and continue keywords
# =====================================================


# ==========================
# Iterate Forward
# ==========================

for x in range(1, 11):
    print(x)


# ==========================
# Iterate Backward
# ==========================

for x in reversed(range(1, 11)):
    print(x)

print("🎉 Happy New Year!")


# ==========================
# Range with Step Parameter
# ==========================

for x in range(1, 11, 2):
    print(x)


# ==========================
# Iterate Over a String
# ==========================

credit_card = "1234-5678-9012-3456"

for x in credit_card:
    print(x)


# ==================================
# Useful Keywords:
# break and continue
# ==================================


# ==========================
# Continue Keyword
# Skip a specific value
# ==========================

for x in range(1, 21):
    if x == 13:
        continue

    print(x)


# ==========================
# Break Keyword
# Stop the loop completely
# ==========================

for x in range(1, 21):
    if x == 13:
        break

    print(x)