"""
 Contact Manager (Strings + Dictionaries + Functions)

This is a simple contact manager that lets you:
- Add a contact (create_contact)
- Update a contact (update_contact)
- Delete a contact (delete_contact)
- Find one contact (find_contact)
- List all contacts (list_contacts)

Data shape:
contacts = {
    "First Last": {"first": "First", "last": "Last", "number": "###-###-####"}
}

Quick Start (example):
----------------------
>>> create_contact("Jane", "Doe", "555-111-2222")
 Added/updated: Jane Doe — 555-111-2222

>>> update_contact("Jane", "Doe", "555-222-3333")
  Updated: Jane Doe — 555-222-3333

>>> print(list_contacts())
Jane Doe                 | 📞 555-222-3333

>>> delete_contact("Jane", "Doe")
  Deleted: Jane Doe
"""

# Dictionary to hold all contacts in memory
# Key: "First Last" (string), Value: dictionary with 'first', 'last', 'number'
contacts: dict[str, dict[str, str]] = {}


def _key(first: str, last: str) -> str:
    """
    Create a standardized key for contact storage.

    Args:
        first (str): First name
        last (str): Last name

    Returns:
        str: Full name with proper capitalization, e.g. "John Doe"

    Example:
        >>> _key("  john ", "DOE")
        'John Doe'
    """
    return f"{first.strip().title()} {last.strip().title()}"


def create_contact(first: str, last: str, number: str) -> None:
    """
    Add or update a contact in the global contacts dictionary.

    Args:
        first (str): First name
        last (str): Last name
        number (str): Phone number (any string format, e.g. '555-123-4567')

    Returns:
        None

    Behavior:
        - If the contact does not exist, it is created.
        - If the contact already exists, it is overwritten with the new number.

    Example:
        >>> create_contact("Jane", "Doe", "555-111-2222")
         Added/updated: Jane Doe — 555-111-2222
    """
    key = _key(first, last)  # Generate key from first + last
    contacts[key] = {
        "first": first.strip().title(),
        "last": last.strip().title(),
        "number": str(number).strip()
    }
    print(f" Added/updated: {key} — {contacts[key]['number']}")


def update_contact(first: str, last: str, new_number: str) -> bool:
    """
    Update an existing contact’s phone number.

    Args:
        first (str): First name
        last (str): Last name
        new_number (str): The new phone number to store

    Returns:
        bool: True if the contact was updated, False if not found

    Example:
        >>> update_contact("John", "Smith", "404-555-1234")
          Updated: John Smith — 404-555-1234
        True
    """
    key = _key(first, last)
    if key in contacts:
        contacts[key]["number"] = str(new_number).strip()
        print(f"  Updated: {key} — {contacts[key]['number']}")
        return True
    print(f"  Contact not found: {key}")
    return False


def delete_contact(first: str, last: str) -> bool:
    """
    Delete a contact from the dictionary.

    Args:
        first (str): First name
        last (str): Last name

    Returns:
        bool: True if the contact was deleted, False if not found

    Example:
        >>> delete_contact("Jane", "Doe")
        🗑️ Deleted: Jane Doe
        True
    """
    key = _key(first, last)
    if key in contacts:
        del contacts[key]
        print(f"🗑️  Deleted: {key}")
        return True
    print(f"  Contact not found: {key}")
    return False


def find_contact(first: str, last: str) -> dict | None:
    """
    Find and return a single contact dictionary.

    Args:
        first (str): First name
        last (str): Last name

    Returns:
        dict | None: Contact dictionary if found, None otherwise

    Example:
        >>> find_contact("John", "Smith")
        {'first': 'John', 'last': 'Smith', 'number': '404-555-1234'}
    """
    return contacts.get(_key(first, last))


def list_contacts() -> str:
    """
    Return all contacts as a formatted string.

    Returns:
        str: Multi-line string of contacts in the format:
             'Full Name               |  Number'

    Example:
        >>> print(list_contacts())
        Jane Doe                 |  555-111-2222
        John Smith               |  404-555-1234
    """
    if not contacts:
        return "No contacts yet."
    lines = []
    for full_name, data in sorted(contacts.items()):
        lines.append(f"{full_name:<25} |  {data['number']}")
    return "\n".join(lines)


if __name__ == "__main__":
    # Demo usage (only runs if file executed directly)
    # Shows how the functions work in sequence
    create_contact("jane", "doe", "555-111-2222")
    create_contact("john", "smith", "404-555-9000")
    update_contact("john", "smith", "404-555-1234")

    print("\n📒 Contact List")
    print(list_contacts())

    delete_contact("jane", "doe")

    print("\n📒 Contact List (after delete)")
    print(list_contacts())
