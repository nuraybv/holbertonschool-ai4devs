// Sums the prices of items in a cart. Prices come from user input as strings.
function totalPrice(cart) {
  let total = 0;
  for (const item of cart) {
    total += Number(item.price);
  }
  return total;
}

const cart = [
  { name: "book", price: "12" },
  { name: "pen", price: "3" },
  { name: "bag", price: "25" },
];
console.log("Total:", totalPrice(cart));
