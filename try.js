document.addEventListener("DOMContentLoaded", () => {

  let currentPage = 0;
  const pages = document.querySelectorAll(".page");
  const steps = document.querySelectorAll(".step");

  function showPage(index) {
    pages.forEach(p => p.classList.remove("active"));
    steps.forEach(s => s.classList.remove("active"));

    pages[index].classList.add("active");
    steps[index].classList.add("active");
  }

  window.nextPage = function () {
    if (currentPage < pages.length - 1) {
      currentPage++;
      showPage(currentPage);
    }
  }

  window.prevPage = function () {
    if (currentPage > 0) {
      currentPage--;
      showPage(currentPage);
    }
  }

  window.askBot = async function (button) {
    const box = button.closest(".chatbox");
    const input = box.querySelector("textarea").value;
    const output = box.querySelector(".bot-response");

    if (!input.trim()) {
      output.innerText = "Please type a question first.";
      return;
    }

    output.innerText = "Explaining…";

    try {
      const response = await fetch("http://127.0.0.1:5000/explain", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ text: input })
      });

      if (!response.ok) {
        throw new Error("Server error");
      }

      const data = await response.json();
      output.innerText = data.result;

    } catch (err) {
      output.innerText = "The assistant is unavailable right now.";
      console.error(err);
    }
  }

  showPage(currentPage);
});
