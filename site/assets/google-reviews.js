const container = document.querySelector(".google-reviews");
const fallback = container?.querySelector("a");
const key = document.querySelector('meta[name="google-maps-browser-key"]')?.content?.trim();
const placeId =
  container?.dataset.placeId ||
  (fallback && new URL(fallback.href).searchParams.get("query_place_id"));

function formatScore(rating) {
  return Number(rating).toFixed(1).replace(".", ",");
}

function updateBadge(rating, count) {
  if (!fallback || typeof rating !== "number") return;
  const scoreEl = fallback.querySelector(".rating-score");
  const starsEl = fallback.querySelector(".rating-stars");
  const countEl = fallback.querySelector(".rating-count");
  if (scoreEl) scoreEl.textContent = formatScore(rating);
  if (starsEl) {
    const full = Math.round(rating);
    starsEl.textContent = "★".repeat(Math.max(1, Math.min(5, full))) + "☆".repeat(Math.max(0, 5 - full));
  }
  if (countEl && typeof count === "number" && count > 0) {
    countEl.textContent = `${count} avis Google`;
  }
}

if (key && placeId) {
  const script = document.createElement("script");
  const url = new URL("https://maps.googleapis.com/maps/api/js");
  url.search = new URLSearchParams({
    key,
    v: "weekly",
    language: "fr",
    region: "FR",
    loading: "async",
    callback: "showGoogleReviews",
  });
  script.src = url.href;
  script.async = true;

  window.showGoogleReviews = async () => {
    try {
      const { Place } = await window.google.maps.importLibrary("places");
      const place = new Place({ id: placeId, requestedLanguage: "fr" });
      await place.fetchFields({ fields: ["rating", "userRatingCount"] });
      if (typeof place.rating === "number") {
        updateBadge(place.rating, place.userRatingCount);
      }
    } catch {
      // Garde le badge de repli cliquable vers Google Maps en cas d'erreur réseau/quota.
    }
  };

  const loadWhenVisible = () => {
    const observer = new IntersectionObserver(([entry]) => {
      if (entry.isIntersecting) {
        observer.disconnect();
        document.head.append(script);
      }
    });
    observer.observe(container);
  };
  if (document.readyState === "complete") {
    loadWhenVisible();
  } else {
    window.addEventListener("load", loadWhenVisible, { once: true });
  }
}
