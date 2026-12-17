
allowed_teams = {
    "Bug": ["Engineering"],
    "Feature Request": ["Product"],
    "UX Issue": ["Design"],
    "Service Issue": ["Customer Support", "Operations"],
    "Other": ["Unassigned"]
}

category = "Feature Request"
responsible_team = "Engineering"

# Check whether the assigned team is allowed
if responsible_team in allowed_teams
]:
    print("Validation passed")
else:
    print("Business rule violation")
