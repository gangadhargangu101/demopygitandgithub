*** Settings ***
Library    SeleniumLibrary

*** Variables ***
${url}                  https://www.amazon.in/
${Browser}              chrome
${HElloSignin}          //*[@id="nav-link-accountList-nav-line-1"]
${Email}                //*[@id="ap_email_login"]
${Email_Enter}          gangadhargangu101@gmail.com
${Continue}             //*[@type="submit"]
${password}             //*[@id="ap_password"]
${password_enter}       Gangu@1435
${signin}               //*[@id="signInSubmit"]
${double_click_url}     https://demoqa.com/buttons
${double_btn}           //*[@id="doubleClickBtn"]
${insta_usernmae}       //*[@name="username"]
${insta_user_value}     nenunuvu99
${Insta_password}       //*[@name="password"]
${mouse_hover_on_account}       //*[@id="nav-link-yourAccount"]

${drag_url}             https://demoqa.com/droppable
${drag_box}             //*[@id="draggable"]
${drop_box}             //*[@id="droppable"]

*** Keywords ***
open browserss
    Open Browser    ${url}    ${Browser}
    Maximize Browser Window
    Sleep    2s

LOGin amazon
    Wait Until Element Is Visible    ${HElloSignin}    10s
    Click Element    ${HElloSignin}

    Input Text    ${Email}    ${Email_Enter}
    Click Element    ${Continue}

    Input Text    ${password}    ${password_enter}
    Click Element    ${signin}

Mouse actions
    Mouse Over     ${mouse_hover_on_account}
    Sleep   3s

switching window
    Execute JavaScript    window.open("https://www.instagram.com/")
    Sleep    2s
    ${windows}=    Get Window Handles
    Switch Window    ${windows}[1]

    Input Text    ${insta_usernmae}    ${insta_user_value}
    Sleep    3s

    Press Keys    ${insta_usernmae}    BACKSPACE
    Sleep    2s
    Press Keys    ${insta_usernmae}    CTRL+A
    Sleep    2s
    Press Keys    ${insta_usernmae}    CTRL+C
    Sleep    2s
    Press Keys    ${insta_usernmae}    CTRL+A
    Sleep    2s
    Press Keys    ${insta_usernmae}    BACKSPACE
    Sleep    2s
    Press Keys      ${Insta_password}    CTRL+V

    Clear Element Text    ${insta_usernmae}
    Sleep   5s

    Title Should Be    Instagram
    Go To    https://www.flipkart.com/


navigations
    Reload Page

    Sleep   2s
    Go Back

    Sleep   2s
    Execute JavaScript    history.forward()

double click test
    Go To    ${double_click_url}
    Wait Until Element Is Visible    ${double_btn}    10s
    Double Click Element    ${double_btn}
    Sleep    2s

drag and drop test
    Go To    ${drag_url}
    Sleep    2s
    Drag And Drop      ${drag_box}    ${drop_box}

Checkbox Demo
    Go To    https://the-internet.herokuapp.com/checkboxes
    Sleep    1s

    Select Checkbox    (//input[@type='checkbox'])[1]
    Unselect Checkbox  (//input[@type='checkbox'])[2]
    Checkbox Should Be Selected          (//input[@type='checkbox'])[1]
    Checkbox Should Not Be Selected      (//input[@type='checkbox'])[2]

Frame Demo
    Go To    https://demoqa.com/frames
    Sleep    2s

    Select Frame    id=frame1
    Sleep    2s
    Page Should Contain    This is a sample page
    Unselect Frame
    Sleep    1s

    Select Frame    id=frame2
    Sleep    2s
    Page Should Contain    This is a sample page
    Unselect Frame
    Sleep    1s


closing Browser
    Close Browser

closing all Browser
    Close All Browsers



*** Test Cases ***
my amazon.in
    open browserss
    LOGin amazon
    Mouse actions
    switching window
    navigations
    double click test
    drag and drop test
    Checkbox Demo
    Frame Demo
    closing Browser
    closing all Browser
