console.log("hello world");

let array = [1, 2, 3, 4, 5];

console.log(array[0]);
console.log(array[1]);
console.log(array.length);

array.push(10);
console.log(array);
array.push(100);
console.log(array);
array.shift()
array.unshift(1000)
console.log(array)


const student = {
    name :"Y bhanu prakash",
    age: 21,
    roll_number:15
}

console.log(student.name);
console.log(student.age);
console.log(student.roll_number)


student.name = "naveen";
console.log(student.name);


const double = array.map(n => n *2);
const filter = array.filter(n => n > 10);
const reduce = array.reduce((sum,n) => sum+n,0);

console.log(double);
console.log(filter);
console.log(reduce);


try{
    let x = 10 / 0 ;
    console.log(x);
}catch(error){
    console.log("Something went wrong ",error.message)
}finally{
    console.log("Program is completed.")
}

let json_dat = JSON.stringify(student);

console.log(json_dat);

let original_data = JSON.parse(json_dat);
console.log(original_data);

function add(a,b){
    return a + b
}
console.log(add(100,200));


const mul = (a,b) => a * b ;
console.log(mul(100,100));

const x = {
    user_name : "raju",
    age : 12,
    roll_number:89
};

const {user_name,age,roll_number} = x ;
console.log(user_name);
console.log(age);
console.log(roll_number);

const fruits = ["apple","carb","cherry"];

const [a,y,z] = fruits;
console.log(a);
console.log(y);
console.log(z);


const a1  = [10,20];
const a2 = [30,40];
const result = [...a1,...a2];
console.log(result);

function sum1(...nums){
    const x = nums.reduce((sum,n)=>sum+n,0);
    return x
}
console.log(sum1(1,2,3,4,5,6,6));



function getData() {
  return new Promise(resolve => {
    resolve("Data received");
  });
}

async function main() {
  const result = await getData();
  console.log(result);
}

main();

const numbers = [10, 25, 30, 45, 50, 65];
//- Find numbers greater than 30.
const r1 = numbers.filter(x => x > 30);
console.log(r1);
//- Calculate the sum of all numbers.
const r2 = numbers.reduce((sum,n)=> sum + n , 0);
console.log(r2)
//- Find the number of elements.
console.log(numbers.length);


/*
Create a student object containing:
- name
- age
- course
- marks
Then update the marks and add a city property.
*/
const student1 = {
    name : 'Y bhanu prakash',
    age : 15 ,
    course : "MCA",
    marks : 35
};

student1.marks = 100 ;
student1.city  ="hyderabad";

console.log(student);

function calculateAverage(x){
    const sum = x.reduce((sum,n)=>sum+n ,0);
    console.log(sum/x.length);
}
calculateAverage([80, 90, 70]);
// 80

const numbers_ = [1, 2, 3];

const result_ = numbers.map(n => n * 3);

console.log(result);//[3 6 9]


//- map()   it apply function to the every element in the array
//- filter() it check the conditon give the element the condition is true 
//- reduce()  it takes two argument do calculation and reduce to the single value