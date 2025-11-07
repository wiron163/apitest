import pandas as pd
import requests, pytest, json, jsonpath, os, allure
from string import Template
from globalVal import gVar

filePath = 'apiTestCase.xlsx'

ada = pd.read_excel(filePath, keep_default_na=False)

testData = ada.to_dict(orient= 'records')
# print(testData)

globalVar = gVar().showDict()

@pytest.mark.parametrize("caseInfo", testData)
def testCaseExec(caseInfo):
    
    url = caseInfo["URL"]

    if "$" in url:
        url = Template(url).substitute(globalVar)
    
    print(url)
    
    rep = requests.request(
        method=caseInfo["Method"],
        url=url,
        headers=json.loads(caseInfo["HeadParas"]),
        json=json.loads(caseInfo["JsonParas"]),
        verify=False
    )
    
    print(rep.status_code,rep.content)
    # print(rep.status_code, rep.json)

    if caseInfo["ExtractPara"] !='' :
        print(isinstance(rep.content, str))
        print(rep.json())
        lst = jsonpath.jsonpath(rep.json(),'$..'+caseInfo["ExtractPara"])
        gVar().setDict(caseInfo["ExtractPara"], lst[0])
    
    assert rep.status_code == caseInfo["ExpectCode"]



if __name__ == '__main__':
    pytest.main(['-s','-v','--capture=sys','Test_framework.py','--clean-alluredir','--alluredir=allure-results'])
    # print(globalVar)
    os.system(r"allure generate -c -o TestResult")