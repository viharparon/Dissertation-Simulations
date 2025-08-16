#Dissertation Simulations

import numpy as np
import matplotlib.pyplot as plt

#INDEXING: 
#Network Generation


nodeNames = ['Barclays', 'HSBC', 'Lloyds', 'NatWest', 'Nationwide', 'Santander', 'buildSoc1', 'buildSoc2', 'buildSoc3', 'buildSoc4', 'buildSoc5', 'smallbank1', 'smallBank2', 'smallBank3', 'smallBank4', 'smallBank5']
lowerCapitalData = [33787, 144127, 37349, 28315, 16134, 11957, 2893, 2893, 2893, 2893, 2893, 1672, 1672, 1672, 1672, 1672]
upperCapitalData = [33864, 144163, 37712, 30187, 17732, 12720, 3280, 3280, 3280, 3280, 3280, 1785, 1785, 1785, 1785, 1785]
capitalFactorData = 1

lowerLendingData = [69358, 161729, 26448, 12048, 1759, 7153, 1096, 1096, 1096, 1096, 1096, 311, 311, 311, 311, 311]
upperLendingData = [75510, 170602, 32887, 16120, 1815, 7713, 2626, 2626, 2626, 2626, 2626, 550, 550, 550, 550, 550]
lendingFactorData = 1


def defineLendingAmounts(lowerLending, upperLending, lendingFactor):
    lendingVector = []

    for i, x in enumerate(nodeNames):
        lendingValue = np.random.uniform(lowerLending[i], upperLending[i])
        lendingVector.append(lendingValue * lendingFactor)


    return lendingVector

#Inputs are parameters, Connectedness?, Reserve Capital?
def defineNodes(lowerCapitalLimit, upperCapitalLimit, capitalFactor):
    '''Take as input the connectedness and reserve capital levels.
    Returns a vector that has the reserve capital of all the nodes.
    '''

    nodesVector = []
    for i, x in enumerate(nodeNames): #Generate uniformly distributed random numbers between lower and upper capital limits
        nodesVector.append(np.random.uniform(lowerCapitalLimit[i], upperCapitalLimit[i]))
    
    nodesVector = nodesVector * capitalFactor

    return nodesVector


bigBanksIndex = 6

buildingSocietiesIndex = 11

smallBanksIndex = 16

reserveCapitalParameter = 1

def defineCategoryLending(bigToBig, bigToBuild, bigToSmall, buildToBig, buildToBuild, buildToSmall, smallToBig, smallToBuild, smallToSmall):
    '''This function defines what proportion of total lending is from the first category to the second category.
    We generate a matrix of size 3x3, where rows are lenders and columns are borrowers.
    '''
    
    categoryLendingMatrix = np.array([[bigToBig, bigToBuild, bigToSmall], [buildToBig, buildToBuild, buildToSmall], [smallToBig, smallToBuild, smallToSmall]])
    
    return categoryLendingMatrix




def defineEdges(categoryMatrix, lendingAmounts):
    '''This function creates the edges that define the directed graph of the interbank lending network. To do this,
    we take the lending of each bank and split it among the categories then among the banks in the category
    '''
    edgesMatrix = []

    for i in range(bigBanksIndex):  #Create the big banks lending to each other bank
        
        bigLending = np.random.dirichlet([1.5, 1.5, 1.5, 1.5, 1.5])
        bigLendingScaled = np.multiply(bigLending, categoryMatrix[0][0])
        
        buildLending = np.random.dirichlet([1.5, 1.5, 1.5, 1.5, 1.5])
        buildLendingScaled = np.multiply(buildLending, categoryMatrix[0][1])

        smallLending = np.random.dirichlet([1.5, 1.5, 1.5, 1.5, 1.5])
        smallLendingScaled = np.multiply(smallLending, categoryMatrix[0][2])

        lendingMatrix = [item for sublist in [bigLendingScaled, buildLendingScaled, smallLendingScaled] for item in sublist]
        lendingMatrix = np.multiply(lendingMatrix, lendingAmounts[i])
        lendingMatrix = np.insert(lendingMatrix, i, 0)
        
        edgesMatrix.append(lendingMatrix)
    

    for i in range(bigBanksIndex, buildingSocietiesIndex):    #Create the building societies lending to each other bank
        bigLending = np.random.dirichlet([1.5, 1.5, 1.5, 1.5, 1.5, 1.5])
        bigLendingScaled = np.multiply(bigLending, categoryMatrix[1][0])
        
        buildLending = np.random.dirichlet([1.5, 1.5, 1.5, 1.5])
        buildLendingScaled = np.multiply(buildLending, categoryMatrix[1][1])

        smallLending = np.random.dirichlet([1.5, 1.5, 1.5, 1.5, 1.5])
        smallLendingScaled = np.multiply(smallLending, categoryMatrix[1][2])

        lendingMatrix = [item for sublist in [bigLendingScaled, buildLendingScaled, smallLendingScaled] for item in sublist]
        lendingMatrix = np.multiply(lendingMatrix, lendingAmounts[i])
        lendingMatrix = np.insert(lendingMatrix, i, 0)

        edgesMatrix.append(lendingMatrix)

    for i in range(buildingSocietiesIndex, smallBanksIndex):    #Create the small banks lending to each other bank
        
        bigLending = np.random.dirichlet([1.5, 1.5, 1.5, 1.5, 1.5, 1.5])
        bigLendingScaled = np.multiply(bigLending, categoryMatrix[2][0])
        
        buildLending = np.random.dirichlet([1.5, 1.5, 1.5, 1.5, 1.5])
        buildLendingScaled = np.multiply(buildLending, categoryMatrix[2][1])

        smallLending = np.random.dirichlet([1.5, 1.5, 1.5, 1.5])
        smallLendingScaled = np.multiply(smallLending, categoryMatrix[2][2])

        lendingMatrix = [item for sublist in [bigLendingScaled, buildLendingScaled, smallLendingScaled] for item in sublist]
        lendingMatrix = np.multiply(lendingMatrix, lendingAmounts[i])
        lendingMatrix = np.insert(lendingMatrix, i, 0)
        
        
        edgesMatrix.append(lendingMatrix)



    return edgesMatrix




def defineStartingHVector(edges, nodes, defaultingNodesList): #This Function defines the starting h values in [0,1] for all the nodes
    hVector = []

    for i, x in enumerate(nodes):
        if i in defaultingNodesList:
            hVector.append(float(1))
        else:
            hVector.append(0)


    return hVector


def defineStartingSVector(edges, nodes, defaultingNodesList): 
    '''This function defines the starting s values from {U,D,I}, but we use {0,1,2} instead
    '''
    sVector = []

    for i, x in enumerate(nodes):
        if i in defaultingNodesList:
            sVector.append(1)
        else:
            sVector.append(0)


    return sVector


def defineImpactMatrixW(edges, nodes):
    '''This function defines the impact matrix, called W in the DebtRank methodology.
    Note: In the DebtRank documentation, ij refers both to the lending from i to j, and also the impact of i on j,
    hence the need to transpose the matrix since the impact of a default is on the lender
    '''

    impactMatrix = np.empty(np.shape(edges))
    

    for i, x in enumerate(nodes):
        impactMatrix[i] = edges[i] / nodes [i]

    impactMatrix = np.minimum(impactMatrix, 1)

    impactMatrix = np.transpose(impactMatrix)
    

    return impactMatrix

#Throughout, the number edges[i][j] is the amount invested by node i in the node j.


def defineNuVector(edges, nodes, impactMatrix):
    '''In this function, we create a vector for storing the sum values of lending of each node,
    as well as define the relative impact, nu, as defined in the paper on DebtRank.
    '''

    aVector = []

    totalLending = np.sum(edges)

    for i, x in enumerate(nodes):
        aVector.append(sum(edges[i]))

    nuVector = aVector / totalLending
    
    bigImpact = []

    for i, x in enumerate(nodes):
        bigImpact.append(sum([impactMatrix[i][j]*nuVector[j] for j, x in enumerate(nodes)]))

    return nuVector



def nextStep(edges, nodes, impactMatrix, hList, sList):
    '''{U,D,I}, but we use {0,1,2} instead
    '''
    #Define the next vector of h-values in this loop

    nextHList = hList
    
    nextSList = sList

    for i in range(len(hList)):
        for j in range(len(nextHList)):
            if sList[j] == 1:
                nextHList[i] += impactMatrix[j][i] * hList[j]
    
    nextHList = np.minimum(nextHList, 1)

    for i, x in enumerate(sList):
        if hList[i] > 0.0001 and x != 2:
            nextSList[i] = 1
        elif x == 1:
            nextSList[i] = 2

    nextEdges = edges
    nextNodes = nodes

    return nextEdges, nextNodes, impactMatrix, nextHList, nextSList


def runSimulation(edges, nodes, impactMatrix, startingH, startingS, T):

    hList = startingH
    sList = startingS

    for t in range(T):
        edges, nodes, impactMatrix, hList, sList = nextStep(edges, nodes, impactMatrix, hList, sList)



    return edges, nodes, hList, sList

debtRankAverageList = []

defaultingNodesList = [7]

debtRanks = []



for x in defaultingNodesList: #Quantiles
    defaultingNodesData = [x]

    debtRankAverages = []


    quantilesList = []


    for i in range(0, 100, 5):

        debtRankList = []

        for k in range(1000):
            bigBankConnection = i/100

            smallerConnection = (1-bigBankConnection)/2
            
            #bigLendingDistribution = np.random.dirichlet([bigBankConnection+0.1, 1, 1])

            bigLendingDistribution = [bigBankConnection, smallerConnection, smallerConnection]
            categoryMatrixData = [bigLendingDistribution,[0.2, 0.6, 0.2],[0.2, 0.2, 0.6]]



            lendingFactors = 1
            lendingAmounts = defineLendingAmounts(lowerLendingData, upperLendingData, lendingFactors)

            edgesData = defineEdges(categoryMatrixData, lendingAmounts)

            nodesData = defineNodes(lowerCapitalData, upperCapitalData, capitalFactorData)

            impactData = defineImpactMatrixW(edgesData, nodesData)

            hData = defineStartingHVector(edgesData, nodesData, defaultingNodesData)

            sData = defineStartingSVector(edgesData, nodesData, defaultingNodesData)

            finalEdges, finalNodes, finalHList, finalSList = runSimulation(edgesData, nodesData, impactData, hData, sData, 10)

            nuVectorData = defineNuVector(edgesData, nodesData, impactData)

            

            debtRankList.append(np.dot(finalHList, nuVectorData) - np.dot(hData, nuVectorData))


        

        print(f'10th quantile: {np.quantile(debtRankList, 0.1)}')
        print(f'90th quantile: {np.quantile(debtRankList, 0.95)}')
        
        quantilesList.append(np.quantile(debtRankList, 0.95))

        debtRankAverages.append([np.average(debtRankList), i])
        
        debtRanks.append([debtRankList, i, x])
        
    
    xVals = range(0, 100, 5)
    yVals = quantilesList
    plt.figure(figsize = (10,10))
    plt.plot(xVals, yVals, marker='o', linestyle='-', linewidth=2, markersize=6)

    plt.xlabel('Big Bank Concentration')
    plt.ylabel('DebtRank 95th Quantile')
    plt.title(f'{nodeNames[x]}')
    plt.grid(True, alpha=0.3)

    plt.show()

    print(debtRankAverages)
    debtRankAverageList.append(debtRankAverages)


for x in defaultingNodesList: #Reserve Capital
    defaultingNodesData = [x]

    debtRankAverages = []


    quantilesList = []


    for i in range(0, 200, 20):

        debtRankList = []
        capitalFactorData = (i+1)/100
        for k in range(1000):
            
            
            #bigLendingDistribution = np.random.dirichlet([bigBankConnection+0.1, 1, 1])

            bigLendingDistribution = [0.6, 0.2, 0.2]
            categoryMatrixData = [bigLendingDistribution,[0.2, 0.6, 0.2],[0.2, 0.2, 0.6]]



            lendingFactors = 1

            
            lendingAmounts = defineLendingAmounts(lowerLendingData, upperLendingData, lendingFactors)

            edgesData = defineEdges(categoryMatrixData, lendingAmounts)

            nodesData = defineNodes(lowerCapitalData, upperCapitalData, capitalFactorData)

            impactData = defineImpactMatrixW(edgesData, nodesData)

            hData = defineStartingHVector(edgesData, nodesData, defaultingNodesData)

            sData = defineStartingSVector(edgesData, nodesData, defaultingNodesData)

            finalEdges, finalNodes, finalHList, finalSList = runSimulation(edgesData, nodesData, impactData, hData, sData, 10)

            nuVectorData = defineNuVector(edgesData, nodesData, impactData)

            

            debtRankList.append(np.dot(finalHList, nuVectorData) - np.dot(hData, nuVectorData))


        

        print(f'10th quantile: {np.quantile(debtRankList, 0.1)}')
        print(f'90th quantile: {np.quantile(debtRankList, 0.95)}')
        
        quantilesList.append(np.quantile(debtRankList, 0.95))

        debtRankAverages.append([np.average(debtRankList), i])
        
        debtRanks.append([debtRankList, i, x])
        
    
    xVals = range(0, 100, 5)
    yVals = quantilesList
    plt.figure(figsize = (10,10))
    plt.plot(xVals, yVals, marker='o', linestyle='-', linewidth=2, markersize=6)

    plt.xlabel('Big Bank Concentration')
    plt.ylabel('DebtRank 95th Quantile')
    plt.title(f'{nodeNames[x]}')
    plt.grid(True, alpha=0.3)

    plt.show()

    print(debtRankAverages)
    debtRankAverageList.append(debtRankAverages)





print(debtRanks)



for i, x in enumerate(debtRankAverageList):
    xVals, yVals = zip(*x)
    plt.figure(figsize = (10,10))
    plt.plot(yVals, xVals, marker='o', linestyle='-', linewidth=2, markersize=6)

    plt.xlabel('Proportion of Lending of Big Banks')
    plt.ylabel('DebtRank')
    plt.title(f'{nodeNames[defaultingNodesList[i]]}')
    plt.grid(True, alpha=0.3)

plt.show()