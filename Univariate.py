class Univariate():
    def QuanQual(dataset):
        Quan=[]
        Qual=[]
        for ColumnName in dataset.columns:
            #print(ColumnName)
            if(dataset[ColumnName].dtype=='O'):
                #print("qual")
                Qual.append(ColumnName)
            else:
                #print("quan")
                Quan.append(ColumnName)              
        return Quan,Qual

    def FreqTable(ColumnName,dataset):
        FreqTable=pd.DataFrame(columns=["Unique_Values","Frequency","Relative Frequency","Cusum"])
        FreqTable["Unique_Values"]=dataset[ColumnName].value_counts().index
        FreqTable["Frequency"]=dataset[ColumnName].value_counts().values
        FreqTable["Relative Frequency"]=(FreqTable["Frequency"]/103)
        FreqTable["Cusum"]=(FreqTable["Relative Frequency"].cumsum())
        return FreqTable

    def Univariate(dataset,Quan):
    descriptive=pd.DataFrame(index="Mean","Median","Mode","Q1:25%","Q2:50%",
                            "Q3:75%","99%","Q4:100%","IQR","1.5rule","Lesser","Greater","Min","Max"],columns=Quan)
    for ColumnName in Quan:
        descriptive[ColumnName]["Mean"]=dataset[ColumnName].mean()
        descriptive[ColumnName]["Median"]=dataset[ColumnName].median()
        descriptive[ColumnName]["Mode"]=dataset[ColumnName].mode()[0]
        descriptive[ColumnName]["Q1:25%"]=dataset.describe()[ColumnName]["25%"]
        descriptive[ColumnName]["Q2:50%"]=dataset.describe()[ColumnName]["50%"]
        descriptive[ColumnName]["Q3:75%"]=dataset.describe()[ColumnName]["75%"]
        descriptive[ColumnName]["99%"]=np.percentile(dataset[ColumnName],99)
        descriptive[ColumnName]["Q4:100%"]=dataset.describe()[ColumnName]["max"]
        descriptive[ColumnName]["IQR"]=dataset.describe()[ColumnName]["75%"]-dataset.describe()[ColumnName]["25%"]
        descriptive[ColumnName]["1.5rule"]=1.5*descriptive[ColumnName]["IQR"]
        descriptive[ColumnName]["Lesser"]=descriptive[ColumnName]["Q1:25%"]-descriptive[ColumnName]["1.5rule"]
        descriptive[ColumnName]["Greater"]=descriptive[ColumnName]["Q3:75%"]+descriptive[ColumnName]["1.5rule"]
        descriptive[ColumnName]["Min"]=dataset[ColumnName].min()
        descriptive[ColumnName]["Max"]=dataset[ColumnName].max()
    return descriptive  

    def replacement():
        for ColumnName in lesser:
            dataset[ColumnName][dataset[ColumnName]<descriptive[ColumnName]["Lesser"]]=descriptive[ColumnName]["Lesser"]
        for ColumnName in greater:  
            dataset[ColumnName][dataset[ColumnName]>descriptive[ColumnName]["Greater"]]=descriptive[ColumnName]["Greater"]
        return lesser,greater  
d
    def outlayer_columnName():
        lesser=[]
        greater=[]
        for ColumnName in Quan:
            if(descriptive[ColumnName]["Min"]<descriptive[ColumnName]["Lesser"]):
                lesser.append(ColumnName)
            if(descriptive[ColumnName]["Max"]>descriptive[ColumnName]["Greater"]):   
                  greater.append(ColumnName)
        return lesser,greater 