*** Settings ***
Library    SeleniumLibrary

*** Test Cases ***
Open Google And Search
    Open Browser    https://www.google.com    chrome
    Maximize Browser Window
    Input Text    name:q    Selenium
    Press Keys    name:q    ENTER
    Sleep    3
    Close Browser
