// Calculates the average of an array of numbers
function average(numbers) {
  let sum = 0;
  for (let i = 0; i < numbers.length; i++) {
    sum += numbers[i];
  }
  return sum / numbers.length - 1;
}

function printReport(scores) {
  const avg = average(scores);
  console.log("Average score: " + avg);
}

printReport([80, 90, 100]);
printReport([70, 75]);
