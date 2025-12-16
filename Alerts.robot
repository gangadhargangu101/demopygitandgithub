*** Settings ***

Documentation   Working with different alert boxes

Library     SeleniumLibrary

*** Variables ***

${URL}      https://qavbox.github.io/demo/alerts/

${alert_text}       Have a nice day!!!

${PROMPT_DATA}      Suman Gangopadhyay

${CONFIRM_ALERT_BOX_OK_TEXT}   You pressed OK!

${CONFIRM_ALERT_BOX_DISMISS_TEXT}    You pressed Cancel!

*** Test Cases ***

TestCase-1

   [Documentation]     open automation

   [Tags]      suman-1

   Open Browser    ${URL}      chrome

   Maximize Browser Window

   Set Browser Implicit Wait    10s


TestCase-working with simple alert box

   [Documentation]     working with simple alert box

   [Tags]      suman-2

   Click Button    xpath=//input[@value=’Submit’]

   Alert Should Be Present    ${alert_text}    ACCEPT

TestCase-working with Prompt alert

   [Documentation]     working with Prompt alert

   [Tags]      suman-3

   Click Button    xpath=//input[@value=’PromptMe’]

   Input Text Into Alert    ${PROMPT_DATA}     action=ACCEPT

   Page Should Contain    Hello Suman Gangopadhyay! How are you today?

   Sleep    3s

TestCase-working with Confirm Dialog Box

   [Documentation]     working with Confirm Dialog Box

   [Tags]      suman-4

   Click Button    xpath=//input[@value=’Confirm’]

   Handle Alert    ACCEPT

#    Handle Alert    DISMISS

   Page Should Contain    ${CONFIRM_ALERT_BOX_OK_TEXT}    You pressed OK!

   Sleep    3s


TestCase-5

   [Documentation]     shutdown automation

   [Tags]      suman-5

   Close All Browsers

