# Name: Pape Ndiaye
# Class: CSC 110 - Fall 2025
# Programming Project:TV Show Data
# Due date: 12/08/2025
# This program loads TV show information from a CSV file and allows the user
# to explore it using a menu. Users may:
# search for all shows with a certain rating
# search for a specific show by title (binary search)
# find the highest-scoring show within a year range
# compute the average score for a rating
# compare one show’s score to all higher-scoring shows

def getData(fname):
    titleList = []
    ratingList = []
    yearList = []
    scoreList = []

    maxAttempts = 5
    attempts = 0
    openFile = False
    currentName = fname

    # Try to open the file with bounded retries
    while openFile == False and attempts < maxAttempts:
        try:
            inFile = open(currentName, "r")
            openFile = True
        except IOError:
            print("Invalid file name - try again")
            currentName = input("Enter the name of the data file: ")
            attempts += 1

    # If still not opened, return empty lists
    if openFile == False:
        print("Too many invalid attempts. Exiting.")
        return [], [], [], []

    inFile.readline()

    # Read and store all rows into parallel lists
    for line in inFile:
        line = line.strip()

        # Only process non-empty lines
        if line != "":
            parts = line.split(",")
            titleList.append(parts[0])
            ratingList.append(parts[1])
            yearList.append(int(parts[2]))
            scoreList.append(int(parts[3]))

    inFile.close()
    return titleList, ratingList, yearList, scoreList


# Creates a list of ratings in the order they appear in the ratingList 
def buildValidRatings(ratingList):
    valid = []
    i = 0
    while i < len(ratingList):
        if ratingList[i] not in valid:
            valid.append(ratingList[i])
        i += 1
    return valid


# Builds a list of indexes 
def makeIndexList(n):
    idx = []
    i = 0
    while i < n:
        idx.append(i)
        i += 1
    return idx


# Performs binary search on the already sorted titleList.
# Returns the index of the title if found, otherwise returns -1.
def findTitleBinary(titleList, targetTitle):
    low = 0
    high = len(titleList) - 1
    target = targetTitle.strip().lower()

    while low <= high:
        mid = (low + high) // 2
        midTitle = titleList[mid].strip().lower()

        if midTitle == target:
            return mid
        elif midTitle < target:
            low = mid + 1
        else:
            high = mid - 1

    return -1


# Scans the ratingList and returns a list of all indices whose rating matches
# the user-given rating. If none match, the list will be empty.
def getIndicesWithRating(ratingList, desiredRating):
    indices = []
    i = 0
    while i < len(ratingList):
        if ratingList[i] == desiredRating:
            indices.append(i)
        i += 1
    return indices


# Repeatedly prompts the user for a valid year from the data 
def checkYear(promptMsg, yearList):
    yearValid = False
    while yearValid == False:
        try:
            year = int(input(promptMsg))
            if year not in yearList:
                print("Invalid year - try again")
            else:
                yearValid = True
        except ValueError:
            print("Invalid entry - try again")
    return year


# Prints the year-range header and repeatedly prompts for a valid pair of years
def getYears(yearList):
    print("Enter year range to search (oldest year first)")
    yearsValid = False

    while yearsValid == False:
        year1 = checkYear("Year1: ", yearList)
        year2Valid = False
        while year2Valid == False:
            year2 = checkYear("Year2: ", yearList)
            if year2 <= year1:
                print("Second year should be after first year - try again")
                year2Valid = True   
            else:
                yearsValid = True
                year2Valid = True
    return year1, year2


# Searches all shows whose year falls within the given inclusive range.
# Tracks the highest score found and returns that show’s index.
# If no shows fall within the range, returns -1.
def getHighestScoreInYearRange(yearList, scoreList, startYear, endYear):
    bestIndex = -1
    bestScore = -1

    i = 0
    while i < len(yearList):
        if startYear <= yearList[i] <= endYear:
            if bestIndex == -1 or scoreList[i] > bestScore:
                bestIndex = i
                bestScore = scoreList[i]
        i += 1

    return bestIndex


# Computes the average score among all shows whose rating equals desiredRating.
# Returns the average
def computeAverageScoreForRating(ratingList, scoreList, desiredRating):
    total = 0.0
    count = 0

    i = 0
    while i < len(ratingList):
        if ratingList[i] == desiredRating:
            total += scoreList[i]
            count += 1
        i += 1

    if count == 0:
        return -1.0

    return total / count


# Returns a list of indices for all shows whose score is strictly greater
# than the given thresholdScore. Used for comparing shows.
def getShowsWithScoreGreaterThan(scoreList, thresholdScore):
    indices = []
    i = 0
    while i < len(scoreList):
        if scoreList[i] > thresholdScore:
            indices.append(i)
        i += 1
    return indices


# Performs a selection sort on a list of index values, using yearList as the key.
# Does not modify the original data and instead sorts the index list.
def sortIndicesByYear(yearList):
    indexList = makeIndexList(len(yearList))

    i = 0
    while i < len(indexList) - 1:
        minPos = i
        j = i + 1
        while j < len(indexList):
            if yearList[indexList[j]] < yearList[indexList[minPos]]:
                minPos = j
            j += 1

        # swap
        temp = indexList[i]
        indexList[i] = indexList[minPos]
        indexList[minPos] = temp

        i += 1

    return indexList


# Writes a CSV file whose rows appear in ascending year order based on the sorted index list.
def writeYearSortedCSV(outFileName, indexList, titleList, ratingList, yearList, scoreList):
    out = open(outFileName, "w")
    out.write("Title,Rating,Year,Score\n")

    i = 0
    while i < len(indexList):
        idx = indexList[i]
        line = (
            titleList[idx]
            + ","
            + ratingList[idx]
            + ","
            + str(yearList[idx])
            + ","
            + str(scoreList[idx])
            + "\n"
        )
        out.write(line)
        i += 1

    out.close()


# Produces an aligned text line for printing a single show.
# Columns: title(40), space, rating(8), space, year(5), space, score(4)
def formatRecordLine(title, rating, year, score):
    t = title.ljust(40)
    r = rating.ljust(8)
    y = str(year).ljust(5)
    s = str(score).ljust(4)
    return t + " " + r + " " + y + " " + s


# Print all shows at the given indices.
def printResultsForIndices(titleList, ratingList, yearList, scoreList, idxList):
    if len(idxList) == 0:
        print("\nNo shows meet your criteria\n")
        return

    print("\nThe TV shows that meet your criteria are: \n")
    header = (
        "TITLE".ljust(40)
        + " "
        + "RATING".ljust(8)
        + " "
        + "YEAR".ljust(5)
        + " "
        + "SCORE".ljust(4)
    )
    print(header)

    i = 0
    while i < len(idxList):
        idx = idxList[i]
        print(formatRecordLine(titleList[idx], ratingList[idx], yearList[idx], scoreList[idx]))
        i += 1


# Displays the list of available actions for the user.
def printMenu():
    print("\nPlease choose one of the following options:")
    print("1--Find all shows with a certain rating")
    print("2--Find the show with the highest score released in a specified range of years")
    print("3--Search for a show by title")
    print("4--Find the average score for films with a specific rating")
    print("5--Find all shows with a score higher than the score for a given show")
    print("6--Sort all lists by year and write results to a new file")
    print("7--Quit")


# Prompts for a valid rating
def promptForValidRating(validRatings):
    ratingValid = False
    while ratingValid == False:
        rating = input("Enter rating: ")
        if rating in validRatings:
            ratingValid = True
        else:
            print("Invalid entry - try again")
    return rating


# Prompts for a valid title (used in option 5)
def titleExists(titleList):
    validTitle = False
    while validTitle == False:
        title = input("Enter title: ")
        if title in titleList:
            validTitle = True
        else:
            print("Invalid entry - try again")
    return title


def main():
    filename = input("Enter the name of the data file: ")
    titleList, ratingList, yearList, scoreList = getData(filename)

    # If the file couldn't be opened, stop the program safely.
    if len(titleList) == 0:
        return

    validRatings = buildValidRatings(ratingList)

    validChoices = ['1', '2', '3', '4', '5', '6', '7']

    menuText = (
        "\nPlease choose one of the following options:\n"
        "1--Find all shows with a certain rating\n"
        "2--Find the show with the highest score released in a specified range of years\n"
        "3--Search for a show by title\n"
        "4--Find the average score for films with a specific rating\n"
        "5--Find all shows with a score higher than the score for a given show\n"
        "6--Sort all lists by year and write results to a new file\n"
        "7--Quit\n"
        "Choice==> "
    )

    # First menu prompt
    choice = input(menuText)
    while choice not in validChoices:
        print("Invalid entry - try again")
        choice = input("Choice==> ")

    while choice != '7':
        if choice == '1':
            # Search by rating
            rating = promptForValidRating(validRatings)
            idxList = getIndicesWithRating(ratingList, rating)
            printResultsForIndices(titleList, ratingList, yearList, scoreList, idxList)

        elif choice == '2':
            # Highest-rated show in a year range
            startYear, endYear = getYears(yearList)
            idx = getHighestScoreInYearRange(yearList, scoreList, startYear, endYear)
            if idx != -1:
                printResultsForIndices(titleList, ratingList, yearList, scoreList, [idx])
            else:
                print("\nNo shows meet your criteria\n")

        elif choice == '3':
            
            title = input("Enter show title: ")
            idx = findTitleBinary(titleList, title)
            if idx == -1:
                print("\nNo shows meet your criteria\n")
            else:
                printResultsForIndices(titleList, ratingList, yearList, scoreList, [idx])

        elif choice == '4':
            # Average score for a rating
            rating = promptForValidRating(validRatings)
            avg = computeAverageScoreForRating(ratingList, scoreList, rating)
            if avg < 0:
                print("\nNo shows meet your criteria\n")
            else:
                print(f"\nThe average score for shows with a {rating} rating is {avg:.2f}")

        elif choice == '5':
            # Compare one show’s score to all higher-scoring shows
            title = titleExists(titleList)
            idx = findTitleBinary(titleList, title)
            thresholdScore = scoreList[idx]
            higherIdxList = getShowsWithScoreGreaterThan(scoreList, thresholdScore)
            printResultsForIndices(titleList, ratingList, yearList, scoreList, higherIdxList)

        elif choice == '6':
            # Write year sorted CSV file
            indexList = sortIndicesByYear(yearList)
            outFileName = "year-sorted-shows.csv"
            writeYearSortedCSV(outFileName, indexList, titleList, ratingList, yearList, scoreList)
            print("Data sorted by years written to file year-sorted-shows.csv")

        # Re-prompt menu after each action
        choice = input(menuText)
        while choice not in validChoices:
            print("Invalid entry - try again")
            choice = input("Choice==> ")

    print("Good-bye")


if __name__ == "__main__":
    main()
