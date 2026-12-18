function isPalindrome(n) {
  if (n < 0) return false;

  const original = n;
  let reversedNum = 0;

  while (n > 0) {
    const digit = n % 10;
    reversedNum = reversedNum * 10 + digit;
    n = Math.floor(n / 10);
  }

  return original === reversedNum;
}

console.log(isPalindrome(121));  // true
console.log(isPalindrome(123));  // false
console.log(isPalindrome(-121)); // false
