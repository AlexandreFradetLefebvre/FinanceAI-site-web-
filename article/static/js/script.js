document.addEventListener('click', e => {
    const isDropdownButton = e.target.matches("[data-dropdown-button]")
    if (!isDropdownButton && e.target.closest("[data-dropdown]") != null) return

    let currentDropdown
    if (isDropdownButton) {
        currentDropdown = e.target.closest("[data-dropdown]")
        currentDropdown.classList.toggle("active")
    }

    document.querySelectorAll("[data-dropdown].active").forEach(dropdown => {
        if (dropdown === currentDropdown) return
        dropdown.classList.remove("active")
    })
})






$(document).ready(function() {
    // home page
    $(".section-small").waypoint(function () {
        $(".section-small").addClass("animate__animated animate__fadeIn");
    }, {offset: "70%"});
    $(".section.first").waypoint(function () {
        $(".section.first").addClass("animate__animated animate__fadeIn");
    }, {offset: "70%"});
    $(".section.no-top-padding").waypoint(function () {
        $(".section.no-top-padding").addClass("animate__animated animate__fadeIn");
    }, {offset: "70%"});
    $(".section.no-padding").waypoint(function () {
        $(".section.no-padding").addClass("animate__animated animate__fadeInLeftBig");
    }, {offset: "70%"});
    $(".section.forcasting").waypoint(function () {
        $(".section.forcasting").addClass("animate__animated animate__fadeIn");
    }, {offset: "70%"});
    // about us page
    $(".fadeIn1").waypoint(function () {
        $(".fadeIn1").addClass("animate__animated animate__fadeIn")   
    }, {offset: "80%"});
    $(".fadeIn2").waypoint(function () {
        $(".fadeIn2").addClass("animate__animated animate__fadeIn")   
    }, {offset: "80%"});
    $(".fadeIn3").waypoint(function () {
        $(".fadeIn3").addClass("animate__animated animate__fadeIn")   
    }, {offset: "80%"});
    $(".fadeIn4").waypoint(function () {
        $(".fadeIn4").addClass("animate__animated animate__fadeIn")   
    }, {offset: "80%"});
    $(".fadeIn5").waypoint(function () {
        $(".fadeIn5").addClass("animate__animated animate__fadeIn")   
    }, {offset: "80%"});
    $(".fadeIn6").waypoint(function () {
        $(".fadeIn6").addClass("animate__animated animate__fadeIn")   
    }, {offset: "80%"});

    $(".fadeInLeft1").waypoint(function () {
        $(".fadeInLeft1").addClass("animate__animated animate__fadeInLeftBig");
    }, {offset: "80%"});
    $(".fadeInLeft2").waypoint(function () {
        $(".fadeInLeft2").addClass("animate__animated animate__fadeInLeftBig");
    }, {offset: "80%"});
    $(".fadeInLeft3").waypoint(function () {
        $(".fadeInLeft3").addClass("animate__animated animate__fadeInLeftBig");
    }, {offset: "80%"});
    $(".fadeInLeft4").waypoint(function () {
        $(".fadeInLeft4").addClass("animate__animated animate__fadeInLeftBig");
    }, {offset: "80%"});

});