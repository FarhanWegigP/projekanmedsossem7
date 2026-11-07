---
sumber: paper/Sentiment Analysis of Tweets Before the 2024 Elections in Indonesia Using BERT Language Models.pdf
doi: 10.26555/jiteki.v9i3.26490
---

# Sentiment Analysis of Tweets Before the 2024 Elections in Indonesia Using IndoBERT Language Models 

Lenggo Geni<sup>1,2</sup> , Evi Yulianti<sup>1</sup> ,  Dana Indra Sensuse<sup>1</sup> 

1 Faculty of Computer Science, Universitas Indonesia, Depok, Indonesia 

2 Ministry of Health, Republic of Indonesia 

## **ARTICLE INFO** 

## **ABSTRACT** 

**Article history:** Received June 18, 2023 Revised August 03, 2023 Published August 08, 2023 **Keywords:** Sentiment analysis; Twitter; Indonesian Election; Transformers; IndoBERT 

General election is one of the crucial moments for a democratic country, e.g., Indonesia. Good election preparation can increase people's participation in the general election. In this study, we conduct a sentiment analysis of Indonesian public opinion on the upcoming 2024 election using Twitter data and IndoBERT model. This study is aimed at helping the government and related institutions to understand public perception. Therefore, they could obtain valuable insights to better prepare for elections, including evaluating the election policies, developing campaign strategies, increasing voter engagement, addressing issues and conflicts, and increasing transparency and public trust. The main contribution of this study is threefold: (i) the application of state-of-the-art transformer-based model IndoBERT for sentiment analysis on political domain; (ii) the empirical evaluation of IndoBERT model against machine learning and lexicon-based models; and (iii) the new dataset creation for sentiment analysis in political domain. Our Twitter data shows that Indonesian public mostly reacts neutrally (83.7%) towards the upcoming 2024 election. Then, the experimental results demonstrate that IndoBERT large-p1 is the best-performing model that achieves an accuracy of 83.5%. It improves our baseline systems by 48.5% and 46.49% for TextBlob, 2.5% and 14.49% for Multinomial Naïve Bayes, and 3.5% and 13.49% for Support Vector Machine in terms of accuracy and F-1 score, respectively. 

This work is licensed under a Creative Commons Attribution-Share Alike 4.0 

[Gambar: paper/images/Sentiment_Analysis_of_Tweets_Before_the_2024_Elections_in_Indonesia_Using_BERT_Language_Models/Sentiment_Analysis_of_Tweets_Before_the_2024_Elections_in_Indonesia_Using_BERT_Language_Models.pdf-0001-11.png]

**Corresponding Author** : 

Lenggo Geni, Faculty of Computer Science, Universitas Indonesia, Depok, Indonesia Email: lenggo.geni11@ui.ac.id 

## **1. INTRODUCTION** 

The 2024 elections in Indonesia are scheduled to be held simultaneously on February 14, 2024. Candidates for president, vice president, as well as representatives for the DPR ( _Dewan Perwakilan Rakyat_ or Regional Representatives Council), DPD ( _Dewan Perwakilan Daerah_ or House of Representatives), and DPRD ( _Dewan Perwakilan Rakyat Daerah_ or Legislatives Council), in the province and regency levels, will be chosen by the Indonesian people. It is crucial for government to comprehend how general public think of the preparations for Indonesia's upcoming elections in 2024. This comprehension allows the election administrators and some related political parties, such as KPU ( _Komisi Pemilihan Umum_ or the General Elections Commission), BAWASLU ( _Badan Pengawas Pemilihan Umum_ or the Election Supervisory Body), and DKPP _(Dewan Kehormatan Penyelenggara Pemilu_ or the Election Dispute Resolution Body), to understand voter preferences, detect new issues, increase transparency, and enhance public participation and communication. In general, this information can help the interested political parties to make better plans and strategies for more successful elections in 2024, such as by making better socialization to the public to improve people’s sentiments that may results in increasing voter participation. 

Sentiment analysis is a Natural Language Processing (NLP) task that analyzes and extracts the sentiments expressed by authors to identify feelings, perspectives, and emotions to classify them as positive, neutral, or 

negative [1], [2]. Sentiment analysis is beneficial to learn public comments or opinions [3]. More specifically for political research, sentiment analysis is useful for understanding public opinion and attitudes around political figures, policies, parties, or events. For example, government can gain better insight about voting awareness, candidate electability, and other emerging political issues. With regards to the upcoming Indonesia’s 2024 elections, sentiment analysis can be performed to discover how public perceives the elections. Twitter social media platform has become a target for digging up big data about sentiments of the general elections. In Indonesia, it becomes more potential to exploit Twitter data because this country has a lot of Twitter users. According to the Search Logistics data [4], the number of Twitter users from Indonesia reached 18.45 million. Indonesia ranks 5<sup>th</sup> in the highest number of Twitter users in the world, following the United States, Japan, India, and Brazil. Twitter has become a powerful channel for expressing people’s opinions. Therefore, it is potential to exploit Twitter data to explore people’s sentiments and opinions about various topics, including politic. 

BERT (Bidirectional Encoder Representations from Transformers) [5] is a language model proposed in 2018 by Devlin _et al._ that is built upon transformer models. BERT is a contextual language model that performs superior in many NLP tasks. It employes bi-directional learning, which learns the context from left to right and from right-to-left. Therefore, it can better capture the context of text, which enables it to generate more accurate text representation. BERT has been used in some current researches on various tasks [6], [7], including sentiment analysis [5]-[11]. IndoBERT is a pre-trained BERT for the Indonesian language that uses a large size of Indonesian corpus consisting of four billion words in the pre-training process [12], but another research also pre-trained IndoBERT using a smaller corpus [13]. 

This study investigates Indonesian public opinion on the upcoming 2024 election using Twitter data and IndoBERT model. This study is aimed at helping the government and related institutions to understand public perception. Therefore they could obtain valuable insights to better prepare for elections, including evaluating policy, developing campaign strategies, increasing voter engagement, addressing issues and conflicts, and increasing transparency and public trust **.** Because IndoBERT can capture the semantic of text better (as the result of bi-directional learning), then we hypothesize that the IndoBERT model may better recognize the difference between positive, negative, or neutral views on the Indonesian tweets data compared with the traditional sentiment analysis models, such as machine learning and lexicon-based models. 

Some previous studies in other countries have conducted sentiment analysis on election-related issues through social media using various methods. Rita _et al._ [14] analyzed tweets during an electoral period of the general elections of the United Kingdom in 2019 using machine learning (Naïve Bayes, Support Vector Machine, Decision Tree) and deep learning. Chaudhry _et al._ [15] analyzed public sentiment in Twitter before, during, and after the 2020 United States Presidential election towards the presidential candidates (Biden and Trump) using Naïve Bayes machine learning algorithm and TF-IDF features. Yavari _et al._ [16] also analyzed public sentiment in the 2020 United States Presidential election, but they utilized aging estimation method using the proportion of positive messages rate to negative messages rate. Macrohon _et al._ [17] performed sentiment analysis on the 2022 Philippine presidential election using Multinomial Naïve Bayes. Schmidt _et al._ [18] analyzed the sentiments of political parties in Germany during the 2021 election year using a transformerbased model, BERT. Our work is different to the works in [14]-[17] in which we analyze public sentiments election-related issues using Indonesian twitter data and BERT-based model. Similar to Schmidt _et al._ [18], we also used transformer-based model BERT, but our model is pretrained on Indonesian large corpus, i.e., IndoBERT, while Schmidt _et al._ used German BERT model. 

Some previous studies have also analyzed sentiment related to election in Indonesia. Budiharto _et al._ [19], Habibi _et al._ [20], and Buntoro _et al._ [21] investigated the general elections of Indonesia in 2019. Budiharto _et al._ [19] simply used TextBlob; Habibi _et al._ [20] used Naïve Bayes; and Buntoro _et al._ [21] utilized both Naïve Bayes and SVM classifiers for predicting the sentiments in Tweet data. In general, they still used common lexicon-based and machine learning-based methods. In contrast to them, in this work we examine public sentiments before the Indonesia’s elections in 2024 using state-of-the-art transformed-based model IndoBERT. A recent work by Mandhasiya _et al._ [22] has predicted the voices of Indonesian public in the 2024 Indonesia’s presidential election using IndoBERT model. However, they used YouTube conversation data instead of Twitter data. This distinguish between our work and their work. To the best of our knowledge, none of the previous work on sentiment analysis has investigated the sentiment analysis on the 2024 Indonesian presidential election using Twitter data and IndoBERT model. 

The contribution of this study is as follows: (i) We performed sentiment analysis on public perception about the upcoming Indonesia’s 2024 election using a state-of-the-art transformer-based model that was pretrained on Indonesian corpus, i.e., IndoBERT; (ii) We performed empirical evaluation on the effectiveness of the transformer-based model against machine learning and lexicon-based models; (iii) We built a dataset of sentiment analysis on the Indonesia’s 2024 election consisting of approximately 1K tweets by performing 

manual human annotation. This research can enrich knowledge about the application of the state-of-the-art IndoBERT language model in sentiment analysis on political domain. 

This paper is organized as follows. Section 2 explains our research methodology, including the dataset collection and processing and our sentiment analysis method. Furthermore, this section also presents our experiment. Section 3 presents the results and discussion. Section 4 concludes this study and highlights some potential avenues for future work. 

## **2. METHODS** 

The research flowchart, which includes four IndoBERT models and three baseline models is shown in Fig. 1. This study begins with the data collection process on Twitter. Then, we implement the IndoBERT-based models by fine-tuning the pre-trained IndoBERT [12]. The effectiveness of the resulting models are then compared againsts machine learning models, i.e., Multinomial Naïve Bayes, and SVM (Support Vector Machine) methods, and a lexicon-based model (TextBlob). We examine the performance of our models in analyzing public sentiments towards the Indonesia's 2024 election preparations. The details of each step in our research methodology are explained in the following subsections. 

[Gambar: paper/images/Sentiment_Analysis_of_Tweets_Before_the_2024_Elections_in_Indonesia_Using_BERT_Language_Models/Sentiment_Analysis_of_Tweets_Before_the_2024_Elections_in_Indonesia_Using_BERT_Language_Models.pdf-0003-07.png]

**Fig. 1.** Research Flowchart 

## **2.1. Data Collection** 

We collected 1,000 tweets from Twitter containing keywords related to the 2024 elections in Indonesia, which will be held in February 2024. The data crawling process used Tweepy, a Python-based tool to retrieve data from Twitter [23]. The query " _pemilu_ " (“general election _”_ ) was used to retrieve the related tweets. We retrieved tweets posted using the Indonesian language since the beginning of January until the end of March 2023, and the retweets were excluded from the results. 

## **2.2. Data Labeling** 

In this process, we perform human annotation to label the tweets with the sentiment labels. We asked two annotators, who are college students, to give label to the tweets. The 1000 tweets were split for two annotators, and there was an overlap of 100 tweets to be labeled by both annotators. These overlapping tweets are needed 

to compute the agreement between two annotators. To sum up, each annotator was asked to annotate 600 tweets, with 100 of them were annotated by both annotators. 

Data labeling is done based on our annotation guidelines to ensure the quality of the annotation results. We followed guidelines by Mozetič _et al._ [24] for instructing the annotators to label each tweet as positive, neutral, or negative. The annotation guideline is important to guide the annotation process so that the annotators can have similar perspectives on the charactersitics of postitive, negative, and neutral sentiments in our Twitter data. Therefore, it can reduce the subjectivity issue in the annotation process because the annotation is performed according to the given guidelines. 

Based on the agreement evaluation on the overlapped annotation on 100 tweets, we obtain the Kappa score of 0.8668, which indicates a strong agreement between annotators [25]. It confirms that the annotation results between the two annotators are mostly consistent and show they have similar perspectives about the definitions of positive, negative, and neutral. It may also indicate that they have complied with the annotation criteria specified in the guidelines. The example of data labeling is shown in Table 1. 

**<u>Table 1.</u>** <u>Example of Data Labelling Results</u> 

|**Tweets**|**Annotation**|
|---|---|
|_MARI WUJUDKAN PEMILU 2024 YANG BERSIH DAN ADIL_<br>(LET'S MAKE TRUTHFUL AND FAIR 2024 ELECTIONS)|positive|
|_Parpol-parpol berlomba menguatkan narasi politik untuk menguatkan elektabilitas menjelang pemilu._<br>_Parpol mana yang lebih unggul memainkan narasi politiknya saat ini?_|tl|
|(Political parties are competing to strengthen political narratives to strengthen electability ahead of<br>elections. Which political party is superior in playing its current political narrative?)|neura|
|_PERCAYA atau Tidak, Polemik Pemilu Proporsional Tertutup Hanyalah Pesanan_(BELIEVE it or Not,<br>Closed Proportional Election Polemics Are Just Orders)|negative|

Based on Table 1, the tweet _"MARI WUJUDKAN PEMILU 2024 YANG BERSIH DAN ADIL"_ (LET'S MAKE TRUTHFUL AND FAIR 2024 ELECTIONS) is labelled as positive sentiment. This sentence contains positive support, solicitation, or appeals for the 2024 Election activities. This sentence focuses on a positive hope to have fair elections. Next, in the tweet _“Parpol-parpol berlomba menguatkan narasi politik untuk menguatkan elektabilitas menjelang pemilu. Parpol mana yang lebih unggul memainkan narasi politiknya saat ini?”_ (Political parties are competing to strengthen political narratives to strengthen electability ahead of elections. Which political party is superior in playing its current political narrative?) is given a neutral annotation. This sentence focuses on certain objects, people or parties. There are no positive or negative calls for implementing the 2024 elections. Furthermore, the tweet _"PERCAYA atau Tidak, Polemik Pemilu Proportional Tertutup Hanyalah Pesanan"_ (BELIEVE it or Not, Closed Proportional Election Polemics Are Just Orders) is given a negative annotation. This sentence indicates having negative sentiments or criticism of certain situations, such as manipulation or orders for closed proportional election polemics. In addition, the tweet also implicitly contains negative connotations related to the 2024 election. 

## **2.3. Data Preprocessing** 

Data preprocessing is carried out before tweets are analyzed. Data preprocessing combines several procedures to clean and turn raw data into an understandable format [26]. The preprocessing in this study includes case folding, data cleaning, and tokenization. Case folding is generally used in text processing and natural language processing to refer to the standard process of converting letters in text into a uniform form [27], such as changing letters to lowercase or uppercase. This study uses case folding to lowercase all letters in the dataset to make generalizations, so that similar words written in uppercase or lowercase letters will be considered the same. 

Data cleaning is an important step to reduce the noisy tweets in the dataset. Our data cleaning process includes removing duplicate data, links, usernames (@usernames), hashtags (#), numbers, symbols, extra spaces, and punctuation [28], [29]. This study uses regular expressions to perform data cleaning. Tokenization is a technique used to separate each tweet into words, punctuation, and other meaningful expressions according to the rules of the language being utilized [29]. In our case, tokens are in the word levels. The dataset was divided into three splits (training, validation, and testing data) using 60%: 20%: 20% proportion as in [30]. The statistics of our dataset is shown in Table 2. 

Based on Table 2, most of the sentiments towards the Indonesia’s 2024 election in our Twitter dataset are neutral (83.7%). Positive tweets contain likes, support, and invitations for the upcoming elections for individuals or political parties. In contrast, negative tweets contain dislike or unsupportive comments which may discredit individuals or political party candidates. Additionally, many tweets contain critics to the current 

government, which are not explicitly related to Indonesia's upcoming 2024 elections. For this kind of tweets, they belong to neutral, following the annotation guideline. Our dataset of Indonesian general elections 2024 (ige2024) has been made available for research purposes at https://github.com/ir-nlp-csui/ige2024. 

**<u>Table 2.</u>** <u>The Statistics of Our Dataset</u> 

|**Sentiment**|**Data Training**<br>**Data**|**Validation**|**Data Testing**|**Total**|
|---|---|---|---|---|
|Positive|39|21|21|81|
|Negative|46|16|20|82|
|Neutral|515|163|159|837|
|Total|600|200|200|1000|

## **2.4. IndoBERT model** 

The aim of using IndoBERT as our sentiment analysis method is to produce accurate and linguistically rich representations of Indonesian text. IndoBERT is a BERT-based model that was pretrained using a large Indonesian corpus (Indo4B corpus) [12]. Therefore, the architecture of IndoBERT is the same as BERT, which consist of a stack of Transformer encoders. IndoBERT has two variants of architectures: IndoBERT-base and IndoBERT-large. Both vary in the number of layers of transformer, attention heads, and parameters. IndoBERT-base has 12 layers of transformers, 12 attention heads, and 110 million parameters. Whereas IndoBERT-large has 24 layers of transformers, 16 attention heads, and 340 million parameters [5]. Compared to the IndoBERT-base, IndoBERT-large commonly provides higher precision [5], since it can better capture the semantics of text as a results of utilizing a higher number of neural network parameters. However, training data with IndoBERT-large usually takes longer than IndoBERT-base [5]. The basic architectures of both IndoBERT types are shown in Fig. 2. 

[Gambar: paper/images/Sentiment_Analysis_of_Tweets_Before_the_2024_Elections_in_Indonesia_Using_BERT_Language_Models/Sentiment_Analysis_of_Tweets_Before_the_2024_Elections_in_Indonesia_Using_BERT_Language_Models.pdf-0005-08.png]

**Fig. 2.** IndoBERT Architecture [31] 

In general, a BERT model (including IndoBERT) is trained using MLM (Masked Language Model) and NSP (Next Sentence Prediction) tasks to accurately capture the text representation in bidirectional way [13]. After the IndoBERT model is pretrained, it can be fine-tuned using our specific dataset by adding an output layer that is specific to our task.  In the fine-tuning process, the weights that has been learned during pretraining will be updated based on the input and output in our specific dataset. Therefore, the resulting model is more accurate to perform our specific task. Similar to this basic concept of the use of BERT-based model, we perform fine-tuning of the IndoBERT models using our Twitter dataset to update the weight values learned during pretraining process. We experimented with some versions of IndoBERT, including IndoBERT base-p1 (indobenchmark/indobert-base-p1), IndoBERT base-p2 (indobenchmark/indobert-base-p2), IndoBERT largep1 (indobenchmark/indobert-large-p1), and IndoBERT large-p2 (indobenchmark/indobert-large-p2). The phase 1 model uses training data with a maximum sequence length of 128, while the phase 2 model uses a maximum sequence length of 384. In addition, they also differ in the hyperparameters applied during the pretraining process: number of epoch and batch sizes. 

## **3. EXPERIMENT** 

## **3.1. Experiment Setting** 

Hyperparameters are parameters that need to be established prior to forming of a neural network, such as batch size, learning rate, and dropout rate [29]. The hyperparameter configuration will significantly affect how 

well a deep learning model performs [32]. Hyperparameters must be set before the pretraining and finetuning processes. To perform fine-tuning the IndoBERT models, we uses 8 batch sizes and 3 epochs. Batch size is the total sample data used for a backward and forward pass, whereas epoch is the amount of times training is done using training data. It means that the model will process 8 data samples in one iteration and will see the entire training dataset 3 times during the training process. 

## **3.2. Baseline Methods** 

We employ two machine learning models and one lexicon-based model as our baseline systems. The purpose of the baselines is to evaluate the effectiveness of IndoBERT models to solve our task. 

- **TextBlob Classifier** 

TextBlob is a well-known lexicon-based model for sentiment analysis [33]. The data scientists prefer using TextBlob library since it is faster and more compact [34]. TextBlob offers some functionalities, such as finding polarity and subjectivity of text [35]. Textblob has a database that allows the text to be compared with it to obtain the polarity and subjectivity scores. The value of subjectivity indicates the level of facts or opinions in the data. The subjectivity value ranges between 0 and 1, with the higher value indicates that the text contains more opinion, while the lower value indicates that the text contains more fact [36]. A few previous work have utilized TextBlob to perform sentiment analysis [19]. 

- **Naïve Bayes Classifier** 

The Naïve Bayes classifier classifies data as having a positive or negative sentiment using the concept of probability at the token level. The entire dataset is split into sentences, followed by individual tokens. Then the polarity of the tokens determines the overall attitude of the sentence and categorizes it as a positive, negative, or neutral statement [37]. Multinomial Naïve Bayes expands the use of the Naïve Bayes algorithm. It is a frequency-based model presented for text classification in which word counts represent data and implements Naïve Bayes for data distributed multinomially. Multinomial Naïve Bayes uses probabilistic measures and presupposes the independence of the variables. It is characterized by the fact that the appearance of one feature does not alter the likelihood of the occurrence of the other feature that falls under that category [38]. Naïve Bayes has been shown to be effective in some previous works on sentiment analysis [20], [39], [40]. We employ CountVectorizer to extract TF (Term Frequency) features for each token in the tweets. 

- **Support Vector Machine Classifier** 

The Support Vector Machine (SVM) classifier is a novel machine learning technique from the most effective implementation of statistical learning theory [37]. SVM has been shown to be effective in some previous works on sentiment analysis [21], [41], [42], [43]. We employ CountVectorizer to extract TF (Term Frequency) features for each token in the tweets. 

## **3.3. Evaluation** 

After obtaining the classification results, we must evaluate the effectiveness of the models. Two evaluation metrics employed in this study are accuracy and F-1 measures [44]. In order to compute these metrics, we first need to compute True Positive (TP), False Positive FP), True Negative (TN), and False Negative (FN) values [11]. TP means the number of data that is correctly classified as positive, FP is the number of data that is incorrectly classified as positive, TN means the number of correct data that is classified as negative, and FN implies the number of data that is incorrectly classified as negative. 

Accuracy is an evaluation metric that measures the extent to which a classification model can correctly predict all cases in a dataset. The ratio of accurate predictions to all other predictions is known as accuracy. Accuracy shows how well the model can make correct predictions overall. In (1) describes the formula to compute accuracy scores [44]. 

[Gambar: paper/images/Sentiment_Analysis_of_Tweets_Before_the_2024_Elections_in_Indonesia_Using_BERT_Language_Models/Sentiment_Analysis_of_Tweets_Before_the_2024_Elections_in_Indonesia_Using_BERT_Language_Models.pdf-0006-15.png]

<!-- Start of picture text -->
TP + TN<br>Accuracy = (1)<br>TP + TN + FP + FN<br><!-- End of picture text -->

Meanwhile, F1 score is an evaluation metric that combines precision and recall, providing a more holistic picture of the performance of a detection or classification model. This metric is useful when the balance between Precision and Recall is critical. Precision and Recall are two evaluation metrics used in measuring the performance of classification models. These two metrics are often used to evaluate machine learning models, especially when dealing with class imbalance problems [45]. Precision measures the degree to which the model provides relevant or true positive results. Precision is the ratio between the number of true positives (predictions that are true positives) and the total number of positive predictions, including true positives and false positives. Recall measures the extent to which the model can find or retrieve all existing positive cases. Recall is calculated as the ratio between true positives and the total number of positive cases in the dataset. 

Equations (2), (3), and (4) respectively describes the formulas to compute Precision, Recall, and F-1 measures [44]. 

[Gambar: paper/images/Sentiment_Analysis_of_Tweets_Before_the_2024_Elections_in_Indonesia_Using_BERT_Language_Models/Sentiment_Analysis_of_Tweets_Before_the_2024_Elections_in_Indonesia_Using_BERT_Language_Models.pdf-0007-04.png]

<!-- Start of picture text -->
TP<br>Precision = (2)<br>TP + FP<br><!-- End of picture text -->

[Gambar: paper/images/Sentiment_Analysis_of_Tweets_Before_the_2024_Elections_in_Indonesia_Using_BERT_Language_Models/Sentiment_Analysis_of_Tweets_Before_the_2024_Elections_in_Indonesia_Using_BERT_Language_Models.pdf-0007-05.png]

<!-- Start of picture text -->
TP<br>Recall = (3)<br>TP + FN<br><!-- End of picture text -->

[Gambar: paper/images/Sentiment_Analysis_of_Tweets_Before_the_2024_Elections_in_Indonesia_Using_BERT_Language_Models/Sentiment_Analysis_of_Tweets_Before_the_2024_Elections_in_Indonesia_Using_BERT_Language_Models.pdf-0007-06.png]

<!-- Start of picture text -->
Fscore = 2 ∗  Precision ∗ Recall (4)<br>Precision + Recall<br><!-- End of picture text -->

## **4. RESULTS AND DISCUSSION** 

## **4.1. Performance of the classification models** 

Our study compares four IndoBERT models, including IndoBERT base-p1, IndoBERT base-p2, IndoBERT large-p1, and IndoBERT large-p2, to lexicon-based model and machine learning algorithms (SVM and Multinomial Naïve Bayes). Based on some of previous studies, these lexicon-based and machine-learning baselines have been shown to achieve good accuracy [19], [20], [39], [40], [21], [41], [42], [43]. Table 3 shows the result of models performance. 

**<u>Table 3.</u>** <u>The result of models performance</u> 

|**Model**|**Accuracy**|**F1-Score**|
|---|---|---|
|TextBlob[19]|0.3500|0.4200|
|Multinomial Naïve Bayes[20],[39],[40]|0.8100|0.7400|
|SVM[21],[41],[42],[43]|0.8000|0.7500|
|base-p1|0.8150|0.8843|
|IndBERT<br>base-p2|0.8200|0.8642|
|o<br>large-p1|0.8350|0.8849|
|large-p2|0.8200|0.8796|

As shown in Table 3, our proposed method improves the performance of all baseline methods that have been shown to perform well in previous studies. IndoBERT large-p1 model has the highest accuracy (83.5%) in predicting public sentiments on the upcoming 2024 election in Indonesia. It outperforms the machine learning baselines by up to 14.49%, and the lexicon-based model by up to 46.49%, in terms of F-1 score. This result shows that IndoBERT large-p1 model is more effective than machine learning and lexicon-based models. The 2<sup>nd</sup> top performing models are IndoBERT large-p2 and IndoBERT base-p2 models that gains F-1 score of 82%. The effectiveness of IndoBERT is caused by the more accurate text representation generated by IndoBERT, which makes it better to distinguish the characteristics of text with positive, negative, and neutral sentiments. Further analysis is presented later in section 4.2 (qualitative analysis). 

Fig. 3 shows the the confusion matrix of the best performing model in our experiment, i.e., IndoBERT large-p1 model. The confusion matrix provides information about the extent to which the model can classify data correctly and the number of misclassifications resulted by the model. It appears from the figure that IndoBERT large-p1 model can correctly predict the sentiments for 159 tweets out of 200 tweets in our dataset. The misclassification cases are incorrectly predicting the neutral tweets as negative (18 cases) or positive (15 cases). 

[Gambar: paper/images/Sentiment_Analysis_of_Tweets_Before_the_2024_Elections_in_Indonesia_Using_BERT_Language_Models/Sentiment_Analysis_of_Tweets_Before_the_2024_Elections_in_Indonesia_Using_BERT_Language_Models.pdf-0007-14.png]

**Fig. 3.** Confusion matrix of IndoBERT large-p1 model 

Sentiment Analysis of Tweets Before the 2024 Elections in Indonesia Using IndoBERT Language Model (Lenggo Geni) 

The misclassification cases may be caused by the imbalance in dataset. As we can see from Table 2, more than 80% tweets in our dataset have neutral sentiments. This makes the model still needs more knowledge to be able to better understand the characteristics of positive and negative tweets. 

## **4.2. Qualitative Analysis** 

We analyze a few results of sentiment labels outputted by all models employed in our experiment. Table 4 shows an example of tweet that takes advantage of the use of IndoBERT-large as the classification model. The ground truh label for this tweet is negative, because the text in this tweet expresses a movement to torment the people to make it easier to buy people’s voices with money in the elections. This statement reflects unethical and manipulative actions in the context of elections. Therefore, the sentiment in the text leans towards negativity. All baseline models could not predict correctly the sentiments of this tweet by predicting neutral sentiments as the results. It is because these models do not have enough context to recognize the negative sentiments contained in the text. In contrast to them, IndoBERT-large can outerform all the baseline models by correctly predicting the sentiment of this tweet as negative. We can see that there is a strength of the IndoBERT large-p1 model in predicting sentiment compared to all other baselines in this study, such as TextBlob, Naïve Bayes, and SVM. 

**<u>Table 4.</u>** <u>The example of Tweet demonstrating the advantages of IndoBERT classification predicition</u> 

|**Tweet data (1)**|**actual**|**base-**<br>**p1**|**large-**<br>**p1**|**TextBlob**|**Naïve**<br>**Bayes**|**SVM**|
|---|---|---|---|---|---|---|
|_@HelmiFelis_ gerakan menyengsarakan rakyat agar_|||||||
|_jelang pemilu lebih mudah dibeli suaranya dgn duit_<br>_gitu loh_|neg|neut|Neg|neut|neut|neut|
|(the movement to torment the people so that ahead of|||||||
|the election,it is easier to buytheir voices with money)|||||||

For further semantic analysis, the word clouds of frequent words in the neutral tweets are generated after stopwords removal. Fig. 4 illustrates the results. Recall that 83.7% tweets in our dataset belongs to neutral tweets, therefore, from the figure we can obtain a better insight on what Indonesian public mostly discusses about the upcoming elections on social media Twitter. The 10 most frequent words appearing in the neutral tweets are: _partai_ (party), _capres_ (president candidate), _jelang_ (ahead of the election), _politik_ (politic), _presiden_ (presidents), _prabowo, subianto_ (Prabowo Subianto is the name of a political figure who may be running for president in the upcoming election), _dekade_ (decade), _sistem_ (system), and _agusyudhoyono_ (Agus Yudhoyono is the name of a political figure who may be running for president in the upcoming election). We can see that most of these words are common or not dominant words. In other words, they are neutral words about elections. This is actually consistent with the sentiments of tweets from which the word clouds are generated, i.e., neutral sentiments. However, the word clouds also displayed a few specific or dominant words denoting some political figures (such as Prabowo Subianto, Agus Yudhoyono, Anies, and Jokowi) and some political parties (such as PKS and PDIP, PAN, and Gerindra). This implies that these political figures as well as political parties are those that attract public attention for the  Indonesia’s 2024 elections, therefore they are mostly discussed in our Twitter data. Note that Prabowo Subianto, Agus Yudhoyono, and Anies Baswedan are political figures who are known to be running for president or vice president in the upcoming elections. 

[Gambar: paper/images/Sentiment_Analysis_of_Tweets_Before_the_2024_Elections_in_Indonesia_Using_BERT_Language_Models/Sentiment_Analysis_of_Tweets_Before_the_2024_Elections_in_Indonesia_Using_BERT_Language_Models.pdf-0008-09.png]

**Fig. 4.** Word Cloud for Neutral Sentiment 

We also looked at word clouds for the positive and negative sentiment classes. For positive tweets, there are only a few dominant words, for example, words "ahy" or "agus yudhoyono" which reflects that this political figure is perceived positively by public for the upcoming 2024 election. Other words are common words, such as _"pemilu jujur"_ (honest election), _"partai"_ (party), _"capres"_ (presidential candidate), _"jelang"_ (ahead of the election), and _"politik"_ (politics). Then for negative tweets, the most frequent words are _"rezim"_ (regime), _"rakyat"_ (citizen), _"muncul"_ (appear), _"politik"_ (politics), and _"kecurangan"_ (fraud), reflecting that many people's tweets against the regime and anticipate deception ahead of the upcoming 2024 elections. 

## **4.3. Research Limitation** 

There are some limitations in this study. One of them is related to data imbalance. We found that 83.7% tweets in our dataset contain neutral sentiments, while only 8.1% tweets with positive sentiment, and 8.2% tweets with negative sentiment. This data limitation can affect the accuracy of the classification model, so some efforts are needed to balance the data. To overcome this problem, we conducted an initial experiment using the SMOTE (Synthetic Minority Over-sampling Technique) [46] to balance the data. SMOTE is an oversampling method to overcome the problem of class compatibility in datasets, especially whenthere are more samples in the majority class and few samples in the minority class. Table 5 displays the results of our initial experiments using the SMOTE technique. 

|**Table 5.**The result of mode<br>|ls performance<br>|<br>|
|---|---|---|
|**Model**|**Accuracy**|**F1-Score**|
|TextBlob[19]|0.3500|0.4200|
|Multinomial Naïve Bayes[20],[39],[40]|0.3900|0.4400|
|SVM[21],[41],[42],[43]|0.8000|0.7000|
|base-p1|0.5400|0.5019|
|IdBERT<br>base-p2|0.4100|0.3433|
|no<br>large-p1|0.7950|0.8858|
|large-p2|0.7800|0.8633|

Based on Table 5, the results of balancing the data using the SMOTE oversampling method are still unsatisfactory. It could not improve the results using original dataset, but it actually reduces the model's performance. It can be seen that there is a decrease in accuracy and F1-score in almost every model used in this study when we compare the results presented in Table 5 with the those presented in Table 4 earlier. 

## **5. CONCLUSION AND FUTURE WORK** 

In this study, we perform sentiment analysis on Indonesian public opinion for the upcoming election in 2024 using Twitter data. We propose to use IndoBERT, which is a BERT model pre-trained using a huge amount of Indonesian corpus, to predict the sentiment of tweets. Four variant of IndoBERT models were developed: IndoBERT-large-p1, IndoBERT-large-p2, IndoBERT-base-p1, and IndoBERT-base-p2. Our results show that IndoBERT, with a large-p1 model, is superior in detecting the sentiments before the Indonesia's 2024 elections compared to other machine learning and lexicon-based models tested in this work. It achieves an accuracy of 83.5%, and outperforms the machine learning models by up to 14.49%, and the lexicon-based model by up to 46.49%, in terms of F-1 score. Furthermore, most of the public sentiment towards the issue of preparing for the 2024 election is found to be neutral (83.7%). 

Overall, this study contributes to the knowledge on the application of state-of-the-art transformer-based model, IndoBERT, in sentiment analysis on political domain. Here, the effectiveness of IndoBERT model was compared against lexicon-based (TextBlob) and machine learning-based models (Naïve Bayes and SVM). In addition, a new dataset for sentiment analysis consisting of around 1K tweets has also been created in this work that can be utilized by other researches for future studies. The Indonesian general elections 2024 dataset built in this study can be downloaded at https://github.com/ir-nlp-csui/ige2024. 

One of the limitations in this study is data imbalance. The number of tweets in each class in our dataset is imbalance, as it is very dominated with neutral tweets. So, an effective technique to balance the dataset is needed to improve the accuracy of the prediction models. To overcome this issue, we have performed an initial experiment using an oversampling method SMOTE. The results, however, is still unsatisfactory as it rather decreases the accuracy of the models. Therefore, investigating effective methods for data balancing or data augmentation can be explored for future work. In addition, future research can be conducted to use more datasets with extended data collection periods or to explore other transformer-based models, such as Roberta, XLM-R, T5, etc, to increase the accuracy of the sentiment prediction. 

We also have some recommendations for government and some interested parties to increase the success of the upcoming Indonesian elections based on the results of this study. The government’s official general election accounts on social media needs to combat misinformation and to ensure the dissemination of accurate information regarding preparations for the upcoming election. Further, they need to make better socialization on the upcoming elections by providing informative content about the election process, election procedures, and the importance of active participation. They can also collaborate with fact-checking agencies to verify and ensure the accuracy of information before sharing it with the public. In addition, a quick response is needed from the accounts of the general election organizers in Indonesia, such as the KPU, BAWASLU, and DKPP, for general questions about the upcoming elections shortly because these accounts will become the public's trusted media for obtaining accurate information, as well as to overcome the spread of negative content related to the elections, which causes hoaxes or fake news. 

## **Acknowledgment** 

This research was funded by the Directorate of Research and Development, Universitas Indonesia, under Hibah PUTI Q2 2022 (Grant No. NKB-571/UN2.RST/HKP.05.00/2022).
