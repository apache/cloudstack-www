# Licensed to the Apache Software Foundation (ASF) under one
# or more contributor license agreements.  See the NOTICE file
# distributed with this work for additional information
# regarding copyright ownership.  The ASF licenses this file
# to you under the Apache License, Version 2.0 (the
# "License"); you may not use this file except in compliance
# with the License.  You may obtain a copy of the License at
#
#   http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing,
# software distributed under the License is distributed on an
# "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY
# KIND, either express or implied.  See the License for the
# specific language governing permissions and limitations
# under the License.

import sys
import unicodedata
from pathlib import Path

import requests
from bs4 import BeautifulSoup

WHO_PAGE = Path(__file__).resolve().parent.parent / "src" / "pages" / "who.mdx"


def sort_key(person):
    """Sorts by name, ignoring case and accents, in the same order on every system."""
    name, apache_id = person
    letters = unicodedata.normalize("NFKD", name.casefold())
    return "".join(c for c in letters if not unicodedata.combining(c)), apache_id


def read_name(cell):
    """Returns the name without the extra homepage links that can follow it, as in "Name | +"."""
    return cell.get_text().split(" | ")[0].strip()


def fetch_cloudstack_members():
    url = "https://people.apache.org/committers-by-project.html#cloudstack"
    response = requests.get(url, timeout=60)
    response.encoding = 'utf-8'
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    pmc_section = soup.find("h2", {"id": "cloudstack-pmc"})
    committers_section = soup.find("h2", {"id": "cloudstack"})

    pmc_members = []
    committers = []

    if pmc_section:
        pmc_table = pmc_section.find_next("table")
        if pmc_table:
            rows = pmc_table.find_all("tr")[1:]  # Skip header row
            for row in rows:
                columns = row.find_all("td")
                if len(columns) >= 2:
                    name = read_name(columns[1])
                    svn_id = columns[0].text.strip()
                    pmc_members.append((name, svn_id))

    if committers_section:
        committers_table = committers_section.find_next("table")
        if committers_table:
            rows = committers_table.find_all("tr")[1:]  # Skip header row
            for row in rows:
                columns = row.find_all("td")
                if len(columns) >= 2:
                    name = read_name(columns[1])
                    svn_id = columns[0].text.strip()
                    committers.append((name, svn_id))

    return pmc_members, committers

def generate_markdown(pmc_members, committers):
    # Sort the members alphabetically by their names
    pmc_members.sort(key=sort_key)
    committers.sort(key=sort_key)
    with open(WHO_PAGE, "w", encoding="utf-8") as f:
        f.write("""---
title: Apache CloudStack Project Membership
---

# Apache CloudStack Project Members

PMC Information: https://projects.apache.org/committee.html?cloudstack

Board Minutes: https://whimsy.apache.org/board/minutes/CloudStack.html

````mdx-code-block
import VP from "@site/src/components/VP";

<VP/>
````

""")

        f.write("The following data is subject to change. The up-to-date information can be found on <a href=\"http://people.apache.org/committers-by-project.html#cloudstack-pmc\">the Apache Peoples site</a>:\n\n")

        f.write("**PMC members (also in the [Committers](#committers) group)**:\n\n")
        for name, id in pmc_members:
            f.write(f"- {name}  ({id})\n")

        f.write("\n**<a name=\"committers\">Committers</a>**:\n\n")
        for name, id in committers:
            f.write(f"- {name}  ({id})\n")
    print(f"{WHO_PAGE} has been generated with {len(pmc_members)} PMC members and {len(committers)} committers")

def main():
    pmc_members, committers = fetch_cloudstack_members()
    if not pmc_members or not committers:
        sys.exit("No PMC members or committers found, who.mdx was not changed")
    generate_markdown(pmc_members, committers)

if __name__ == "__main__":
    main()
