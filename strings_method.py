#1.lower() : converts all uppercase characters in a string to lowercase characters and returns the modified string.
upr_str='HELLO WORLD FROM PYTHON PROGRAMMING LANGUAGE'
print("Output of lower() with input ","'",upr_str,"'",":",upr_str.lower())

#2.upper() : converts all lowercase characters in a string to uppercase characters and returns the modified string.
lwr_str='hello world from python programming language'
print("Output of upper() with input '",lwr_str,"':",lwr_str.upper())

#capitalize() : converts the first character of a string to uppercase and the rest of the characters to lowercase, and returns the modified string.
str1='hello world from python programming language'
print("Output of capitalize() with input '",str1,"':",str1.capitalize()) 

#3.islower() : checks if all the characters in a string are lowercase and returns True if they are, otherwise returns False.
str2='hello world from python programming language'
print("Output of islower() with input '",str2,"':",str2.islower())


#4.isupper() : checks if all the characters in a string are uppercase and returns True if they are, otherwise returns False.
str3='HELLO WORLD FROM PYTHON PROGRAMMING LANGUAGE'
print("Output of isupper() with input '",str3,"':",str3.isupper())

#5.isalpha() : checks if all the characters in a string are alphabetic and returns True if they are, otherwise returns False.
str4='HelloWorld'
str4_num='HelloWorld123'
str4spaces='Hello World'
print("Output of isalpha() with input '",str4,"':",str4.isalpha())
print("Output of isalpha() with input '",str4_num,"':",str4_num.isalpha())
print("Output of isalpha() with input '",str4spaces,"':",str4spaces.isalpha())
#6.isalnum() : checks if all the characters in a string are alphanumeric (letters and numbers) and returns True if they are, otherwise returns False.
str5='HelloWorld123'
str5_alp='Helloworld'
str5spaces='Hello World 123'
print("Output of isalnum() with input '",str5,"':",str5.isalnum())
print("Output of isalnum() with input '",str5_alp,"':",str5_alp.isalnum())
print("Output of isalnum() with input '",str5spaces,"':",str5spaces.isalnum())

#7.isspace() : checks if all the characters in a string are whitespace characters (spaces, tabs, etc.) and returns True if they are, otherwise returns False.
str6='Hello  World'   
str6_space='     '
print("Output of isspace() with input '",str6,"':",str6.isspace())
print("Output of isspace() with input '",str6_space,"':",str6_space.isspace())

#title() : converts the first character of each word in a string to uppercase and the rest of the characters to lowercase, and returns the modified string.
str7='hello world from python programming language'
print("Output of title() with input '",str7,"':",str7.title())


#8.istitle() : checks if the first character of each word in a string is uppercase and the rest of the characters are lowercase, and returns True if they are, otherwise returns False.
str8='Hello World From Python Programming Language' 
str8_wrong='Hello world from Python programming language'
print("Output of istitle() with input '",str8,"':",str8.istitle())
print("Output of istitle() with input '",str8_wrong,"':",str8_wrong.istitle())

#9.startswith() : checks if a string starts with a specified prefix and returns True if it does, otherwise returns False.
str9='Hello World from Python Programming Language'
str9_wrong='hello World from Python Programming Language'
print("Output of startswith() with input '",str9,"' and prefix 'Hello':",str9.startswith('Hello'))
print("Output of startswith() with input '",str9_wrong,"' and prefix 'Hello':",str9_wrong.startswith('Hello'))

#10.endswith() : checks if a string ends with a specified suffix and returns True if it does, otherwise returns False.
str10='Hello World from Python Programming Language'
str10_wrong='Hello World from Python Programming languagE'
print("Output of endswith() with input '",str10,"' and suffix 'Language':",str10.endswith('Language'))
print("Output of endswith() with input '",str10_wrong,"' and suffix 'Language':",str10_wrong.endswith('Language'))

#find() : searches for a specified substring in a string and returns the index of the first occurrence of the substring. If the substring is not found, it returns -1.
str11='Hello World from Python Programming Language'
print("Output of find() with input '",str11,"' and substring 'Python':",str11.find('Python'))
print("Output of find() with input '",str11,"' and substring 'Java':",str11.find('Java'))

#11.join() : takes a list of strings and concatenates them into a single string, using a specified separator between each string.
str_list=['Hello', 'World', 'from', 'Python', 'Programming', 'Language']
separator=' '
str_line=",".join("Python Programming Language")   
print("Output of join() with input ",str_list," and separator '",separator,"':",separator.join(str_list))
print("Output of join() with input 'Python Programming Language' and separator ',':",str_line)

#12.split() : splits a string into a list of substrings based on a specified separator. If no separator is specified, it splits the string based on whitespace.
str12='Hello World from Python Programming Language'
print("Output of split() with input '",str12,"' and separator ' ':",str12.split(' '))
print("Output of split() with input '",str12,"' and no separator:",str12.split('n'))

#13.ljust() : returns a left-justified version of a string, where the original string is padded with spaces on the right to a specified width.
str13='Hello'
print("Output of ljust() with input '",str13,"' and width 10:",str13.ljust(10))
print("Output of ljust() with input '",str13,"' and width 10:",str13.ljust(10, '*')) # 10 width mean 5(Hello) + 5(*)

#14.rjust() : returns a right-justified version of a string, where the original string is padded with spaces on the left to a specified width.
str14='Hello'
print("Output of rjust() with input '",str14,"' and width 10:",str14.rjust(10)) # 10 width mean 5(Hello) + 5(space)
print("Output of rjust() with input '",str14,"' and width 12:",str14.rjust(10, '*'))

#15.center() : returns a centered version of a string, where the original string is padded with spaces on both sides to a specified width.
str15='Hello'
print("Output of center() with input '",str15,"' and width 11:",str15.center(11)) # 11 width mean 5(Hello) + 6(space)
print("Output of center() with input '",str15,"' and width 12:",str15.center(12, '*')) # 12 width mean 5(Hello) + 7(*)

#16.strip() : returns a copy of a string with leading and trailing whitespace removed.
str16='   Hello World from Python Programming Language   '  
str16_star='***Hello World from Python Programming Language***'
str16_ap='HHHHello World from Python Programming LanguageHHH'
print("Output of strip() with input '",str16,"':",str16.strip())
print("Output of strip() with input '",str16_star,"' and character '*':",str16_star.strip('*'))
print("Output of strip() with input '",str16_ap,"' and character 'H':",str16_ap.strip('H'))

#17.lstrip() : returns a copy of a string with leading whitespace removed.
str17='   Hello World from Python Programming Language   '
str17_star='***Hello World from Python Programming Language***'
str17_ap='HHHHello World from Python Programming LanguageHHH'
print("Output of lstrip() with input '",str17,"':",str17.lstrip())
print("Output of lstrip() with input '",str17_star,"' and character '*':",str17_star.lstrip('*'))
print("Output of lstrip() with input '",str17_ap,"' and character 'H':",str17_ap.lstrip('H'))

#18.rstrip() : returns a copy of a string with trailing whitespace removed.
str18='   Hello World from Python Programming Language   '
str18_star='***Hello World from Python Programming Language***'
str18_ap='HHHHello World from Python Programming LanguageHHH'
print("Output of rstrip() with input '",str18,"':",str18.rstrip())
print("Output of rstrip() with input '",str18_star,"' and character '*':",str18_star.rstrip('*'))
print("Output of rstrip() with input '",str18_ap,"' and character 'H':",str18_ap.rstrip('H'))

#19.replace() : returns a copy of a string with all occurrences of a specified substring replaced with another specified substring.
str19='Hello World from Java Coding Language'
print("Output of replace() with input '",str19,"' and old substring 'Java Coding' and new substring 'Python Programming':",str19.replace('Java Coding', 'Python Programming'))