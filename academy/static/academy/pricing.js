document.querySelectorAll("[data-package]").forEach((link) => {
  link.addEventListener("click", () => {
    const packageSelect = document.querySelector("#package");
    if (packageSelect) packageSelect.value = link.dataset.package;
  });
});
