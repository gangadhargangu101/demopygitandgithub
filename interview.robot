*** Settings ***
Library     SeleniumLibrary

*** Variables ***
${Browser}      Chrome
${url}          https://www.amazon.in/

*** Keywords ***
open Browersss
    Open Browser     ${url}         ${Browser}
    Maximize Browser Window
    sleep  3

login amazon
    Double Click Element   //*[@id="nav-link-accountList-nav-line-1"]
    Input Text      //*[@id="ap_email_login"]         9063325374
    Click Element       //*[@id="continue"]
    #Wait Until Element Is Visible       //*[@id="auth-login-via-otp-btn"]       10s
    Click Element    //*[@id="auth-login-via-otp-btn"]


*** Test Cases ***
login amazonss
    open Browersss
    login amazon


