// ///////////////////////////////// Comparision Operator:=
// //////////////////////////////// Loose Equality:=
// // Question 1:-
// console.log("25") == 25  //25

// // Question 2:-
// console.log(0 == false) //true

// // Question 3:-
// console.log(10 == "10");  //true
// console.log(null == undefined); //true

// // Question 4:-
// console.log("" == 0); // true
// console.log([] == false); //true

// // Question 5:-
// console.log(NaN == NaN) //false


// /////////////////////////////////// Loose Inequality:=
// // Question 1:-
// console.log("18" != 18) //false

// // Question 2:-
// console.log("1234" != 1234)  //false

// // Question 3:-
// console.log(5 != "5"); //false
// console.log(0 != false); //false

// // Question 4:-
// console.log("" != 0) //false

// // Question 5:-
// console.log(NaN != NaN) //true


// //////////////////////////////////// Strict Inequality:=
// // Question 1:-
// console.log("25"=== 25) // false

// // Question 2:-
// console.log(0 === false) // false

// // Question 3:-
// console.log(10 === "10"); //false
// console.log(true === 1); // false

// // Question 4:-
// console.log("" === 0)
// // console.log([] === false)

// // Question 5:-
// // === (strict equality) is preferred over == (loose equality) in JavaScript 
// // because it avoids implicit type coercion, making code predictable, 
// // reliable, and easier to debug.


// ///////////////////////////////////// Strict enquality:=
// // Question 1:-
// console.log("18" !==18) // true

// // Question 2:-
// console.log(0 !== false) //true
// console.log(null !== undefined); //true

// // Question 3:-
// console.log(5 !== "5"); // true
// console.log(true !== 1); // true

// // Question 4:-
// console.log("" !== 0);    // true
// console.log(NaN !== NaN); // true

// // Question 5:-
// console.log(27 !== "0") 

// ///////////////////////////////// Increament Decrement Operator:=
// //////////////////////////////// Part A
// // Question 1:-
// let counter = 5;
// counter++
// console.log(counter)


// // Question 2:-
// let lives = 3;
// lives--
// console.log(lives);


// // Question 3:-
// let score = 10;
// score++
// console.log(score);


// // Question 4:-
// let items = 8;
// items--
// console.log(items)


// // Question 5:-
// count1 = 0;
// count1++
// count1++
// console.log(count1)

// //////////////////////////////// Part B:
// // Question 6:-
// let x = 5;
// let y = x++;
// console.log(y,x)

// // Question 7:-
// let a = 5;
// let b = ++a;
// console.log(a,b)


// // Question 8:-
// let lives = 3;
// let previousLives = lives--;
// console.log(lives,previousLives)


// // Question 9:-
// let attempt = 0;
// currentAttempts = ++attempt;
// console.log(currentAttempts);


// // Question 10:-
// points = 100;
// points++;
// points--;
// console.log(points)

// /////////////////////////////////// part c:
// // Question 11:-
// let x = 10;
// let y = x++; 
// let z = ++x;

// console.log(x,y,z)

// // Question 12:-
// let a = 5;
// let b = a-- + ++a;
// console.log(a,b);

// // Question 13:-
// let m =7;
// let n = --m + m++;
// console.log(m,n)

// // Question 14:-
// let p = 3;
// let q =p++ + ++p + p;
// console.log(p,q)

// // Question 15:-
// let val = 0;
// val = val++ + ++val;
// console.log(val);


// ///////////////////////////////// Logical Operator:=
// ////////////////////////////////  Logical Not:
// //Question 1:-
// let isBanned = false;
// let canLogin = !isBanned;
// console.log(canLogin)

// // Question 2:-
// let isCompleted = false;
// let isPending = !isCompleted;
// console.log(isPending);

// // Question 3:-
// let isOn = true;
// let isOff = !isOn;
// console.log(isOff);

// // Question 4:-
// let isActive = false;
// let canAccessPremium = !isActive;
// console.log(canAccessPremium);

// // Question 5:-
// let isReadOnly = false;
// let isRead = !isReadOnly;
// console.log(isRead);

// ///////////////////////////////////// (Additional Questions (Logical NOT !):-

// // Question 6:-
// let a = 0;
// let b = 1;
// console.log(!a, !b); // true,false

// // Question 7:-
// let x = "Hello";
// let y = "";
// console.log(!x, !y); //false ,true

// // Question 8:-
// let val = 5;
// let result = !val;
// console.log(result); //false

// // Question 9:-
// let a = 10;
// let b = 20;
// let result = !(a && b);
// console.log(result); //false

// //Question 10:-
// let x = 0;
// let y = 1;
// let result = !(x || y);
// console.log(result); //false


// //////////////////////////////////// Logical Or:=
// ////////////////////////////////////////// Logical or ||:-

// // Question 1:-
// let passwordCorrect = true;
// let otpValid = false;
// let loginAllow = (passwordCorrect || otpValid);

// console.log(loginAllow)

// // Question 2:-
// let isMember = false;
// let hasCoupon =true;
// let discountApplies = (isMember || hasCoupon);
// console.log(discountApplies);


// //Question 3:-
// let age = 16;
// let height = 155;

// let entryAllowed = (age>18 || height > 150);
// console.log(entryAllowed);


// // Question 4:-
// let emailGiven = true;
// let phoneGiven = false;
// let validEmail = (emailGiven || phoneGiven);
// console.log(validEmail)

// // Question 5:-
// let score = 900;
// let timeBonus = true;
// let gameOpen = (score>1000 || timeBonus);
// console.log(gameOpen)

// ///////////////////////////////////////// Additional Questions (Logical OR ||):-


// // Question 6:-
// let a = 0;
// let b = false;
// let c = "";
// let d = null;
// let e = 42;
// let result = a || b || c || d || e;
// console.log(result); //42

// // Question 7:-
// let x = "Hello" || 0;
// let y = 0 || "Hi";
// console.log(x, y);  //Hello,Hi

// // Question 8:-
// let a = 10;
// let b = 20;
// let result = (a < 5) || (b > 15);
// console.log(result); //true

// // Question 9:-
// let val = 5;
// let condition = val || (val = 0);
// console.log(condition);
// console.log(val); //5

// // Question 10:-
// let x = "" || 0 || false || null || undefined || "OK";
// console.log(x); //OK



// /////////////////////////////////////////// Logical And:=
// // // Question 1:-
// // let storedUserName = "admin";
// // let storedPassword = 1234;

// // let inputUserName = "admin";
// // let inputPassword = 1234;

// // let isValid = (storedUserName === inputUserName)  && (storedPassword === inputPassword);
// // console.log("Are credentials Valid?:-", isValid )

// // // Question 2:-
// // let isLoggedIn = true;
// // let hasPermission = true;

// // let canAccess = (isLoggedIn && hasPermission);
// // console.log("canAccessPage:-", canAccess)

// // // Question 3:-
// // let inStock = true;
// // let price = 800;

// // let canBuy = (inStock && (price<1000));

// // console.log("canBuy:-", canBuy)

// // // Question 4:-
// // let studentMarks = 75;
// // let studentAttendence =  80;

// // let requireMarks = 65;
// // let requiredAttendence = 70;
// // let isPass =("isPass:-",studentMarks>65 && studentAttendence>70);
// // console.log(isPass);

// // // Question 5:-
// // let isWeekend = true;
// // let isHoliday = false;

// // let partyHappen = (isWeekend && isHoliday);
// // console.log(partyHappen);

// // ////////////////////////////////////////// Additional Question:-

// // // Question 6:-
// // let a = 0;
// // let b = 10;
// // let result = a && b;
// // console.log(result); //0

// // // Question 7:-
// // let x = 5;
// // let y =10;
// // let result = (x > 3 && y) || 0;
// // console.log(result); // 10

// // // Question 8:-
// // let p ="Hello"
// // let q = "";
// // let r = "world";
// // let result = p && q && r;
// // console.log(result) //world

// // // Question 9:-
// // let val = 5;
// // let condition = val && (val = 0);
// // console.log(condition); // 0
// // console.log(val);  // 0


// // Question 10:-
// let x = 10;
// let y = 20;
// let result = (x&&y) && (x > y);
// console.log(result) // false


// ///////////////////////////// Relation operator:=
// //////////////////////////// Greater than:=
// // Question 1:-
// let studentMarks = 78;
// let passingMarks = 40;
// let result =  (studentMarks > passingMarks);

// console.log(result)

// // Question 2:-
// let todayTemperature = 35;
// let yesterdayTemperature = 28;
// let isHotter =  todayTemperature > yesterdayTemperature;

// console.log(isHotter)


// // Question 3:-
// console.log("20">10);  // true
// console.log("5">15);  // false
// console.log("abc">10)  // false

// // Question 4:-
// console.log("20">15);    //true
// console.log("5">"10");  //true
// console.log("abc">10); //false

// // // Question 5:-
// let nullCheck = null > 0;
// let undefinedCheck = undefined > 0;
// console.log(nullCheck)
// console.log(undefinedCheck)

// // Question 6:-
// let stockItem = 120;
// let coustomerWants = 85;
// let isstocksufficient = (stockItem > coustomerWants);

// console.log(isstocksufficient)

// // Question 7:-
// console.log(8<12);
// console.log(20<10);
// console.log(7<7);




// // 2. Less Than (<)

// // Q1

// let maxWeight = 50
// let currentWeight = 42 
// console.log(currentWeight<maxWeight)

// // Q2

// let age = 16 
// let requiredAge = 18
// console.log(age<requiredAge)

// // Q3

// console.log(8 < 12); // true
// console.log(20 < 10); // false
// console.log(7 < 7);  // false

// // Q4

// console.log("8" < 10); //   true
// console.log("20" < "3"); // true
// console.log("hello" < 5);  // false

// // Q5

// console.log(null<0)  // false // because null = 0 and 0 is not greater than 0 itself
// console.log(undefined<0) // False // because undefined is NaN

// // Q6

// let capacity = 500
// let waterLevel = 375
// console.log(waterLevel<capacity)

// // Q7

// console.log(false < true); // true
// console.log("5" < "15");  // false
// console.log(NaN < 10);  // false

// // 3. Greater than or equal to (>=)

// // Q1

// let num = 75 
// let distinctionMarks = 75
// console.log(num>=distinctionMarks)

// // Q2

// let price = 300 
// let ticketPrice = 300 
// console.log(price>=ticketPrice)

// // Q3

// console.log(25 >= 25); // True
// console.log(30 >= 25); // True
// console.log(20 >= 25); // False

// // Q4

// console.log("25" >= 25); // true
// console.log("10" >= "2"); // false
// console.log(null >= 0); // true

// // Q5 

// console.log(undefined>=0) // false // undefined = NaN // NaN is not equal to 0

// // Q6 

// let peopleInside = 8 
// let maxPeople = 8 
// console.log(peopleInside>=maxPeople) 

// // Q7 

// console.log(true >= 1); // true
// console.log("" >= 0);  // true
// console.log(NaN >= NaN); // false

// // 4. less than or equal to (<=)

// // Q1 

// let speed = 60 
// let maxSpeed = 60 
// console.log(speed<=maxSpeed)

// // Q2 

// let score = 39 
// let passingScore = 40
// console.log(score<passingScore)

// // Q3

// console.log(15 <= 20); // true
// console.log(20 <= 15); // false 
// console.log(15 <= 15); // true

// // Q4

// console.log("15" <= 20); // true
// console.log("30" <= "5"); // true
// console.log(null <= 0);  // true

// // Q5 

// console.log(undefined<=0) // false // undefined = NaN // NaN is not equal to 0

// // Q6 

// let currentBooks = 10 
// let maxBooks = 10 
// console.log(currentBooks<=maxBooks)

// // Q7 

// console.log(false <= 0); // true 
// console.log("" <= 0);  // true
// console.log(NaN <= 5);  // false


// ////////////////////////////////// Greater Than or equality:=
//  // Q1

// let num = 75 
// let distinctionMarks = 75
// console.log(num>=distinctionMarks)

// // Q2

// let price = 300 
// let ticketPrice = 300 
// console.log(price>=ticketPrice)

// // Q3

// console.log(25 >= 25); // True
// console.log(30 >= 25); // True
// console.log(20 >= 25); // False

// // Q4

// console.log("25" >= 25); // true
// console.log("10" >= "2"); // false
// console.log(null >= 0); // true

// // Q5 

// console.log(undefined>=0) // false // undefined = NaN // NaN is not equal to 0

// // Q6 

// let peopleInside = 8 
// let maxPeople = 8 
// console.log(peopleInside>=maxPeople) 

// // Q7 

// console.log(true >= 1); // true
// console.log("" >= 0);  // true
// console.log(NaN >= NaN); // false


// ////////////////////////////////////// Less Than :=

// // 2. Less Than (<)

// // Q1

// let maxWeight = 50
// let currentWeight = 42 
// console.log(currentWeight<maxWeight)

// // Q2

// let age = 16 
// let requiredAge = 18
// console.log(age<requiredAge)

// // Q3

// console.log(8 < 12); // true
// console.log(20 < 10); // false
// console.log(7 < 7);  // false

// // Q4

// console.log("8" < 10); //   true
// console.log("20" < "3"); // true
// console.log("hello" < 5);  // false

// // Q5

// console.log(null<0)  // false // because null = 0 and 0 is not greater than 0 itself
// console.log(undefined<0) // False // because undefined is NaN

// // Q6

// let capacity = 500
// let waterLevel = 375
// console.log(waterLevel<capacity)

// // Q7

// console.log(false < true); // true
// console.log("5" < "15");  // false
// console.log(NaN < 10);  // false


// ////////////////////////////////////////////// Less than or equality:=
// // Q1 

// let speed = 60 
// let maxSpeed = 60 
// console.log(speed<=maxSpeed)

// // Q2 

// let score = 39 
// let passingScore = 40
// console.log(score<passingScore)

// // Q3

// console.log(15 <= 20); // true
// console.log(20 <= 15); // false 
// console.log(15 <= 15); // true

// // Q4

// console.log("15" <= 20); // true
// console.log("30" <= "5"); // true
// console.log(null <= 0);  // true

// // Q5 

// console.log(undefined<=0) // false // undefined = NaN // NaN is not equal to 0

// // Q6 

// let currentBooks = 10 
// let maxBooks = 10 
// console.log(currentBooks<=maxBooks)

// // Q7 

// console.log(false <= 0); // true 
// console.log("" <= 0);  // true
// console.log(NaN <= 5);  // false



// ///////////////////////////////////////// Type coercion:=
// //////////////////////////////////////// Part A:=
// // Question 1:-
// let result1 = Number("25") + 10;
// console.log(result1); // Output: 35

// // Question 2:-
// let result2 = String(100) + " rupees";
// console.log(result2); // Output: "100 rupees"

// // Question 3:-
// let result3 = Boolean(0);
// console.log(result3); // Output: false

// // Question 4:-
// let result4 = Boolean("Hello");
// console.log(result4); // Output: true

// // Question 5:-
// let result5 = +"50" * 2;
// console.log(result5); // Output: 100



// //////////////////////////////////////////// Part B:=
// // Question 6:-
// console.log("10" - 5); //5
// console.log("10" + 5); //105
// console.log("10" * 2); //20
// console.log("10" / 2); //5

// // Question 7:-
// console.log("5" - "2"); //3
// console.log("5" + "2"); //52 
// console.log("5" * "2"); //10
// console.log("5" / "2"); //2.5

// // Question 8:-
// console.log(Number("123")); //123
// console.log(Number("123abc")); // NaN
// console.log(Number(true)); //1
// console.log(Number(false)); //0
// console.log(Number(null)); //0
// console.log(Number(undefined)); //NaN

// // Question 9:-
// console.log(Boolean(0)); //false
// console.log(Boolean("")); // false
// console.log(Boolean("0")); //true
// console.log(Boolean([])); //true
// console.log(Boolean({})); //true
// console.log(Boolean(null));//false

// // Question 10:-
// console.log(String(100)); //100
// console.log(String(true)); //true
// console.log(String(null)); //null
// console.log(String(undefined)); //undefined
// console.log(100 + ""); //100

// /////////////////////////////////////////// Part c:=
// // // Question 11:-
// // console.log("5" + 3 + 2); //532
// // console.log(5 + 3 + "2"); //82
// // console.log("5" - 3 + 2);  //4
// // console.log(5 - "3" + "2"); //22

// // // Question 12:-
// // console.log(true + true); //2
// // console.log(true + false); //1
// // console.log(true + "false"); // truefalse
// // console.log(false + "true"); // falsetrue

// // // Question 13:-
// // console.log(null + 5); //5
// // console.log(undefined + 5); //Nan
// // console.log(null + "5"); // Null5
// // console.log(undefined + "5"); //undefined5

// // // Question 14:-
// // console.log([] + []); // object +object
// // console.log([] + {}); // object + object
// // console.log({} + []); // object + object
// // console.log({} + {}); // object +object

// // // Question 15:-
// // let a = "10";
// // let b = 5;
// // let c = a + b;
// // let d = a - b;
// // let e = +a + b;
// // console.log(c, typeof c); //105 , str 
// // console.log(d, typeof d); // 5 , number
// // console.log(e, typeof e); // 15 , number

// // // Question 16:-
// // console.log(!!"Hello"); //True
// // console.log(!!"");     // 
// // console.log(!!0);      // 
// // console.log(!!1);      //
// // console.log(!!null);  //
// // console.log(!!undefined); //

// // // Question 17:-
// // console.log(Number("")); // 0
// // console.log(Number(" ")); // 0
// // console.log(Number("0")); //0
// // console.log(Number("  25  ")); //25
// // console.log(Number("25px")); // NaN

// // // Question 18:-
// // let val1 = "5";
// // let val2 = 2;
// // console.log(val1 + val2);// 52
// // console.log(+val1 + val2); //7
// // console.log(val1 - val2); // 3
// // console.log(val1 * val2); //10
// // console.log(val1 / val2); // 2.5

// // /////////////////////////// Bonus Practice Question ///////////////////////

// // // Question 19:-
// // let count = 5;
// // console.log(typeof count++); //number
// // console.log(count); //6
// // console.log(typeof ++count); //number
// // console.log(count);  //7

// // // Question 20:-
// // let x = "10";
// // let y = ++x;
// // console.log(x, y, typeof x, typeof y); // number , number

// // // Question 21:-
// // let a = "5"; //
// // let b = a++; // 
// // console.log(a, b, typeof a, typeof b); // 6,5 number number 

// // // Question 22:-
// // console.log(typeof (1 + "2")); // string
// // console.log(typeof (1 - "2")); //number
// // console.log(typeof (1 * "2")); //number
// // console.log(typeof (1 / "2")); //number

// // // Question 23:-
// // let val = null;
// // console.log(typeof val); //object
// // console.log(val + 1); //1
// // console.log(val - 1); //-1
// // console.log(val * 1); //0
// // console.log(Boolean(val)); //false 



// ///////////////////////////////////////// Type of Operator :=
// ///////////////////////////////////////// part A:=

// // // Question 1:-
// // let Fullname = "Rahul";
// // console.log(typeof(Fullname))

// // // Question 2:-
// // let age = 25;
// // console.log(typeof(age));

// // // Question 3
// // let isStudent = true;
// // console.log(typeof(isStudent));

// // // Question 4:-
// // let city;
// // console.log(typeof(city));

// // // Question 5:-
// // let val = null;
// // console.log(typeof(val));


// /////////////////////////////////////// part B:=
// // // Question 6:-
// console.log(typeof 42);  //number
// console.log(typeof "Hello"); //string
// console.log(typeof true); //boolean
// console.log(typeof undefined); // undefined

// // // Question 7:-
// console.log(typeof null); //object
// console.log(typeof {});  //object
// console.log(typeof []); //Object

// // // Question 8:-
// console.log(typeof NaN); //number
// console.log(typeof Infinity); //number
// console.log(typeof function(){}); //function

// // // Question 9:-
// let price = 99.99;
// let message = "welcome";
// let isActive = false;

// console.log(typeof(price));  //number
// console.log(typeof(message)); // string
// console.log(typeof(isActive)); // boolean

// // // Question 10:-
// let value = null;
// console.log(typeof value); //object
// console.log(typeof value === "object"); //true

// //////////////////////////////////////  Part c:=
// // Question 11:-
// console.log(typeof typeof 100); //string
// console.log(typeof typeof "Hi"); // string
// console.log(typeof typeof true); //string

// // Question 12:-
// let a = 10; 
// let b = "10";
// console.log(typeof a === typeof b); //false
// console.log(typeof a == typeof b); // false

// // Question 13:-
// console.log(typeof null === "object"); //true
// console.log(typeof [] === "object"); //true
// console.log(typeof {} === "object"); //true

// // Question 14:-
// let x;
// console.log(typeof x); undefined
// x = null;
// console.log(typeof x); //object
// x = 0;
// console.log(typeof x); //number

// // Question 15:-
// console.log(typeof NaN === "number"); //true
// console.log(typeof Infinity === "number"); //true
// console.log(typeof (1 / 0)); // number


























