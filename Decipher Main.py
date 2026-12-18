
# COMP 340 - Decipher HW
# Student: [Ryan McGonagle]

import Decipher
import lexer
import parserEx
import evaluator

print("\nHello baby language.\nEnter baby exp and see what you get.")

while True:
    babyExp = input(">>> ")

    if babyExp == "poopoo":
        break

    try:
        srcCode = decipher.decipher(babyExp)

        print("Interpreted as: ", srcCode)

        tokSeq = lexer.tokenize(srcCode)
        rootNode = parserEx.parseEx(tokSeq)
        result = evaluator.evaluate(rootNode)

        print("The result is: ", result)

    except (ValueError, ZeroDivisionError) as error:
        print("Could not interpret expression:", error)

print("Now it is time to go poo poo.")
