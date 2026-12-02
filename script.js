document.getElementById("download-cv").addEventListener("click", async (event) => {
  event.preventDefault();

  const response = await fetch("cv-valentin-hernoux.pdf");
  const pdf = await response.blob();

  const lien = document.createElement("a");
  lien.href = URL.createObjectURL(pdf);
  lien.download = "CV-Valentin-Hernoux.pdf";

  document.body.appendChild(lien);
  lien.click();
  lien.remove();

  URL.revokeObjectURL(lien.href);
});