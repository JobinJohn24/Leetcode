"""LeetCode 175: Combine Two Tables (Python 3 learning version).

Overview: For every person, return first and last name plus matching city and
state. Keep people with no address and use None for missing address fields.
Approach: This models a SQL LEFT JOIN by indexing addresses by PersonId.
Implementation: This Python version illustrates the join logic. LeetCode 175
is SQL-only, so this method is not a native LeetCode submission.
"""

from typing import Any, Dict, List, Optional


class Solution:
    def combineTwoTables(
        self,
        persons: List[Dict[str, Any]],
        addresses: List[Dict[str, Any]],
    ) -> List[List[Optional[str]]]:
        address_by_person_id = {
            address["PersonId"]: address for address in addresses
        }
        result: List[List[Optional[str]]] = []

        for person in persons:
            address = address_by_person_id.get(person["PersonId"])
            city = address["City"] if address is not None else None
            state = address["State"] if address is not None else None
            result.append([person["FirstName"], person["LastName"], city, state])

        return result