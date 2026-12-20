document.addEventListener("DOMContentLoaded", () => {
    const reduced = matchMedia("(prefers-reduced-motion: reduce)").matches;
    initHeaderScroll();
    initMobileMenu();
    initScrollAnimations(reduced);
    initParallax(reduced);
});

const onScrollRaf = (fn) => {
    let ticking = false;
    addEventListener("scroll", () => {
        if (!ticking) {
            ticking = true;
            requestAnimationFrame(() => { fn(); ticking = false; });
        }
    }, { passive: true });
};

function initHeaderScroll() {
    const header = document.getElementById("mainHeader");
    if (header) {
        const update = () => header.classList.toggle("header-scrolled", scrollY > 50);
        update();
        onScrollRaf(update);
    }

    document.querySelectorAll("[data-dropdown]").forEach((dd) => {
        const btn = dd.querySelector(".nav-dropdown-trigger");
        if (!btn) return;
        const set = (open) => {
            dd.classList.toggle("is-open", open);
            btn.setAttribute("aria-expanded", String(open));
        };
        btn.addEventListener("click", (e) => {
            e.stopPropagation();
            set(!dd.classList.contains("is-open"));
        });
        document.addEventListener("click", (e) => { if (!dd.contains(e.target)) set(false); });
        document.addEventListener("keydown", (e) => { if (e.key === "Escape") set(false); });
    });
}

function initMobileMenu() {
    const toggle = document.getElementById("mobileMenuToggle");
    const drawer = document.getElementById("mobileDrawer");
    if (!toggle || !drawer) return;

    const closeBtn = document.getElementById("mobileMenuClose");
    const setOpen = (open, restoreFocus) => {
        drawer.classList.toggle("is-open", open);
        drawer.setAttribute("aria-hidden", String(!open));
        toggle.setAttribute("aria-expanded", String(open));
        document.body.classList.toggle("drawer-open", open);
        if (open && closeBtn) closeBtn.focus();
        else if (!open && restoreFocus) toggle.focus();
    };

    toggle.addEventListener("click", () => setOpen(!drawer.classList.contains("is-open"), true));
    drawer.querySelectorAll("[data-drawer-close]").forEach((el) => {
        el.addEventListener("click", () => setOpen(false, el === closeBtn));
    });
    document.addEventListener("keydown", (e) => {
        if (e.key === "Escape" && drawer.classList.contains("is-open")) setOpen(false, true);
    });
}

function initScrollAnimations(reduced) {
    const items = document.querySelectorAll("[data-animate]");
    if (!items.length) return;
    if (reduced || !("IntersectionObserver" in window)) {
        items.forEach((el) => el.classList.add("is-visible"));
        return;
    }
    const io = new IntersectionObserver((entries, obs) => {
        entries.forEach((entry) => {
            if (entry.isIntersecting) {
                entry.target.classList.add("is-visible");
                obs.unobserve(entry.target);
            }
        });
    }, { threshold: 0.15 });
    items.forEach((el) => io.observe(el));
}

function initParallax(reduced) {
    if (reduced) return;
    const layers = document.querySelectorAll("[data-parallax]");
    if (!layers.length) return;

    onScrollRaf(() => {
        const vh = innerHeight || 800;
        layers.forEach((el) => {
            const r = el.parentElement.getBoundingClientRect();
            if (r.bottom < 0 || r.top > vh) return;
            el.style.transform = `translate3d(0,${(((r.top + r.height / 2 - vh / 2) / vh) * 32).toFixed(1)}px,0)`;
        });
    });
}
