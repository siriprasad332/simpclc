const display = document.getElementById("display-value");
const keys = document.querySelector(".keys");
const historyList = document.getElementById("history-list");
const clearHistoryBtn = document.getElementById("clear-history");

let currentInput = "";
let historyItems = JSON.parse(localStorage.getItem("galaxyCalcHistory")) || [];

function renderHistory() {
  historyList.innerHTML = "";

  if (historyItems.length === 0) {
    const emptyMsg = document.createElement("li");
    emptyMsg.className = "history-empty";
    emptyMsg.textContent = "No calculations logged yet.";
    historyList.appendChild(emptyMsg);
    return;
  }

  for (let i = 0; i < historyItems.length; i++) {
    const item = historyItems[i];
    const li = document.createElement("li");
    li.className = "history-item";

    const exprSpan = document.createElement("span");
    exprSpan.className = "history-expr";
    exprSpan.textContent = item.expression;

    const resSpan = document.createElement("span");
    resSpan.className = "history-res";
    resSpan.textContent = "= " + item.result;

    li.appendChild(exprSpan);
    li.appendChild(resSpan);

    // Clicking a past entry loads its result back into the calculator
    li.addEventListener("click", function () {
      currentInput = String(item.result);
      display.textContent = currentInput;
    });

    historyList.appendChild(li);
  }
}

keys.addEventListener("click", function (event) {
  const button = event.target.closest("button");
  if (!button) return;

  const value = button.getAttribute("data-value");
  const action = button.getAttribute("data-action");

  if (action === "clear") {
    currentInput = "";
    display.textContent = "0";
  } else if (action === "equals") {
    if (currentInput === "") return;

    try {
      const rawResult = Function("return " + currentInput)();
      if (!isFinite(rawResult)) {
        display.textContent = "Error";
        currentInput = "";
        return;
      }

      const finalResult = Number(rawResult.toFixed(4));
      const prettyExpr = currentInput
        .replaceAll("*", "×")
        .replaceAll("/", "÷")
        .replaceAll("-", "−");

      historyItems.unshift({
        expression: prettyExpr,
        result: finalResult
      });

      localStorage.setItem("galaxyCalcHistory", JSON.stringify(historyItems));
      renderHistory();

      currentInput = String(finalResult);
      display.textContent = currentInput;
    } catch (err) {
      display.textContent = "Error";
      currentInput = "";
    }
  } else if (value) {
    currentInput = currentInput + value;
    display.textContent = currentInput
      .replaceAll("*", "×")
      .replaceAll("/", "÷")
      .replaceAll("-", "−");
  }
});

clearHistoryBtn.addEventListener("click", function () {
  historyItems = [];
  localStorage.removeItem("galaxyCalcHistory");
  renderHistory();
});

renderHistory();