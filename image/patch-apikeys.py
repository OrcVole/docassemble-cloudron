"""ADR 0010: read API key permissions consistently.

One function decides what permission list a stored API key record carries, and every reader and
writer of that list goes through it or writes the same field. `permissions` is that field; `limits`
is read only for a record that has no `permissions` at all.

Usage: patch-apikeys.py <site-packages>/docassemble/webapp/api
Every block must be found exactly once, or the build stops and nothing is written.
"""
import os
import sys

HELPERS = [
    # The one place that reads the list out of a record.
    ("""def add_api_key(user_id, name, method, allowed, permissions=None):
""",
     """def stored_permissions(info):
    # Cloudron package, ADR 0010.
    if 'permissions' in info:
        return info['permissions'] or []
    return info.get('limits') or []


def add_api_key(user_id, name, method, allowed, permissions=None):
"""),
    # Records returned to the API always carry `permissions`.
    ("""            logmessage("API information could not be unpacked.")
            continue
        if name is not None:
""",
     """            logmessage("API information could not be unpacked.")
            continue
        info['permissions'] = stored_permissions(info)  # Cloudron package, ADR 0010.
        info.pop('limits', None)
        if name is not None:
"""),
    # An update starts from the current list and leaves one field behind.
    ("""        return False
    if name is not None:
        info['name'] = name
""",
     """        return False
    info['permissions'] = list(stored_permissions(info))  # Cloudron package, ADR 0010.
    info.pop('limits', None)
    if name is not None:
        info['name'] = name
"""),
    ("""    if current_user.has_role('admin') and 'limits' in info and len(info['limits']) > 0:
        current_user.limited_api = True
        current_user.limits = info['limits']
""",
     """    if current_user.has_role('admin') and len(stored_permissions(info)) > 0:  # Cloudron package, ADR 0010.
        current_user.limited_api = True
        current_user.limits = stored_permissions(info)
"""),
]

VIEWS = [
    ("""from .forms import APIKey
""",
     """from .forms import APIKey
from .helpers import stored_permissions  # Cloudron package, ADR 0010.
"""),
    # The new-key form writes the same field as every other writer.
    ("""            info = {'name': form.name.data, 'method': form.method.data, 'constraints': constraints, 'limits': permissions_data}
""",
     """            info = {'name': form.name.data, 'method': form.method.data, 'constraints': constraints, 'permissions': permissions_data}  # Cloudron package, ADR 0010.
"""),
    # The edit form shows the list that is in force.
    ("""                    if 'permissions' in info:
                        form.permissions.data = info['permissions']
                    else:
                        form.permissions.data = []
""",
     """                    form.permissions.data = stored_permissions(info)  # Cloudron package, ADR 0010.
"""),
]


def patched(path, edits):
    src = open(path, encoding="utf-8").read()
    for number, (old, new) in enumerate(edits, 1):
        found = src.count(old)
        if found != 1:
            sys.exit(f"patch-apikeys: {os.path.basename(path)} block {number}: expected exactly once, "
                     f"found {found}; upstream changed, revisit ADR 0010")
        src = src.replace(old, new)
    # Anything else that names the second field is a new reader or writer this patch has not seen.
    left = [line.strip() for line in src.splitlines()
            if ("'limits'" in line or '"limits"' in line)
            and "info.get('limits')" not in line and "info.pop('limits', None)" not in line]
    if left:
        sys.exit(f"patch-apikeys: {os.path.basename(path)}: unexpected use of 'limits': {left}; "
                 "revisit ADR 0010")
    return src


base = sys.argv[1]
results = {os.path.join(base, name): patched(os.path.join(base, name), edits)
           for name, edits in (("helpers.py", HELPERS), ("views.py", VIEWS))}
for path, src in results.items():
    compile(src, path, "exec")
    open(path, "w", encoding="utf-8").write(src)
print("patch-apikeys: API key permissions are read consistently")
