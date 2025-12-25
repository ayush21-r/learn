<input id="a" placeholder="Number 1">
<input id="b" placeholder="Number 2">
<button onclick="add()">Add</button>

<p id="result"></p>

<script>
function add() {
  let x = Number(document.getElementById("a").value);
  let y = Number(document.getElementById("b").value);
  document.getElementById("result").innerHTML = "Answer: " + (x + y);
}
</script>
