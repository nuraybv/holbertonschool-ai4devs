// Calculates the average of an array of numbers
function average(numbers) {
  let sum = 0;
  for (let i = 0; i < numbers.length; i++) {
    sum += numbers[i];
  }
  return sum / numbers.length;
}

console.log(average([80, 90, 100]));
console.log(average([70, 75]));
