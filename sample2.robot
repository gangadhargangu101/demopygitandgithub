*** Settings ***
Library    SeleniumLibrary
Test Setup    Open Browser To Google
Test Teardown    Close Browser

*** Variables ***
${BROWSER}    chrome
${URL}        https://www.google.com

*** Test Cases ***
Search For Selenium
    Search Something    Selenium

Search For Python
    Search Something    Python

*** Keywords ***
Open Browser To Google
    Open Browser    ${URL}    ${BROWSER}
    Maximize Browser Window
    Sleep    2

Search Something
    [Arguments]    ${TEXT}
    Input Text    name:q    ${TEXT}
    Press Keys    name:q    ENTER
    Sleep    3
