def toContinue():
	input("Return to continue...")
def lineout():
	print("-" * 50)
def toLoop():
	input("--This program will restart on the next return--")
def isFloat(value):
	if value.replace(".","",1).replace("-","",1).isdigit():
		return True
	return False
def inputInteger(error):
	number = input()
	while not isFloat(number):
		number = input(error)
	return int(number)
def inputString(options, error):	
	entry = input()
	while not entry.strip().lower() in options:
		entry = input(error)
	return entry
def inputWordInteger(lowerbound,upperbound):
	words = ["zero", "one", "two", "three","four","five","six","seven","eight","nine","ten","eleven","twelve","thirteen","fourteen","fifteen","sixteen","seventeen","eighteen","nineteen","twenty"]
	options = words[lowerbound:upperbound]
	for i in range(lowerbound,upperbound+1):
		options.append(str(i))
	error = "A positive integer from",lowerbound,"to",upperbound,"is what was asked for: "
	entry = inputString(options, error)
	for i in options:
		if i < upperbound - lowerbound + 1:
			if entry.strip().lower() == options[i]:
				return i + lowerbound
		else:
			if entry.strip().lower() == options[i]:
				return int(options[i])
def inputFile(error):
	while True:
		try:
			file = open(input(), "r", encoding = "utf-8").readlines()
			return file
		except FileNotFoundError:
			print(error,end=" ")
def filetoList(fileInQuestion):
	iterable = []
	for line in fileInQuestion:
		iterable.append(line.strip("\n"))
	return iterable
def filetoTable(fileInQuestion, separation):
	table = []
	for line in fileInQuestion:
		table.append(line.strip("\n").split(separation))
	return table
def yes_no(question):
	answer = input(question).strip().upper()
	yes = True
	no = False
	if len(answer) == 0:
		return yes
	elif answer[0] == "Y":
		return yes
	elif answer[0] == "N":
		return no
	else:
		return no
def randomize(deck):
	import random
	top = len(deck) - 1
	for iteration in deck:
		piece = deck.pop(random.randint(0,top))
		deck.append(piece)
		top -= 1
def columnSorting(column, table, reversing):
	for index in range(1,len(table)):
		temp = table.pop([index])
		if not reversing:
			while index > 0 and temp[column-1] < table[index-1][column-1]:
				index -= 1
		else:
			while index > 0 and temp[column-1] > table[index-1][column-1]:
				index -= 1
		table.insert(temp, index)
def inputBoard(length, name):
	board = input().strip().lower()
	budgeting = False
	betabet = False
	duplicate = False
	if not board.isalpha():
		betabet = True
	if len(board) > length:
		budgeting = True
	for index in range(len(board)-1):
		for pivot in board[index+1:]:
			if board[index] == pivot:
				duplicate = True
	if budgeting and duplicate and betabet:
		print("What a wondeful showing of complete disregard for laws and regulations, ",name, end=", ")
		print("You somehow brought all three de facto penalties upon yourself.\nWell, here's your second try to generate a board with a proper length, characters and variability: ", end="")
		board = input.strip().lower()
	elif (budgeting and duplicate) or (budgeting and betabet) or (duplicate and betabet):
		print("Double strike, ",name, end=", ")
		print("You hit yourself with two out of three de facto penalties. Better be sure to avoid such magic for the rest of the game.\nHere's your second try to generate a board that won't screw you over: ", end="")
		board = input().strip().lower()
	elif budgeting:
		print("Dear", name, end=", ")
		print("You have been charged with the Budgeting penalty...attempting to place too many letters into your board, the excess of which will be cut off.\nHere's your second try to generate a board that actually considered its vital firsts: ", end="")
		board = input().strip().lower()
	elif betabet:
		print("Dear", name, end=", ")
		print("You have been charged with the Betabet penalty...attempting to place a letter which is not Latin nor alphanumerical.\nHere's your second try to generate a board maximizing its useful element: ", end="")
		board = input().strip().lower()
	elif duplicate:
		print("Dear", name, end=", ")
		print("You have been charged with the Duplicate penalty...putting in a letter more than once because you probably didn't read the Readme.\nHere's your second try to generate a board minimizing redundancy: ", end="")
		board = input().strip().lower()
	else:
		pass
	if len(board) > length:
		return board[:length-1]
	return board
def wordValue(n,e,administration):
	import math
	if administration:
		return e * n + e * (n/2) * (n - 1)
	else:
		n -= math.ceil(e/2)
		return e * n + e * (n/2) * (n - 1)
def nativeWord(generate,data):
	for letter in generate:
		if letter in data[1]:
			return True
	return False
def headedWord(generate,data):
	for letter in generate:
		if data[1][0] == letter:
			return True
	return False
def inputWord(dict, hist, base, data, multiplayer):
	generate = input().strip().lower()
	offences = []
	lexicon = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight"]
	penalty = 0
	if not generate.isalpha():
		offences.append("the capital offence of AntiLanguage")
		penalty += base ** 2 * 5
	if not generate in dict:
		offences.append("the second offence of AntiEnglish")
		penalty += base ** 2 * 4
	if generate in hist:
		offences.append("the third offence of Plagiarism")
		penalty += base ** 2 * 3
	if not headedWord(generate, data):
		offences.append("the fourth offence of Headless")
		penalty += base ** 2 * 2
	if not nativeWord(generate, data):
		offences.append("the sixth offence of Foreign")
		penalty += base ** 2
	if len(generate) < base:
		offences.append("the seventh offence of Stump")
	if offences:
		data[2] -= penalty
		if len(offences) == 1:
			print("You have commited one offence being", offence[0], "and because of it, you have received its penalty of",penalty,"which shall be removed from your score reducing it to", data[2], end="!\n")
		else:
			print("You have committed", lexicon[len(offences)], "offences being", end=" ")
			for offence in offences[:-2]:
				print(offence, end=", ")
			print("and", offences[-1], end=" ")
			print("which accumulate a penalty of", penalty, "removed from your score and weakening it to", data[2], end="!\n")
		if multiplayer:
			print("Hey", data[0], end=", you might want to get serious if you're going to beat your foes.\n")
		else:
			print("Hey", data[0], end=", you might want to get serious if you're going to win this game.\n")
	else:
		print("Treasure in; Treasure Out!\nA great word generation valued at", wordValue(len(generate), base, False))
		data[2] += wordValue(len(generate), base, False) 
		print("Keep this up", data[0], "and you may have a chance with this new score of", data[2])
		hist.append(generate)
def main(dictionary):
	import random
	alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'y', 'v', 'w', 'x', 'y', 'z']
	history = []
	singlePlayer = []
	multiPlayer = []
	lexiconRank = ["1st", "2nd", "3rd", "4th", "5th", "6th", "7th", "8th"]
	wordNumber = ["one","two","three","four","five","six","seven","eight","nine","ten", "eleven", "twelve"]
	base = 0
	rounds = 0
	lineout()
	if yes_no("In need of instructions? (yes/no): "):
		tutorial = True
	else:
		tutorial = False
	if tutorial:
		input("Welcome to Digital-Esque-Scrabble-Esque by Otochi!\nYour first instruction is this: in the absence of any prompt, proceed by pressing return.")
		input("In the present of a prompt, answer 'yes' with any word which begins with 'Y'\nanswer 'no' with any word which begins with N\nanswer 'no' with any word that begins with N counts as no\nputting in no word assumes 'yes'\nputting in any other word assumes 'no'")
	lineout()
	if yes_no("Is this going to be a multiplayer game? "):
		lineout()
		print("**Multiplayer Mode Set**")
		lineout()
		print("How many players do we have (min of 2, max of 12): ", end="")
		numofPlayers = inputWordInteger(2,12)
		lineout()
		print("**Collecting Names**")
		for i in range(numofPlayers):
			print("And the name of the",lexiconRank[i],"player is: ",end="")
			name = input()
			board = ""
			score = 0
			multiPlayer.append([name,board,score])
		lineout()
		print("**Names Stored**")
		lineout()
	else:
		lineout()
		print("**Singleplayer Mode Set**")
		lineout()
		print("**Receiving Name**")
		lineout()
		singlePlayer.append(input("What is your name, lone player? "))
		singlePlayer.append("")
		singlePlayer.append(0)
		lineout()
		print("**Name Stored**")
		lineout()
	if tutorial:
		input("We are going to choose the difficulty setting of the game and shall first explain what each difficulty entails.")
		lineout()
		input("There are six difficulties which each control the length of the letter board (explained later), the score value of a word and the minimum length required of each word.")
		lineout()
		input("The first and fourth difficulties give a board of length 14.\nThe second and fifth difficulties give a board of length 16.\nThe third and sixth difficulties give a board of length 18.")
		lineout()
		input("Each letter in a word has a value according to its position from the upper median of the minimum length (the ones behind this have no value except the requirement); the value of a word is the sum of the letters.\nThe nth difficulty, n-value, controls the letter values each letter through a simple progression from n by n.\nThe n-value also controls the penalties for each word.")
		lineout()
		if multiPlayer:
			input("There will be a fixed number of rounds in the game so whoever comes out on top at the end of the game cycle is crowned while the rest receive lesser crowns and the bottom gets shamed.")
		if singlePlayer:
			input("Success and failure is determined by the reaching or not of an independent bar controlled by the n-value")
	print("From one to six, easy to hard, which difficulty level are we choosing?", end=" ")
	diff = inputWordInteger(1,6)
	lineout()
	if diff == 1:
		print("**Set to Easiest Difficulty**")
		base = 3
		lenofBoard = 14
	elif diff == 2:
		print("**Set to 2nd Easiest Difficulty**")
		base = 3
		lenofBoard = 16
	elif diff == 3:
		print("**Set to 3rd Easiest Difficulty**")
		base = 4
		lenofBoard = 18
	elif diff == 4:
		print("**Set to 3rd Hardest Difficulty**")
		base = 5
		lenofBoard = 14
	elif diff == 5:
		print("**Set to 2nd Hardest Difficulty**")
		base = 6
		lenofBoard = 16
	elif diff == 6:
		print("**Set to Hardest Difficulty**")
		base = 7
		lenofBoard = 18
	lineout()
	input("The difficulty level controls the capacity of the letter board: the unique set of characters which will be used in every word make.")
	if yes_no("Third question: are we leaving the generation of the boards and the determination of the number of rounds to automation? "):
		print("**Automatic Generation Selected**")
		lineout()
		print("**Deriving Round Number**")
		rounds = random.randint(3,30)
		print("Number of rounds to be played:",rounds,end=".\n")
		if not yes_no("Do you accept?"):
			print("If you knew you had a specific number in mind; why didn't you pick manual? No problem, be sure to be manual with this new program run.")
			return None
		lineout()
		if multiPlayer:
			print("**Generating the Board for the Players**\nFirst Note: your board will be displayed at every turn.\nSecond Note: recall that first letter of the board is required and the others are optional.")
			lineout()
			for row in multiPlayer:
				alphabetDealings = randomize(alphabet)
				for letter in alphabetDealings[:(lenofBoard - 1)]:
					row[1] += letter
				print("Dear",row[0]) 
				print("You have these board of letters:",row[1])
				lineout()
		else:
			print("**Generating the Board**\nFirst Note: your board will be displayed at every turn.\nSecond Note: recall that first letter of the board is required and the others are optional.")
			lineout()
			alphabetDealings = randomize(alphabet)
			for letter in alphabetDealings[:(lenofBoard - 1)]:
				singlePlayer[1] += letter
			print("Dear",singlePlayer[0], end=", ")
			print("This is your board:",singlePlayer[1])
			lineout()
	else:
		print("**Manual Generation Selected**")
		lineout()
		print("Number of rounds: ", end="")
		rounds = inputInteger("I believe we should be getting a positive number; please endeavour to input a number of rounds that is actually a number of rounds: ")
		if not yes_no("Do you confirm?"):
			print("You may now restart the program and load the round number you want or switch to auto [3-30] if you are too indecisive.")
			return None
		lineout()
		if multiPlayer:
			print("**Receiving Boards from Input**\nFirst Note: your board will be displayed at every turn.\nSecond Note: recall that first letter of the board is required and the others are optional.")
			lineout()
			for row in multiPlayer:
				print("Now let us get the board of", row[0], end=": ")
				row[1] += inputBoard(lenofBoard, row[0])
				lineout()
		else:
			print("**Receiving Board from Input**\nFirst Note: your board will be displayed at every turn.\nSecond Note: recall that first letter of the board is required and the others are optional.")
			lineout()
			print("Now, generate your board: ", end="")
			singlePlayer[1] += inputBoard(lenofBoard, singlePlayer[0])
			lineout()
	print("Now, let us begin!")
	lineout()
	if singlePlayer:
		soloVictory = rounds * (wordValue(lenofBoard/2, base, True))
		print(singlePlayer[0], end="! ")
		print("Good luck! You will need", soloVictory, "points to win. It's going to be a tough one so make sure you studied well.")
		for cycle in range(1, rounds):
			lineout()
			print("ROUND", str(cycle), end="... GO!\n")
			lineout()
			print("Generate a word...ANY word...from the letters [",singlePlayer[1],"] to bolster your score of [",singlePlayer[2],"]: ", end="")
			inputWord(dictionary, history, base, singlePlayer, False)
		lineout()
		print("FINAL ROUND...LET US BRING OUT...THE SUPERSTAR...OR THE SUPERFLOP!")
		lineout()
		print("Generate a word...ANY DANG WORD...from the letters [",singlePlayer[1],"] to make the final bolster (or atrophy) for your score of [",singlePlayer[2],"]: ", end="")
		inputWord(dictionary, history, base, singlePlayer, False)
		if singlePlayer[2] >= soloVictory:
			print("You win...\nWhat?...You thought you were going to get a huge celebration...this program is too primitive for that...hype yourself!")
		else:
			print("You lose...\nWhat?...You thought you were going to get a pity fest?...this program is too primitive for that...do that yourself.")
	else:
		print("In this game...we have: ", end="")
		for player in singlePlayer[:-2]:
			print(player[0], end=", ")
		print("and", singlePlayer[-1][0], "\nWhich one of you shall come out on top and which shall be the bottom feeder?\nAll of you can say what you want; but the game never lies.")
		for cycle in range(rounds-1):
			lineout()
			print("ROUND", str(cycle), end="...FIGHT!")
			for fighter in multiPlayer:
				print("Dear", fighter[0], end=", ")
				print("please make a word...ANY word...from your board of letters [",fighter[1],"] to bolster your score of [",fighter[2],"]: ", end="")
				inputWord(dictionary, history, base, fighter, True)
				lineout()
		lineout()
		print("FINAL ROUND...LET US BRING OUT...THE KING AND THE PEASANT...THE SUPERSTAR AND SUPERABYSS!")
		for fighter in multiPlayer:
			print("Dear", fighter[0], end=", ")
			print("please make a word...YOUR LAST WORD...from your board of letters [",fighter[1],"] to make the final bolster (or atrophy) for your score of [",fighter[2],"]: ", end="")
			inputWord(dictionary,history,base,fighter,True)
			lineout()
		print("**GAME COMPLETE: COMPILING RESULTS**")
		lineout()
		leaderboard = []
		ranking = {}
		for fighter in multiPlayer:
			leaderboard.append(fighter[2])
			ranking[fighter[2]] = fighter[0]
		leaderboard.sort()
		print("The *SUPERABYSS* of last place goes to",ranking[leaderboard[0]],"with a score of", leaderboard[0])
		for index in range(1, len(leaderboard)-1):
			position = len(leaderboard) - index
			print(lexiconRank[position], "place goes to", ranking[leaderboard[index]], "with a score of", leaderboard[index])
		lineout()
		print("AND...the *SUPERSTAR* of 1st place goes to", ranking[leaderboard[-1]],"with a score of", leaderboard[-1],"\nCongratulations!")
		lineout()
		print("Rematch?\tComeback?\tRevenge\tMake a point?\nOn what basis is this program going to be restarted friends?")
while True:
	main(dictionary)
	lineout()
	toLoop()