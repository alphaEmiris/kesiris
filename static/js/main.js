document.addEventListener("DOMContentLoaded", function () {

    const header = document.getElementById("mainHeader");


    /*
    ============================================================
    HEADER SCROLL
    ============================================================
    */

    window.addEventListener("scroll", function () {

        if (window.scrollY > 50) {

            header.classList.add("header-scrolled");

        } else {

            header.classList.remove("header-scrolled");

        }

    });


    /*
    ============================================================
    MOBILE MENU
    ============================================================
    */

    const navLinks = document.querySelectorAll(
        ".navbar-nav .nav-link"
    );

    const navbarCollapse = document.querySelector(
        ".navbar-collapse"
    );


    navLinks.forEach(function (link) {

        link.addEventListener("click", function () {

            if (
                navbarCollapse &&
                navbarCollapse.classList.contains("show")
            ) {

                const bsCollapse =
                    bootstrap.Collapse.getInstance(
                        navbarCollapse
                    );

                if (bsCollapse) {
                    bsCollapse.hide();
                }

            }

        });

    });

});