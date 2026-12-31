STEP 1





#### 1.1 (PROBLEM STATEMENT)



The banking industry processes millions of financial transactions every day through online banking, mobile banking, credit cards, and digital payment systems. While the vast majority of these transactions are legitimate, a small number are fraudulent and can result in significant financial losses, reputational damage, and reduced customer trust. Due to the high volume and speed of transactions, manually detecting fraudulent activities in real time is impractical. Therefore, there is a need for an automated machine learning system that can accurately identify fraudulent transactions, enabling financial institutions to prevent fraud, minimize losses, and enhance the security of digital payment systems.



#### 1.2 (DATASET)

DataSet Name:(IEEE-CIS Fraud Detection)

Source:IEEE Computational Intelligence Society (IEEE-CIS) \& Vesta Corporation (Kaggle Competition)

URL:https://www.kaggle.com/competitions/ieee-fraud-detection/data



###### Availability:

The dataset is publicly available through the official Kaggle competition website for research and educational purposes. It contains anonymized transaction and identity information and does not include personally identifiable information (PII), making it suitable for academic research.



###### Collection Period:

The dataset represents approximately (six months of real-world e-commerce transaction data) collected by Vesta Corporation.



###### Dataset Information:

The training dataset contains \*\*590,540 transaction records\*\*. It consists of \*\*394 transaction features\*\* and \*\*41 identity features\*\*, which are merged using the common key \*\*TransactionID\*\*, resulting in approximately \*\*434 features\*\*. The target variable is (isFraud), where \*\*1\*\* represents a fraudulent transaction and \*\*0\*\* represents a legitimate transaction. The dataset contains approximately \*\*20,663 fraudulent transactions (3.5%)\*\* and \*\*569,877 legitimate transactions (96.5%)\*\*, making it an imbalanced binary classification problem.



The dataset includes both numerical and categorical features such as transaction amount, product category (`ProductCD`), payment card information (`card1`–`card6`), address information (`addr1`, `addr2`), purchaser and recipient email domains, fraud-related match indicators (`M1`–`M9`), device type, device information, identity attributes (`id\_12`–`id\_38`), and `TransactionDT`, which represents the elapsed time from a reference date rather than an actual timestamp.



###### Why This Dataset Was Chosen?

The IEEE-CIS Fraud Detection dataset satisfies all the project requirements because it is a \*\*publicly available\*\*, \*\*well-documented\*\*, and \*\*widely used\*\* benchmark dataset for fraud detection research. It addresses a real-world banking and e-commerce fraud detection problem, contains a large number of transactions with both numerical and categorical features, and provides a clearly defined target variable (`isFraud`) suitable for binary classification. The dataset supports comprehensive exploratory data analysis, preprocessing, feature engineering, supervised learning, artificial neural networks, and unsupervised learning, making it appropriate for an MS-level machine learning project. Furthermore, because the data are anonymized and do not contain personally identifiable information, they can be used for academic research without privacy or legal concerns.  









#### 1.3 Research Question



###### Research Question



Can machine learning models accurately detect fraudulent e-commerce transactions using historical transaction and identity data while minimizing false positives and false negatives?



##### Testable Hypotheses



###### Null Hypothesis (H₀):

Machine learning models do not significantly improve the detection of fraudulent transactions compared with a baseline approach.



###### Alternative Hypothesis (H₁):  

Machine learning models can accurately identify fraudulent transactions by learning patterns from historical transaction and identity data, resulting in improved fraud detection performance.



###### Prediction Task



The objective of this project is to develop a \*\*binary classification\*\* model that predicts whether a transaction is \*\*fraudulent (`isFraud = 1`)\*\* or \*\*legitimate (`isFraud = 0`)\*\* using transaction and identity features provided in the IEEE-CIS Fraud Detection dataset.



###### Intended Users / Stakeholders



The proposed fraud detection system is intended for banks, financial institutions, e-commerce platforms, online payment service providers, fraud investigation teams, and cybersecurity analysts. It can also indirectly benefit customers by helping protect their accounts from unauthorized and fraudulent transactions.

###### 

###### Practical Value



Accurately detecting fraudulent transactions can help financial institutions and e-commerce companies reduce financial losses, improve customer trust, strengthen payment security, minimize manual fraud investigation efforts, and enable faster identification of suspicious transactions. The outcomes of this project can support the development of more reliable and efficient real-time fraud detection systems.

