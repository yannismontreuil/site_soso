(() => {
  document.addEventListener("click", (event) => {
    const link = event.target.closest("a[href]");
    if (!link || typeof window.gtag !== "function") return;
    const href = link.getAttribute("href") || "";
    const label = (link.textContent || "").trim().replace(/\s+/g, " ").slice(0, 80);
    const page = window.location.pathname;

    if (href.startsWith("sms:")) {
      window.gtag("event", "click_sms", { event_category: "rendez_vous", event_label: label, page_path: page });
    } else if (href.startsWith("tel:")) {
      window.gtag("event", "click_appel", { event_category: "rendez_vous", event_label: label, page_path: page });
    } else if (href.includes("google.com/maps/dir")) {
      window.gtag("event", "click_itineraire", { event_category: "cabinet", event_label: label, page_path: page });
    } else if (link.classList.contains("google-rating")) {
      window.gtag("event", "click_avis_google", { event_category: "confiance", event_label: label, page_path: page });
    }
  });
})();
