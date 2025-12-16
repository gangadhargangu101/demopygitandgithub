*** Settings ***
Library    SeleniumLibrary

*** Variables ***
${BROWSER}          Chrome
${URL}              https://www.w3schools.com/jsref/tryit.asp?filename=tryjsref_alert
${INPUT_URL}        https://www.google.com

${SEARCH_BOX}       //textarea[@name='q']
${DUMMY_BUTTON}     //button[@id='demo']
${DROPDOWN_PAGE}    https://www.w3schools.com/tags/tryit.asp?filename=tryhtml_select
${DROPDOWN}         //select[@id='cars']


*** Test Cases ***
Full Automation Demo - All Methods
    Open Browser    ${URL}    ${BROWSER}
    Maximize Browser Window
    Capture Page Screenshot
    Select Frame    id=iframeResult
    Wait Until Element Is Visible    //button[text()='Try it']    10
    Click Element    //button[text()='Try it']
    Alert Should Be Present
    Handle Alert    accept=yes
    Unselect Frame
    Go To    ${INPUT_URL}
    Wait Until Page Contains Element    ${SEARCH_BOX}
    Input Text    ${SEARCH_BOX}    Robot Framework tutorials
    Press Keys    ${SEARCH_BOX}    ENTER
    Sleep    2
    Go Back
    Sleep    1
    Go Forward
    Sleep    1
    Reload Page
    Execute JavaScript    window.scrollBy(0, 300)
    Capture Page Screenshot
    Execute JavaScript    window.open("https://example.com","_blank");
    Switch Window         NEW
    Page Should Contain   Example Domain
    Capture Page Screenshot
    Switch Window         title=W3Schools Tryit Editor
    Go To    ${DROPDOWN_PAGE}
    Select Frame    id=iframeResult
    Wait Until Element Is Visible    ${DROPDOWN}
    Select From List By Label    ${DROPDOWN}    Volvo
    Sleep    1
    Select From List By Value    ${DROPDOWN}    sa
    Sleep    1
    Select From List By Index    ${DROPDOWN}    2
    Unselect Frame
    Go To    https://swisnl.github.io/jQuery-contextMenu/demo.html
    Wait Until Element Is Visible    //span[text()='right click me']
    Mouse Over    //span[text()='right click me']
    Press Keys    //span[text()='right click me']    SHIFT
    Page Should Contain    right click me
    Close All Browsers
