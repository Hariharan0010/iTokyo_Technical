s1 = int(input("Enter Score 1:"))
s2 = int(input("Enter Score 2:"))
s3 = int(input("Enter Score 3:"))

if s1 < 40 or s2 < 40 or s3 < 40:
    print("Not qualified")
else:
    avg = (s1 + s2 + s3) / 3

    if avg >= 85:
        award = "Gold"
    elif avg >= 70:
        award = "Silver"
    else:
        award = "Bronze"

    print(f"Average: {avg:.2f}")
    print(award)