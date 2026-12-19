(() => {
  "use strict";

  // Replace these sample details before publishing your website.
  const SITE_CONFIG = {
    contactEmail: "hello@example.com",
    whatsappNumber: ""
  };

  const menuButton = document.querySelector(".menu-toggle");
  const navigation = document.querySelector(".primary-nav");

  const closeMenu = () => {
    if (!menuButton || !navigation) return;
    menuButton.setAttribute("aria-expanded", "false");
    menuButton.setAttribute("aria-label", "Open navigation");
    navigation.classList.remove("is-open");
  };

  if (menuButton && navigation) {
    menuButton.addEventListener("click", () => {
      const isOpen = menuButton.getAttribute("aria-expanded") === "true";
      menuButton.setAttribute("aria-expanded", String(!isOpen));
      menuButton.setAttribute("aria-label", isOpen ? "Open navigation" : "Close navigation");
      navigation.classList.toggle("is-open", !isOpen);
    });

    navigation.querySelectorAll("a").forEach((link) => {
      link.addEventListener("click", closeMenu);
    });

    document.addEventListener("keydown", (event) => {
      if (event.key === "Escape" && navigation.classList.contains("is-open")) {
        closeMenu();
        menuButton.focus();
      }
    });

    document.addEventListener("click", (event) => {
      if (navigation.classList.contains("is-open") &&
          !navigation.contains(event.target) &&
          !menuButton.contains(event.target)) {
        closeMenu();
      }
    });
  }

  document.querySelectorAll("[data-year]").forEach((node) => {
    node.textContent = String(new Date().getFullYear());
  });

  const safeEmail = SITE_CONFIG.contactEmail.trim();
  if (safeEmail) {
    document.querySelectorAll("[data-email-link], [data-footer-email]").forEach((link) => {
      link.href = "mailto:" + safeEmail;
      if (link.hasAttribute("data-email-link")) link.textContent = safeEmail + " ↗";
    });
  }

  const whatsappNumber = String(SITE_CONFIG.whatsappNumber || "").replace(/\D/g, "");
  if (/^[0-9]{8,15}$/.test(whatsappNumber)) {
    document.querySelectorAll("[data-whatsapp-link]").forEach((link) => {
      link.href = "https://wa.me/" + whatsappNumber;
      link.hidden = false;
    });
  }

  const contactForm = document.querySelector("[data-contact-form]");
  if (contactForm) {
    contactForm.addEventListener("submit", (event) => {
      event.preventDefault();
      if (!contactForm.reportValidity()) return;

      const formData = new FormData(contactForm);
      const name = String(formData.get("name") || "").trim();
      const email = String(formData.get("email") || "").trim();
      const topic = String(formData.get("topic") || "").trim();
      const message = String(formData.get("message") || "").trim();

      const subject = "Website enquiry from " + name;
      const body = [
        "Name: " + name,
        "Email: " + email,
        "Topic: " + topic,
        "",
        "Message:",
        message
      ].join("\n");

      const mailto = "mailto:" + safeEmail +
        "?subject=" + encodeURIComponent(subject) +
        "&body=" + encodeURIComponent(body);

      const note = contactForm.querySelector("[data-form-note]");
      if (note) {
        note.textContent = "Your email app should open with the message prepared. Review it and press Send there.";
      }
      window.location.href = mailto;
    });
  }

  // Subtle entrance motion. Content remains visible if JavaScript is unavailable.
  const motionItems = document.querySelectorAll(".service-card, .process-card, .quote-card");
  if ("IntersectionObserver" in window && !window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
    const observer = new IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add("is-visible");
          observer.unobserve(entry.target);
        }
      });
    }, { threshold: 0.12 });

    motionItems.forEach((item) => {
      item.classList.add("motion-ready");
      observer.observe(item);
    });
  }
})();