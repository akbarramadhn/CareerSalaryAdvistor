(() => {
    const win = window.parent;
    const doc = win.document;

    if (win.__careerNavbarEventsInitialized) return;

    win.__careerNavbarEventsInitialized = true;

    function closeMenu() {
        const toggle = doc.getElementById("navToggle");
        const menu = doc.getElementById("mobileMenu");

        if (!toggle || !menu) return;

        toggle.classList.remove("active");
        menu.classList.remove("open");

        toggle.setAttribute("aria-expanded", "false");
        toggle.setAttribute("aria-label", "Buka navigasi");
    }

    function openMenu() {
        const toggle = doc.getElementById("navToggle");
        const menu = doc.getElementById("mobileMenu");

        if (!toggle || !menu) return;

        toggle.classList.add("active");
        menu.classList.add("open");

        toggle.setAttribute("aria-expanded", "true");
        toggle.setAttribute("aria-label", "Tutup navigasi");
    }

    function scrollToTarget(target, href) {
        if (!target) return;

        target.scrollIntoView({
            behavior: "smooth",
            block: "start"
        });

        win.history.replaceState(null, "", href);
    }

    // Hamburger button
    doc.addEventListener("click", (event) => {
        const toggle = event.target.closest("#navToggle");

        if (!toggle) return;

        event.preventDefault();

        const menu = doc.getElementById("mobileMenu");

        if (!menu) return;

        if (menu.classList.contains("open")) {
            closeMenu();
        } else {
            openMenu();
        }
    });

    // Navigation links
    doc.addEventListener("click", (event) => {
        const link = event.target.closest(
            ".nav-brand, .desktop-nav-link, .mobile-nav-link, .nav-cta, .mobile-cta"
        );

        if (!link) return;

        const href = link.getAttribute("href");

        if (!href || !href.startsWith("#")) return;

        const target = doc.getElementById(href.substring(1));

        if (!target) return;

        event.preventDefault();

        closeMenu();
        scrollToTarget(target, href);
    });

    // Close menu when clicking outside
    doc.addEventListener("click", (event) => {
        const menu = doc.getElementById("mobileMenu");
        const toggle = doc.getElementById("navToggle");

        if (!menu || !toggle) return;

        if (
            !menu.contains(event.target) &&
            !toggle.contains(event.target)
        ) {
            closeMenu();
        }
    });

    // Close menu with Escape key
    doc.addEventListener("keydown", (event) => {
        if (event.key === "Escape") {
            closeMenu();
        }
    });

    // Close menu when returning to desktop screen
    win.addEventListener("resize", () => {
        if (win.innerWidth > 760) {
            closeMenu();
        }
    });
})();