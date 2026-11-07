---
sumber: paper/The Chi-square test of independence.pdf
doi: 10.11613/BM.2013.018
---

# **<mark>Lessons in biostatistics</mark>** 

## **The Chi-square test of independence** 

#### Mary L. McHugh 

Department of Nursing, School of Health and Human Services, National University, Aero Court, San Diego, California, USA 

Corresponding author: mchugh8688@gmail.com 

##### **Abstract** 

The Chi-square statistic is a non-parametric (distribution free) tool designed to analyze group diff erences when the dependent variable is measured at a nominal level. Like all non-parametric statistics, the Chi-square is robust with respect to the distribution of the data. Specifi cally, it does not require equality of variances among the study groups or homoscedasticity in the data. It permits evaluation of both dichotomous independent variables, and of multiple group studies. Unlike many other non-parametric and some parametric statistics, the calculations needed to compute the Chi-square provide considerable information about how each of the groups performed in the study. This richness of detail allows the researcher to understand the results and thus to derive more detailed information from this statistic than from many others. 

The Chi-square is a signifi cance statistic, and should be followed with a strength statistic. The Cramer’s V is the most common strength test used to test the data when a signifi cant Chi-square result has been obtained. Advantages of the Chi-square include its robustness with respect to distribution of the data, its ease of computation, the detailed information that can be derived from the test, its use in studies for which parametric assumptions cannot be met, and its fl exibility in handling data from both two group and multiple group studies. Limitations include its sample size requirements, diffi  culty of interpretation when there are large numbers of categories (20 or more) in the independent or dependent variables, and tendency of the Cramer’s V to produce relative low correlation measures, even for highly signifi cant results. 

**Key words:** Chi-square; non-parametric; assumptions; categorical data; statistical analysis 

_Received:  April 1, 2013_ 

_Accepted: May 6, 2013_ 

### **Introduction** 

The Chi-square test of independence (also known as the Pearson Chi-square test, or simply the Chisquare) is one of the most useful statistics for testing hypotheses when the variables are nominal, as often happens in clinical research. Unlike most statistics, the Chi-square (χ<sup>2</sup> ) can provide information not only on the signifi cance of any observed differences, but also provides detailed information on exactly which categories account for any diff erences found. Thus, the amount and detail of information this statistic can provide renders it one of the most useful tools in the researcher’s array of available analysis tools. As with any statistic, there 

are requirements for its appropriate use, which are called “assumptions” of the statistic. Additionally, the χ<sup>2</sup> is a signifi cance test, and should always be coupled with an appropriate test of strength. 

The Chi-square test is a non-parametric statistic, also called a distribution free test. Non-parametric tests should be used when any one of the following conditions pertains to the data: 

1. The level of measurement of all the variables is nominal or ordinal. 

2. The sample sizes of the study groups are unequal; for the χ<sup>2</sup> the groups may be of equal size or unequal size whereas some parametric tests require groups of equal or approximately equal size. 

3. The original data were measured at an interval or ratio level, but violate one of the following assumptions of a parametric test: 

- a) The distribution of the data was seriously skewed or kurtotic (parametric tests assume approximately normal distribution of the dependent variable), and thus the researcher must use a distribution free statistic rather than a parametric statistic. 

- b) The data violate the assumptions of equal variance or homoscedasticity. 

- c) For any of a number of reasons (1), the continuous data were collapsed into a small number of categories, and thus the data are no longer interval or ratio. 

### **Assumptions of the Chi-square** 

As with parametric tests, the non-parametric tests, including the χ<sup>2</sup> assume the data were obtained through random selection. However, it is not uncommon to fi nd inferential statistics used when data are from convenience samples rather than random samples. (To have confi dence in the results when the random sampling assumption is violated, several replication studies should be performed with essentially the same result obtained). Each non-parametric test has its own specifi c assumptions as well. The assumptions of the Chisquare include: 

- 1) The data in the cells should be frequencies, or counts of cases rather than percentages or some other transformation of the data. 

- 2) The levels (or categories) of the variables are mutually exclusive. That is, a particular subject fits into one and only one level of each of the variables. 

- 3) Each subject may contribute data to one and only one cell in the χ<sup>2</sup> . If, for example, the same subjects are tested over time such that the comparisons are of the same subjects at Time 1, Time 2, Time 3, etc., then χ<sup>2</sup> may not be used. 

- 4) The study groups must be independent. This means that a different test must be used if the two groups are related. For example, a different test must be used if the researcher’s data consists of paired samples, such as in studies in which a parent is paired with his or her child. 

- 5) There are 2 variables, and both are measured as categories, usually at the nominal level. However, data may be ordinal data. Interval or ratio data that have been collapsed into ordinal categories may also be used. While Chi-square has no rule about limiting the number of cells (by limiting the number of categories for each variable), a very large number of cells (over 20) can make it difficult to meet assumption #6 below, and to interpret the meaning of the results. 

- 6) The value of the cell _expecteds_ should be 5 or more in at least 80% of the cells, and no cell should have an expected of less than one (3). This assumption is most likely to be met if the sample size equals at least the number of cells multiplied by 5. Essentially, this assumption specifies the number of cases (sample size) needed to use the χ<sup>2</sup> for any number of cells in that χ<sup>2</sup> . This requirement will be fully explained in the example of the calculation of the statistic in the case study example. 

### **Case study** 

To illustrate the calculation and interpretation of the χ<sup>2</sup> statistic, the following case example will be used: 

The owner of a laboratory wants to keep sick leave as low as possible by keeping employees healthy through disease prevention programs. Many employees have contracted pneumonia leading to productivity problems due to sick leave from the disease. There is a vaccine for pneumococcal pneumonia, and the owner believes that it is important to get as many employees vaccinated as possible. Due to a production problem at the company that produces the vaccine, there is only enough vaccine for half the employees. In eff ect, there are two groups; employees who received the vaccine and employees who did not receive the vaccine. The company sent a nurse to every employee who contracted pneumonia to provide home health care and to take a sputum sample for culture to determine the causative agent. They kept track of the number of employees who contracted pneumonia and which type of pneumonia each had. The data were organized as follows: 

- **Group 1:** Not provided with the vaccine (unvaccinated control group, N = 92) 

- **Group 2:** Provided with the vaccine (vaccinated experimental group, N = 92) 

In this case, the independent variable is vaccination status (vaccinated _versus_ unvaccinated). The dependent variable is health outcome with three levels: 

   - contracted pneumoccal pneumonia; 

- 

   - contracted another type of pneumonia; and 

- 

   - did not contract pneumonia. 

- 

The company wanted to know if providing the vaccine made a diff erence. To answer this question, they must choose a statistic that can test for diff erences when all the variables are nominal. The χ<sup>2</sup> statistic was used to test the question, “Was there a diff erence in incidence of pneumonia between the two groups?” At the end of the winter, Table 1 was constructed to illustrate the occurrence of pneumonia among the employees. 

###### **TABLE 1.** Results of the vaccination program. 

|**Health Outcome**|**Unvaccinated**|**Vaccinated**|
|---|---|---|
|Sick with pneumococcal<br>pneumonia|23|5|
|Sick with non-pneumococcal<br>pneumonia|8|10|
|No pneumonia|61|77|

### **Calculating Chi-square** 

With the data in table form, the researcher can proceed with calculating the χ<sup>2</sup> statistic to fi nd out 

if the vaccination program made any diff erence in the health outcomes of the employees. The formula for calculating a Chi-Square is: 

[Gambar: paper/images/The_Chi-square_test_of_independence/The_Chi-square_test_of_independence.pdf-0003-17.png]

<!-- Start of picture text -->
(O – E) 2<br>∑ χ 2   =<br>i-j E<br><!-- End of picture text -->

Where: 

O = Observed (the actual count of cases in each cell of the table) 

E = Expected value (calculated below) 

χ<sup>2</sup> = The cell Chi-square value 

∑ _χ_<sup>2</sup> _=_ Formula instruction to sum all the cell Chisquare values 

_χi-j_<sup>2=</sup><sup>_i-j_is the correct notation to represent all the</sup> cells, from the fi rst cell ( _i_ ) to the last cell ( _j_ ); in this case Cell 1 ( _i_ ) through Cell 6 ( _j_ ). 

The fi rst step in calculating a χ<sup>2</sup> is to calculate the sum of each row, and the sum of each column. These sums are called the “marginals” and there are row marginal values and column marginal values. The marginal values for the case study data are presented in Table 2. 

The second step is to calculate the _expected_ values for each cell. In the Chi-square statistic, the “expected” values represent an estimate of how the cases would be distributed if there were NO vaccine eff ect. Expected values must refl ect both the incidence of cases in each category and the unbiased distribution of cases if there is no vaccine effect. This means the statistic cannot just count the total N and divide by 6 for the expected number in each cell. That would not take account of the fact that more subjects stayed healthy regardless of 

**TABLE 2.** Calculation of marginals. 

|**Health Outcome**|**Not vaccinated**<br>**Col 1**|**Vaccinated**<br>**Col 2**|**Row marginals**<br>**(Row sum)**|
|---|---|---|---|
|Sick with pneumococcal pneumonia|23|5|**28**|
|Sick with non-pneumococcal pneumonia|8|10|**18**|
|Stayed healthy|61|77|**138**|
|**Column marginals (Sum of the column)**|**92**|**92**|**N = 184**|

whether they were vaccinated or not. Chi-Square expecteds are calculated as follows: 

[Gambar: paper/images/The_Chi-square_test_of_independence/The_Chi-square_test_of_independence.pdf-0004-03.png]

<!-- Start of picture text -->
MR  ×  MC<br>E =<br>n<br><!-- End of picture text -->

Where: 

E = represents the cell expected value, 

MR = represents the row marginal for that cell, 

MC = represents the column marginal for that cell, and 

_n_ = represents the total sample size. 

Specifi cally, for each cell, its row marginal is multiplied by its column marginal, and that product is divided by the sample size. For Cell 1, the math is as follows: (28 x 92)/184 = 13.92. Table 3 provides the results of this calculation for each cell. Once the expected values have been calculated, the cell χ<sup>2</sup> values are calculated with the following formula: 

[Gambar: paper/images/The_Chi-square_test_of_independence/The_Chi-square_test_of_independence.pdf-0004-10.png]

<!-- Start of picture text -->
(O – E) 2<br>χ 2   =<br>E<br><!-- End of picture text -->

The cell χ<sup>2</sup> for the fi rst cell in the case study data is calculated as follows: (23-13.93)<sup>2</sup> **/** 13.93 = 5.92. The cell χ<sup>2</sup> value for each cellis the value in parentheses in each of the cells in Table 3. 

Once the cell χ<sup>2</sup> values have been calculated, they are summed to obtain the χ<sup>2</sup> statistic for the table. In this case, the χ<sup>2</sup> is 12.35 (rounded). The Chisquare table requires the table’s degrees of freedom (df) in order to determine the signifi cance level of the statistic. The degrees of freedom for a χ<sup>2</sup> table are calculated with the formula: 

(Number of rows -1) x (Number of columns -1). 

For example, a 2 x 2 table has 1 df. (2-1) x (2-1) = 1. A 3 x 3 table has (3-1) x (3-1) = 4 df. A 4 x 5 table has 

(4-1) x (5-1) = 3 x 4 = 12 df. Assuming a χ<sup>2</sup> value of 12.35 with each of these diff erent df levels (1, 4, and 12), the signifi cance levels from a table of χ<sup>2</sup> values, the signifi cance levels are: df = 1, P < 0.001, df = 4, P < 0.025, and df = 12, P > 0.10. Note, as degrees of freedom increase, the P-level becomes less signifi cant, until the χ<sup>2</sup> value of 12.35 is no longer statistically signifi cant at the 0.05 level, because P was greater than 0.10. 

For the sample table with 3 rows and 2 columns, df = (3-1) x (2-1) = 2 x 1 = 2. A Chi-square table of signifi cances is available in many elementary statistics texts and on many Internet sites. Using a χ<sup>2</sup> table, the signifi cance of a Chi-square value of 12.35 with 2 df equals P < 0.005. This value may be rounded to P < 0.01 for convenience. The exact signifi - cance when the Chi-square is calculated through a statistical program is found to be P = 0.0011. 

As the P-value of the table is less than P < 0.05, the researcher rejects the null hypothesis and accepts the alternate hypothesis: “There is a diff erence in occurrence of pneumococcal pneumonia between the vaccinated and unvaccinated groups.” However, this result does not specify what that diff erence might be. To fully interpret the result, it is useful to look at the cell χ<sup>2</sup> values. 

### **Interpreting cell χ**<sup>**2**</sup> **values** 

It can be seen in Table 3 that the largest cell χ<sup>2</sup> value of 5.92 occurs in Cell 1. This is a result of the observed value being 23 while only 13.92 were expected. Therefore, this cell has a much larger number of observed cases than would be expected by chance. Cell 1 refl ects the number of unvaccinated employees who contracted pneumococcal pneumonia. This means that the number of unvaccinated people who contracted pneumococcal pneumonia was signifi cantly greater than expected. The second largest cell χ<sup>2</sup> value of 4.56 is locat- 

**Table 3.** Cell expected values and (cell Chi-square values). 

|**Health outcome**|**Not vaccinated**|**Vaccinated**|
|---|---|---|
|Sick with pneumococcal pneumonia|13.92 (5.92)|12.57 (4.56)|
|Sick with non-pneumococcal pneumonia|8.95 (0.10)|9.05 (0.10)|
|Stayed healthy|69.12 (0.95)|69.88 (0.73)|

ed in Cell 2. However, in this cell we discover that the number of observed cases was much lower than expected (Observed = 5, Expected = 12.57). This means that a signifi cantly lower number of vaccinated subjects contracted pneumococcal pneumonia than would be expected if the vaccine had no eff ect. No other cell has a cell χ<sup>2</sup> value greater than 0.99. 

A cell χ<sup>2</sup> value less than 1.0 should be interpreted as the number of observed cases being approximately equal to the number of expected cases, meaning there is no vaccination eff ect on any of the other cells. In the case study example, all other cells produced cell χ<sup>2</sup> values below 1.0. Therefore the company can conclude that there was no difference between the two groups for incidence of non-pneumococcal pneumonia. It can be seen that for both groups, the majority of employees stayed healthy. The meaningful result was that there were signifi cantly fewer cases of pneumococcal pneumonia among the vaccinated employees and signifi cantly more cases among the unvaccinated employees. As a result, the company should conclude that the vaccination program did reduce the incidence of pneumoccal pneumonia. 

Very few statistical programs provide tables of cell expecteds and cell χ<sup>2</sup> values as part of the default output. Some programs will produce those tables as an option, and that option should be used to examine the cell χ<sup>2</sup> values. If the program provides an option to print out only the cell χ<sup>2</sup> value (but not cell expecteds), the direction of the χ<sup>2</sup> value provides information. A positive cell χ<sup>2</sup> value means that the observed value is higher than the expected value, and a negative cell χ<sup>2</sup> value (e.g. -12.45) means the observed cases are less than the expected number of cases. When the program does not provide either option, all the researcher can conclude is this: The overall table provides evidence that the two groups are independent (signifi cantly diff erent because P < 0.05), or are not independent (P > 0.05). Most researchers inspect the table to estimate which cells are overrepresented with a large number of cases versus those which have a small number of cases. However, without access to cell expecteds or cell χ<sup>2</sup> values, the interpretation of the direction of the group diff erences is less precise. Given the ease of 

calculating the cell expecteds and χ<sup>2</sup> values, researchers may want to hand calculate those values to enhance interpretation. 

### **Chi-square and closely related tests** 

One might ask if, in this case, the Chi-square was the best or only test the researcher could have used. Nominal variables require the use of nonparametric tests, and there are three commonly used signifi cance tests that can be used for this type of nominal data. The fi rst and most commonly used is the Chi-square. The second is the Fisher’s exact test, which is a bit more precise than the Chisquare, but it is used only for 2 x 2 Tables (4). For example, if the only options in the case study were pneumonia _versus_ no pneumonia, the table would have 2 rows and 2 columns and the correct test would be the Fisher’s exact. The case study example requires a 2 x 3 table and thus the data are not suitable for the Fisher’s exact test. 

The third test is the maximum likelihood ratio Chisquare test which is most often used when the data set is too small to meet the sample size assumption of the Chi-square test. As exhibited by the table of expected values for the case study, the cell expected requirements of the Chi-square were met by the data in the example. Specifi cally, there are 6 cells in the table. To meet the requirement that 80% of the cells have expected values of 5 or more, this table must have 6 x 0.8 = 4.8 rounded to 5. This table meets the requirement that at least 5 of the 6 cells must have cell expected of 5 or more, and so there is no need to use the maximum likelihood ratio chi-square. Suppose the sample size were much smaller. Suppose the sample size was smaller and the table had the data in Table 4. 

**TABLE 4.** Example of a table that violates cell expected values. 

|**Health outcome**|**Not Vaccinated**|**Vaccinated**|
|---|---|---|
|Pneumococcal Pneumonia|4 (2.22)/1.42|0 (1.75)/1.78|
|Non-pneumococcal<br>Pneumonia|2 (1.67)/0.07|1 (1.33)/0.08|
|Stayed healthy|14 (16.11)/0.28|15 (12.89)/0.35|

Sample raw data presented fi rst, sample expected values in parentheses, and cell follow the slash. 

Although the total sample size of 39 exceeds the value of 5 cases x 6 cells = 30, the very low distribution of cases in 4 of the cells is of concern. When the cell expecteds are calculated, it can be seen that 4 of the 6 cells have expecteds below 5, and thus this table violates the χ<sup>2</sup> test assumption. This table should be tested with a maximum likelihood ratio Chi-square test. 

When researchers use the Chi-square test in violation of one or more assumptions, the result may or may not be reliable. In this author’s experience of having output from both the appropriate and inappropriate tests on the same data, one of three outcomes are possible: 

First, the appropriate and the inappropriate test may give the same results. 

Second, the appropriate test may produce a significant result while the inappropriate test provides a result that is not statistically signifi cant, which is a Type II error. 

Third, the appropriate test may provide a non-signifi cant result while the inappropriate test may provide a signifi cant result, which is a Type I error. 

### **Strength test for the Chi-square** 

The researcher’s work is not quite done yet. Finding a signifi cant diff erence merely means that the diff erences between the vaccinated and unvaccinated groups have less than 1.1 in a thousand chances of being in error (P = 0.0011). That is, there are 1.1 in one thousand chances that there really is no diff erence between the two groups for contracting pneumococcal pneumonia, and that the researcher made a Type I error. That is a suffi  ciently remote probability of error that in this case, the company can be confi dent that the vaccination made a diff erence. While useful, this is not complete information. It is necessary to know the strength of the association as well as the signifi - cance. 

Statistical signifi cance does not necessarily imply clinical importance. Clinical signifi cance is usually a function of how much improvement is produced by the treatment. For example, if there was a sig- 

nifi cant diff erence, but the vaccine only reduced pneumonias by two cases, it might not be worth the company’s money to vaccinate 184 people (at a cost of $20 per person) to eliminate only two cases. In this case study, the vaccinated group experienced only 5 cases out of 92 employees (a rate of 5%) while the unvaccinated group experienced 23 cases out of 92 employees (a rate of 25%). While it is always a matter of judgment as to whether the results are worth the investment, many employers would view 25% of their workforce becoming ill with a preventable infectious illness as an undesirable outcome. There is, however, a more standardized strength test for the Chi-Square. 

Statistical strength tests are correlation measures. For the Chi-square, the most commonly used strength test is the Cramer’s V test. It is easily calculated with the following formula: 

[Gambar: paper/images/The_Chi-square_test_of_independence/The_Chi-square_test_of_independence.pdf-0006-12.png]

<!-- Start of picture text -->
χ 2 /n χ 2<br>=<br>(κ – 1) n(κ – 1)<br><!-- End of picture text -->

Where _n_ is the number of rows or number of columns, whichever is less. For the example, the V is 0.259 or rounded, 0.26 as calculated below. 

[Gambar: paper/images/The_Chi-square_test_of_independence/The_Chi-square_test_of_independence.pdf-0006-14.png]

<!-- Start of picture text -->
12.35 12.35<br>= =         .06712 = .259<br>184 (2 – 1) 184<br><!-- End of picture text -->

The Cramer’s V is a form of a correlation and is interpreted exactly the same. For any correlation, a value of 0.26 is a weak correlation. It should be noted that a relatively weak correlation is all that can be expected when a phenomena is only partially dependent on the independent variable. 

In the case study, fi ve vaccinated people did contract pneumococcal pneumonia, but vaccinated or not, the majority of employees remained healthy. Clearly, most employees will not get pneumonia. This fact alone makes it diffi  cult to obtain a moderate or high correlation coeffi  cient. The amount of change the treatment (vaccine) can produce is limited by the relatively low rate of disease in the population of employees. While the correlation value is low, it is statistically signifi cant, and the clinical importance of reducing a rate of 25% incidence to 5% incidence of the disease 

would appear to be clinically worthwhile. These are the factors the researcher should take into account when interpreting this statistical result. 

### **Summary and conclusions** 

The Chi-square is a valuable analysis tool that provides considerable information about the nature of research data. It is a powerful statistic that enables researchers to test hypotheses about variables measured at the nominal level. As with all inferential statistics, the results are most reliable when the data are collected from randomly selected subjects, and when sample sizes are suffi  ciently large that they produce appropriate statistical power. The Chi-square is also an excellent tool to use when violations of assumptions of equal variances and homoscedascity are violated and parametric statistics such as the t-test and ANOVA cannot provide reliable results. As the Chi-Square and its strength test, the Cramer’s V are both simple to compute, it is an especially convenient tool for re- 

searchers in the fi eld where statistical programs may not be easily accessed. However, most statistical programs provide not only the Chi-square and Cramer’s V, but also a variety of other non-parametric tools for both signifi cance and strength testing. 

#### **Potential confl ict of interest** 

None declared.
