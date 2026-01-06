import math
import time


def ciagFibonacciegoIteracyjnie(n):
    if n == 0: return 0
    if n == 1 or n == 2: return 1
    f0 = 0
    f1 = 1
    liczba = 0

    for i in range(2, n + 1):
        liczba = f0 + f1
        f0 = f1
        f1 = liczba

    return liczba


def mnozenieMacierzy(A, B):
    a = A[0][0]
    b = A[0][1]
    c = A[1][0]
    d = A[1][1]

    a1 = B[0][0]
    b1 = B[0][1]
    c1 = B[1][0]
    d1 = B[1][1]

    lewyGorny = a * a1 + b * c1
    prawyGorny = a * b1 + b * d1
    lewyDolny = c * a1 + d * c1
    prawyDolny = c * b1 + d * d1

    return [[lewyGorny, prawyGorny], [lewyDolny, prawyDolny]]

def ciagFibonacciegoMacierz(n):
    if n == 0: return 0
    if n == 1: return 1

    M = [[1, 1], [1, 0]]

    wynik = [[1, 0], [0, 1]]

    licznik = n
    while licznik > 0:
        if licznik % 2 == 1:
            wynik = mnozenieMacierzy(wynik, M)
        M = mnozenieMacierzy(M, M)
        licznik = licznik // 2

    return wynik[0][1]

def wzorEuleraBineta(n):
    licznik = (1 + math.sqrt(5))**n - (1 - math.sqrt(5))**n
    mianownik = (2**n) * math.sqrt(5)

    wynik = licznik / mianownik

    return int(round(wynik))

def testBineta(n):
    wynikMacierz = ciagFibonacciegoMacierz(n)
    wynikBinet = wzorEuleraBineta(n)

    print("Na macierzach: " + str(wynikMacierz), "Wzorem eulera-bineta: " + str(wynikBinet))
    if (wynikMacierz == wynikBinet):
        print("wyniki pasuja")
    else:
        print("wyniki nie pasuja")


def testCzasuWykonania():
    przyklady = [6, 600, 6000, 60000, 600000]

    czasyLiniowo = []
    czasyLog = []

    for x in przyklady:
        start = time.time()
        ciagFibonacciegoIteracyjnie(x)
        stop = time.time()
        czasWykonaniaLiniowo = stop - start
        czasyLiniowo.append(czasWykonaniaLiniowo)

        start1 = time.time()
        ciagFibonacciegoMacierz(x)
        stop1 = time.time()
        czasWykonaniaLog = stop1 - start1
        czasyLog.append(czasWykonaniaLog)

    print("Czasy dla algorytmu ciagu fib. (O(n)): " + str(czasyLiniowo))
    print("Czasy dla algorytmu ciagu fib. (O(logn): " + str(czasyLog))


print("test bineta dla 300:")
testBineta(300)

testCzasuWykonania()

jakiAlgorytm = input("Wybierz algorytm (1 = na macierzach; 0 = iteracyjnie):")



if jakiAlgorytm == "1":
    n = int(input("Podaj, który wyraz ciągu Fibonacciego chcesz obliczyć:"))
    print(ciagFibonacciegoMacierz(n))
    print("test bineta:")
    testBineta(n)
elif jakiAlgorytm == "0":
    n = int(input("Podaj, który wyraz ciągu Fibonacciego chcesz obliczyć:"))
    print(ciagFibonacciegoIteracyjnie(n))
    print("test bineta:")
    testBineta(n)
else:
    print("Zle wybrales algorytm! Wpisz 1 lub 0 zaleznie od tego ktory algorytm chcesz uzyc.")
