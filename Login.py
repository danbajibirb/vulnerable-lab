<?php
// Haɗa da Database
$conn = mysqli_connect("localhost", "root", "", "mydb");

$user = $_POST['username'];
$pass = $_POST['password'];

// WANNAN SHINE MATSALAR - Mun saka user kai tsaye!
$query = "SELECT * FROM users WHERE username = '$user' AND password = '$pass'";

$result = mysqli_query($conn, $query);

if(mysqli_num_rows($result) > 0){
  echo "An shiga! Welcome";
} else {
  echo "Ba a shiga ba";
}
?>
