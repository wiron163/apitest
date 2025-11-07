# This code sample uses the 'requests' library:
# http://docs.python-requests.org
import requests
from string import Template
import json, jsonpath

# url = "https://lapxdo09d.intranet.hkbea.com/rest/api/2/issue"
url = "https://lapxdo09d.intranet.hkbea.com/rest/api/2/issue/${key}"

globalVar = {'key': 'AAA-82'}

if "$" in url:
  url = Template(url).substitute(globalVar)
print(url)

# headers = {
#   "Accept": "application/json",
#   "Content-Type": "application/json",
#   "Authorization": "Bearer NTU2ODE1OTE0ODE3OmtLPunYzG6IJWBExUhEzVlXIVGf"
# }

# data = {
#     "fields": {
#              "project": { "key":  "AAA"  },
#               "summary": "New task created VIA postman",
#               "description": "test demo",
#               "issuetype": {
#                                "name": "Story"
#                         }
#               }
#  }

# response = requests.request(
#    "POST",
#    url,
#    headers=headers,
#    json=data,
#    verify=False
# )

# print(response.status_code,response.content)
# print(response.status_code)
# print(response.json())
# print(jsonpath.jsonpath(response.json(),'$..key')[0])
# print(jsonpath.jsonpath(data, '$..project'))