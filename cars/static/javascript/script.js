
document.addEventListener("DOMContentLoaded", () => {
  const searchInput = document.getElementById("searchInput");
  const searchButton = document.querySelector(".btn.btn-primary");
  const lostSection = document.getElementById("lost-section");

  // Fetch data initially
  fetchCars();

  // Search on button click
  searchButton.addEventListener("click", () => {
    const query = searchInput.value.trim();
    fetchCars(query);
  });

  // Optional: search on Enter
  searchInput.addEventListener("keypress", (e) => {
    if (e.key === "Enter") {
      e.preventDefault();
      fetchCars(searchInput.value.trim());
    }
  });

  function fetchCars(query = "") {
    const url = `{% url 'lost_list' %}?q=${encodeURIComponent(query)}`;
    lostSection.innerHTML = `
      <div class="text-center py-5">
        <div class="spinner-border text-primary" role="status"></div>
        <p class="mt-2">Loading cars...</p>
      </div>`;

    fetch(url, { headers: { "X-Requested-With": "XMLHttpRequest" } })
      .then(res => res.text())
      .then(html => {
        lostSection.innerHTML = html;
      })
      .catch(err => {
        console.error("Fetch error:", err);
        lostSection.innerHTML = "<p class='text-center text-danger py-5'>Error loading data.</p>";
      });
  }
});

