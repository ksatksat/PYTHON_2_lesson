#how to create python console app in PowerShell terminal
#New-Item lesson2.py -ItemType File

#how to create python console app in CMD terminal
#echo. > lesson2.py

#how to run console python app
#python .\lesson2.py
print('This is the second lesson!')
#task 1
sergeisSalary_day = 5
#In Python, you can create a *constant* by simply naming a variable in all
#uppercase letters. Although Python doesn't have true constants
#(values that can never change), this naming convention signals to other
#developers that the value shouldn't be modified.
DAYS_IN_YEAR = 365# in c# const
sergeisSalary_year = sergeisSalary_day * DAYS_IN_YEAR
print("How much coins Sergey collects in a year : " + str(sergeisSalary_year))
#task 2
amountOfSpendToTurtlesFood_day = 2
amountOfSpendForTurtleFood_year = amountOfSpendToTurtlesFood_day * DAYS_IN_YEAR
print("How much coins spends in a year for turtle's food : " + str(amountOfSpendForTurtleFood_year))
print("How much Sergey's coins left : " + str(sergeisSalary_year - amountOfSpendForTurtleFood_year))
#================================================================================ STOPPED HERE
#types in python language
#in python all types are actually classes
#but here we are not discussing classes, only data types
print("Here are some data types : ")
print(type("text"))
print(type(5))
print(type(5.5))
#here is some more examples
print("liga" + " " + "robotov")
print(" liga robotov " * 5)#you can't do the same in c#, but you can do it on other way
#Console.WriteLine(string.Concat(Enumerable.Repeat(" liga robotov ", 10)));

#it will outputs always <class 'str'> no matter if user inputs : 5 or 5.5 or "word"
for i in range(3):
    print('Please try to input this data types (int, str, float) : ')
    dataType = input()#int(input())
    print(type(dataType))
#task : 
#У нашего знакомого Сергея появилась потребность в подсчете
#имеющихся у него денег. Каждый день он получает по X монет.
#Сколько всего монет в год будет получать Сергей? Кол-во монет
#вводит пользователь программы.
#you can use here type castings : str() and int()
sergeiCoin_day = int(input("How much coins get Sergei in a day? : "))
sergeiCoin_year = sergeiCoin_day * DAYS_IN_YEAR
print("This is Sergey's year coin salary : " + str(sergeiCoin_year))
#try to create new phrase out of given string by using char indexes
# A pangram or holoalphabetic sentence is a sentence using every 
# letter of a given alphabet at least once. Pangrams have been 
# used to display typefaces, test equipment, and develop skills 
# in handwriting, calligraphy, and typing.
#"The quick brown fox jumps over the lazy dog" this phrase contains 
# all letters from alphabet
pangram = "the quick brown fox jumps over the lazy dog"
#you are doing great! well done!
print(pangram[38]+pangram[12]+pangram[5]+pangram[3]+pangram[36]+pangram[11]+pangram[2]
      +pangram[3]+pangram[40]+pangram[12]+pangram[6]+pangram[14]+pangram[42]+pangram[3]
      +pangram[42]+pangram[11]+pangram[2]+pangram[36]+pangram[31]+'!'+pangram[3]
      +pangram[13]+pangram[2]+pangram[35]+pangram[35]+pangram[3]+pangram[40]+pangram[12]
      +pangram[14]+pangram[2] + '!')

rusPangram = "съешь ещё этих мягких французских булок, да выпей же чаю"
# "я люблю питон"
#you can take severalletters out of given string for example i want here 
#output prase : foxes and dogs are cute
#we are get whole words: fox, dog from pangram phrase like this: pangram[16:19] pangram[40:43]
#hotdog
print(pangram[16:19]+pangram[2]+pangram[24]+pangram[3]+pangram[36]+pangram[14]+pangram[40]
      +pangram[3]+pangram[40:43]+pangram[24]+pangram[3]+pangram[36]+pangram[11]+pangram[2]
      +pangram[3]+pangram[7]+pangram[5]+pangram[0]+pangram[2])
#task about fixing text
textWithMistake = "Helo Sorgei! Thonk uou for proram"
#line break will be considered as an error without parentheses (text + text + text)
fixedText = (textWithMistake[0:3]+'l'+textWithMistake[3:6]+'e'+textWithMistake[7:15]
    +'a'+textWithMistake[16:19]+'y'+textWithMistake[20:30]+'g'+textWithMistake[30:33]) 
print(fixedText)
#task to text inversion
nameToInvert = "Ivan"
print(nameToInvert[::-1])#navI
print(nameToInvert[-1::-1])#navI
print(nameToInvert[-3::-1])#vI
#==================================================================== ОСТАНОВИЛИСЬ ЗДЕСЬ
#task пицца - птица
print("Превратите слово Птица в слово Пицца за 5 итераций. Вводить нужно символы из слова Птица")
word = "Птица"
word2 = word[0] + word[2] + word[3] + word[3] + word[4]
print("Пожалуйста введите индекс номера: например 0 соответствует букве *п*")
word2 = (word[int(input())] + word[int(input())] + word[int(input())] 
         + word[int(input())] + word[int(input())])
print(word2)
