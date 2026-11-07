---
sumber: paper/Optimizing IndoRoBERTa Model for Multi-Class Classification of Sentiment and Emotion on Indonesian Twitter.pdf
doi: 10.1109/ITIS64716.2024.10845566
---

# Optimizing IndoRoBERTa Model for Multi-Class Classification of Sentiment & Emotion on Indonesian Twitter 

|Yogie Oktavianus Sihombing|Reza Fuad Rachmadi|Surya Sumpeno|
|---|---|---|
|_Department of Electrical Engineering_<br>_Institut Teknologi Sepuluh Nopember_<br>Surabaya, Indonesia<br>6022231042@student.its.ac.id|_Department of Electrical Engineering_<br>_Institut Teknologi Sepuluh Nopember_<br>Surabaya, Indonesia<br>fuad@its.ac.id|_Department of Electrical Engineering_<br>_Institut Teknologi Sepuluh Nopember_<br>Surabaya, Indonesia<br>surya@te.its.ac.id|
|Moh. Jabir Mubarok|||
|_Department of Electrical Engineering_<br>_Institut Teknologi Sepuluh Nopember_<br>Surabaya, Indonesia<br>6022231058@student.its.ac.id|||

**_Abstract_ —Text classification techniques using BERT have shown promising results on various natural language processing problems, especially sentiment analysis over Twitter. In this study, the IndoRoBERTa model is optimized to perform sentiment and emotion classification modeling on datasets sourced from Indonesian Twitter. IndoRoBERTa is a modified BERT called RoBERTa which is trained in Indonesian. In the comparison test, the proposed IndoRoBERTa model performed better than other Indonesian BERT variants. The accuracy and F1-score values for the proposed sentiment classification model resulted in 98% accuracy and 97.4% F1-score. In the meantime, the suggested emotion classification model yielded an 83% F1-score and an accuracy of 82.7%. Based on the confusion matrix, the IndoRoBERTa model for sentiment classification performed very well in all classes. Meanwhile, the IndoRoBERTA model for emotion classification needs further evaluation to understand why it is often incorrectly predicted and how to improve the accuracy of the classes. During the classification test, several raw tweet samples were used, the high probability values for each classification show that the model is confident in determining the sentiment and emotion of each tweet. These results show great potential for exploring users’ emotional responses in more detail.** 

**_Index Terms_ —IndoRoBERTa, classification, sentiment, emotion, Indonesian, Twitter** 

## I. INTRODUCTION 

A subset of text mining known as sentiment analysis is concerned with detecting sentiment and emotion in tweets, reviews, and comments from the public that express opinions on a specific product or event [1]. Sentiment is defined in the discipline of NLP (natural language processing) as a strong and enduring emotional attitude that has developed over time towards a particular object. Over time, inferences about sentiment in text can be drawn, which will facilitate better decision-making [2]. Sentiment usually consists of negative, positive, and neutral. Positive sentiments can be combined with various emotions such as joy, gratitude, pride, and hope. 

Likewise, negative sentiments can be associated with several emotion labels such as anger, disgust, fear, sadness. While neutral sentiment indicates something that is neither positive nor negative [3]. 

Emotions are also part of sentiment analysis. In NLP, emotion is a complex psychological phenomenon consisting of five factors: judgment, feeling, expressive behavior, physiological response and preparedness to take certain action. Therefore, it is difficult to identify the overall emotion from the text [2]. Based on research from [4], there are only four basic expressions of emotions: happy, fear, sadness, anger. Happy is expressed under the assumption that victories and achievements are regarded as worthwhile. Fear is expressed with feelings of uncertainty or feelings that arise unexpectedly. Sad is expressed as someone accepting failure. Anger is a form of expression associated with stressful situations or when seeing other people’s bad behavior or treatment [5]. About love, the American Psychological Association characterizes it as a complicated feeling and some people classify love into secondary emotions asserting that love comes from a combination of primary feelings [6]. 

Therefore, the collaboration of emotion and sentiment detection is necessary when performing sentiment analysis on text. They diverge in a number of ways. While emotion detection identifies psychological or emotional states or moods, sentiment mainly concentrates on polarity of perceptions. Emotion identification is more objective and tends to be less durable, whereas sentiment identification is much more subjective and more durable. Thus, to produce more detailed sentiment analysis results, a combination of sentiment and emotion recognition is required [7] [8]. 

By 2023, 60.2% of Indonesia’s 276.4 million population had used Twitter as their social media (Twitter has now rebranded as X), and it ranked sixth in the list of most used social 

media platforms, also ranked fifth in the list of most popular social media websites in Indonesia. Meanwhile, some of the primary objectives of social media use in Indonesia are to seek information, discover new ideas, and keep up with the latest news and events [9]. Thus, Twitter is a good social media platform for research using NLP-based modeling for text classification such as sentiment analysis. The combination of Twitter as an NLP corpus with deep learning methods has promising research potential, because through Twitter, it is possible to find various topics and current events as NLP data sources [10] [11]. 

There are five primary components to this study. An introduction is given in the first part. The second part discusses previous research on optimizing sentiment and emotion classification using Indonesian BERT on text data with fine-tuning. The third part goes into detail about the suggested model’s technique. The fourth part outlines the experiments conducted for this research. Finally, the study’s conclusions are presented in the fifth part. 

## II. RELATED WORKS 

Some recent research in the field of Indonesian NLP has been conducted to predict text-based sentiment and emotion classification, which is modified from one of the pretrained language models, namely BERT (Bidirectional Encoder Representations from Transformers) [12]. Several NLP methods developed from the BERT model were specifically trained to learn the Indonesian language, the best known of which are IndoBERT from IndoNLU [13], IndoLEM [14], and IndoBERTweet [15]. There is even a model developed from BERT, namely RoBERTa (Robustly Optimized BERT Pretraining Approach). RoBERTa works by making simple modifications, but with more optimal results than ordinary BERT [17]. 

In previous research, sentiment classification with the IndoRoBERTa model has been done by [18] to determine student sentiment towards programs at a university, and for the sentiment classes used there are binary class, with an accuracy rate of 91.73%. By optimizing the IndoBERT model for five personality types, research by [19] reaches a 78% accuracy rate and a 74% F1-score. Meanwhile, previous research for emotion classification prediction using IndoRoBERTa model, has been done by [20] detecting five basic text-based emotions through Youtube comments with an accuracy rate of 64%. In addition, related research on fine-tuning IndoBERT, respectively, studies from [21], [22], and [23], have shown that improving Indonesian BERT can provide better results for refining stock trader slang, hoax identification tasks, and news texts in Indonesian. In fact, a combination of IndoBERT and CNN-LSTM models has been done to optimize the classification of tweets about dengue, with 91% accuracy and 90% F1-score [24]. 

In our research, IndoRoBERTa will be refined for use in multi-class sentiment and emotion classification models. Specifically, we will be adding several processes to the preprocessing stage of Indonesian Twitter data for text classification using IndoRoBERTa. Our aim is to refine the model and 

enhance the quality of sentiment and emotion classification outcomes, surpassing the previous methods employed with the IndoRoBERTa model. 

## III. PROPOSED METHOD 

For this research, we utilize text data from the Indonesian Twitter dataset. Data preprocessing, tokenization in accordance with RoBERTa principles, data splitting, and, at the very end, data training via IndoRoBERTa model optimization are the procedures that are retrieved. Fig. 1 shows the outline of the proposed model architecture. 

[Gambar: paper/images/Optimizing_IndoRoBERTa_Model_for_Multi-Class_Classification_of_Sentiment_and_Emotion_on_Indonesian_Twitter/Optimizing_IndoRoBERTa_Model_for_Multi-Class_Classification_of_Sentiment_and_Emotion_on_Indonesian_Twitter.pdf-0002-09.png]

[Gambar: paper/images/Optimizing_IndoRoBERTa_Model_for_Multi-Class_Classification_of_Sentiment_and_Emotion_on_Indonesian_Twitter/Optimizing_IndoRoBERTa_Model_for_Multi-Class_Classification_of_Sentiment_and_Emotion_on_Indonesian_Twitter.pdf-0002-10.png]

[Gambar: paper/images/Optimizing_IndoRoBERTa_Model_for_Multi-Class_Classification_of_Sentiment_and_Emotion_on_Indonesian_Twitter/Optimizing_IndoRoBERTa_Model_for_Multi-Class_Classification_of_Sentiment_and_Emotion_on_Indonesian_Twitter.pdf-0002-11.png]

[Gambar: paper/images/Optimizing_IndoRoBERTa_Model_for_Multi-Class_Classification_of_Sentiment_and_Emotion_on_Indonesian_Twitter/Optimizing_IndoRoBERTa_Model_for_Multi-Class_Classification_of_Sentiment_and_Emotion_on_Indonesian_Twitter.pdf-0002-12.png]

[Gambar: paper/images/Optimizing_IndoRoBERTa_Model_for_Multi-Class_Classification_of_Sentiment_and_Emotion_on_Indonesian_Twitter/Optimizing_IndoRoBERTa_Model_for_Multi-Class_Classification_of_Sentiment_and_Emotion_on_Indonesian_Twitter.pdf-0002-13.png]

Fig. 1. Architecture of proposed models. 

## _A. Data Preprocessing_ 

The first process of our proposed models are data preprocessing. Text data collected from public tweets is used in this study. As a result, we create and modify a number of processes to make the data more qualified and clean. Preprocessing stages accomplished are: 

- Stage 1: Changing each word to lowercase 

- Stage 2: Removing URL 

- Stage 3: Replacing abbreviation 

- Stage 4: Normalizing consecutive letters 

- Stage 5: Eliminating punctuation and stopwords 

The first stage is used to convert words containing capital letters into lowercase letters, for example, ’Kamu Suka MiNUm’ into ’kamu suka minum’ (meaning: ’you do like drink’). The second stage is used to disappear sentences that contain URLs or website links such as ”http://”. The third stage is used to normalize words that contain more than one of the same letters, for example, ’kamuuuuu’ and ’bohhoonngg’ into ’kamu’ and ’bohong’ (meaning: ’you’ and ’liar’). The fourth stage is used to change words that are considered abbreviations into standard words, for example ’ttp’ into ’tetap’ (meaning: ’remain’). The fifth stage is devoted to eliminating superfluous punctuation. Next, remove meaningless words in sentences (stopwords). 

## _B. Optimizing IndoRoBERTa Model_ 

The proposed models are adapted from the RoBERTa model published in [17]. Generally, the IndoRoBERTa model is the similar as IndoBERT, which is the BERT rule [25] and trained on the Indonesian language corpus, but with modifications such as training older models with a larger amount of data, removing next sentence prediction feature and training a longer set of sentences, with the aim of more optimal results compared to BERT. As shown in Figure 1, public tweets will be converted into tokens with a format called _RobertaTokenizer_ . Further details for the working process of the IndoRoBERTa model are described in Fig. 2. 

[Gambar: paper/images/Optimizing_IndoRoBERTa_Model_for_Multi-Class_Classification_of_Sentiment_and_Emotion_on_Indonesian_Twitter/Optimizing_IndoRoBERTa_Model_for_Multi-Class_Classification_of_Sentiment_and_Emotion_on_Indonesian_Twitter.pdf-0003-02.png]

[Gambar: paper/images/Optimizing_IndoRoBERTa_Model_for_Multi-Class_Classification_of_Sentiment_and_Emotion_on_Indonesian_Twitter/Optimizing_IndoRoBERTa_Model_for_Multi-Class_Classification_of_Sentiment_and_Emotion_on_Indonesian_Twitter.pdf-0003-03.png]

[Gambar: paper/images/Optimizing_IndoRoBERTa_Model_for_Multi-Class_Classification_of_Sentiment_and_Emotion_on_Indonesian_Twitter/Optimizing_IndoRoBERTa_Model_for_Multi-Class_Classification_of_Sentiment_and_Emotion_on_Indonesian_Twitter.pdf-0003-04.png]

Fig. 2. IndoRoBERTa for multi-class classification tasks. 

The Fig. 2 shows that the input to the IndoRoBERTa model is a complete sentence that is decomposed into tokens. Tokens are representations of words or sub-words in the sentence. Each word in the sentence is converted into tokens by the tokenizer ( _Tok 1_ , _Tok 2_ , ..., _Tok N_ ), representing the tokens in the sentence. A special token [CLS] is added at the beginning of the sentence as a classification token. Each token is converted into an embedding vector through the embedding layer. These embedding vectors ( _E_ [ _CLS_ ] _, E_ 1 _, E_ 2 _, ..., EN_ ) are numerical representations of the tokens used as input to the IndoRoBERTa model. After going through several layers of transformers, each embedding token is updated to its contextual representation. For example, ”C” is the contextual representation of the token [CLS], while _T_ 1 _, T_ 2 _, ..., TN_ are the contextual representations of other tokens. The contextual representation of the token [CLS] (labeled as ”C”) is used for the classification task. This [CLS] token is chosen because it is designed to summarize information from the entire sentence. The ”C” representation is then passed to the classification layer which determines the class label of the input text. All of the words or tokens in the input text are used in this sentiment and emotion classification method. Maximum 512 tokens that can be handled by RoBERTa. 

There are two types of classification, namely sentiment classification: POS (positive), NEU (neutral), NEG (negative) and emotion classification: HAP (happy), SAD (sad), FEA (fear), ANG (anger), LOV (love). _RobertaSequenceForClas-_ 

_sification_ is used in the classification procedure in the suggested models. The IndoRoBERTa-Base-Emotion-Classifier and IndoRoBERTa-Base-Sentiment-Classifier models classify sentiment and emotions during the optimization process. The IndoRoBERTa model consists of a 12-layer transformer encoder with 12 attention heads, 125 million parameters, and 768 dimensions. 

After loading the model, the magnitudes of the hyperparameters are adjusted to fine-tune the model for training. The _TrainingArguments_ library of Transformers is used to identify the range of values for the hyperparameters, including epoch, learning rate, batch size, optimizer, and others, during the fine-tuning process. Test accuracy, F1-score values, and the confusion matrix will be used to evaluate the effectiveness of the suggested model. 

## IV. EXPERIMENT 

To assess and demonstrate that the suggested sentiment and emotion classification model performs better than the others, experiments were done. For initial identification, fine-tuning of several Indonesian BERT models, including IndoRoBERTa, for multi-class sentiment and emotion classification was performed and compared each model. This is to prove whether it is true that IndoRoBERTa outperforms other models or vice versa. Then, from the proposed models, fine-tuning is performed on the models from a number of hyperparameter variations, such as learning rate, batch size and epoch. In the next step, to determine the optimal performance evaluation, the models’ performance is assessed using test accuracy, F1-score, and confusion matrix. Finally, a number of raw Indonesian tweet samples were tested on the fine-tuned model to see the test accuracy results. 

## _A. Dataset_ 

Our research uses a dataset taken from research [14] [15] to classify sentiment with 11000 data rows, research [26] to classify emotion with 4401 data rows, which is a collection of tweet text from Indonesian Twitter. The tweet data is then modified and scanned for data duplication, after which it is divided into two datasets, specifically, the sentiment classification dataset, which comprises three classes: NEG, NEU, and POS, and the emotion dataset, which comprises five classes: HAP, SAD, FEA, ANG, and LOV. Fig. 3 displays the distribution of the dataset for every sentiment and emotion class. 

[Gambar: paper/images/Optimizing_IndoRoBERTa_Model_for_Multi-Class_Classification_of_Sentiment_and_Emotion_on_Indonesian_Twitter/Optimizing_IndoRoBERTa_Model_for_Multi-Class_Classification_of_Sentiment_and_Emotion_on_Indonesian_Twitter.pdf-0003-14.png]

[Gambar: paper/images/Optimizing_IndoRoBERTa_Model_for_Multi-Class_Classification_of_Sentiment_and_Emotion_on_Indonesian_Twitter/Optimizing_IndoRoBERTa_Model_for_Multi-Class_Classification_of_Sentiment_and_Emotion_on_Indonesian_Twitter.pdf-0003-15.png]

[Gambar: paper/images/Optimizing_IndoRoBERTa_Model_for_Multi-Class_Classification_of_Sentiment_and_Emotion_on_Indonesian_Twitter/Optimizing_IndoRoBERTa_Model_for_Multi-Class_Classification_of_Sentiment_and_Emotion_on_Indonesian_Twitter.pdf-0003-16.png]

[Gambar: paper/images/Optimizing_IndoRoBERTa_Model_for_Multi-Class_Classification_of_Sentiment_and_Emotion_on_Indonesian_Twitter/Optimizing_IndoRoBERTa_Model_for_Multi-Class_Classification_of_Sentiment_and_Emotion_on_Indonesian_Twitter.pdf-0003-17.png]

[Gambar: paper/images/Optimizing_IndoRoBERTa_Model_for_Multi-Class_Classification_of_Sentiment_and_Emotion_on_Indonesian_Twitter/Optimizing_IndoRoBERTa_Model_for_Multi-Class_Classification_of_Sentiment_and_Emotion_on_Indonesian_Twitter.pdf-0003-18.png]

[Gambar: paper/images/Optimizing_IndoRoBERTa_Model_for_Multi-Class_Classification_of_Sentiment_and_Emotion_on_Indonesian_Twitter/Optimizing_IndoRoBERTa_Model_for_Multi-Class_Classification_of_Sentiment_and_Emotion_on_Indonesian_Twitter.pdf-0003-19.png]

Fig. 3. Dataset distribution class of sentiment (left) and emotion (right). 

In our proposed model, after passing the preprocessing stage, IndoRoBERTa model token filtering is executed to get 

the optimal number of tokens that can be processed efficiently. Each class of data is converted into numeric form and labeled. This dataset consists of 20% of validation data, and 20% of test data, and 60% of training data. 

## _B. Experiment Result Analysis_ 

_a)_ _<u>The First Result:</u>_ comparing the fine-tuning process between IndoRoBERTa and various model variants of IndoBERT, which one is better. The fine-tuning process was retrieved on IndoRoBERTa models, namely IndoRoBERTaBase-Sentiment-Classifier created by Wilson Wongso for sentiment classification, IndoRoBERTa-Base-Emotion-Classifier created by Steven Limcorn for emotion classification, and various models of Indonesian BERT variants: IndoBERT-BaseP2-IndoNLU, IndoBERT-Lite-Base-P2-IndoNLU [13], IndoBERTIndoLEM<sup>[14],IndoBERTweet-</sup> IndoLEM<sup>[15],andDistilBERT-</sup> Base-Indonesian created by Cahya Wirawan. According to the accuracy and F1-score values (the findings displayed in Table I), the parameters set limited to Epoch (EP) = 3, Batch Size (BS) = 16, Learning Rate (LR) = 2e-5 and Optimizer = AdamW. These parameters are determined the same for all models, as an identification stage to find out which model is more optimal. Regarding the determination of the number of each parameter, there are no specific criteria from the author, purely as a benchmark for initial identification in comparing models. Meanwhile, AdamW was chosen as the optimizer for its advantages in generalization improvement with weight decay, stability and fast convergence [16]. 

namely the sentiment and emotion classification model using the most optimal IndoRoBERTa, namely IndoRoBERTaBase-Sentiment-Classifier and IndoRoBERTa-Base-EmotionClassifier. After that, the values of the parameters are set as follows: learning rates (LR) = 3e-5, 2e-5, 1e-5; epochs (EP) = 3, 5, 10; batch size (BS) = 16, 32; optimizer = AdamW. Following parameter setup, fine-tuning activities are retrieved for model optimization; Tables II and Table III display the experimental outcomes for each model. 

TABLE II 

OPTIMIZATION OF INDOROBERTA FOR SENTIMENT CLASSIFICATION 

|**EP**|**BS**|**LR**|**NEG**|**NEU**|**POS**|**F1-Score**|**Test Acc**|
|---|---|---|---|---|---|---|---|
|||1e-5|0.96|0.95|0.98|0.964|0.971|
||16|2e-5|0.95|0.90|0.97|0.936|0.953|
|3||3e-5|0.95|0.90|0.97|0.941|0.957|
|||1e-5|0,96|0,98|0,98|0,973|0,975|
||32|2e-5|0.97|0.96|0.98|0.970|0.975|
|||3e-5|0.96|0.96|0.98|0.964|0.970|
|||1e-5|0.97|0.94|0.98|0.966|0,975|
||16|2e-5|0.96|0.95|0.98|0.964|0.971|
|5||3e-5|0.95|0.93|0.97|0.951|0.962|
|||1e-5|0.97|0.95|0.98|0.969|0.976|
||32|2e-5|0.97|0.94|0.98|0.962|0.973|
|||3e-5|0.96|0.95|0.98|0.960|0.968|
|||1e-5|0.96|0.94|0.97|0.957|0.965|
||16|2e-5|0,95|0.93|0.98|0.952|0.964|
|**10**||3e-5|0,94|0.93|0.97|0.947|0.957|
|||**1e-5**|0.97|0.96|0.99|**0.974**|**0,980**|
||**32**|2e-5|0.96|0.92|0.98|0.955|0.969|
|||3e-5|0.96|0.95|0.98|0.960|0.966|

### TABLE III 

TABLE I 

COMPARISON RESULTS FOR SENTIMENT AND EMOTION CLASSIFICATION OF VARIOUS INDONESIAN BERTS AND INDOROBERTA 

|**Sentimen**|**t Clasi**|**sificat**|**iion Te**|**st Res**|**ult**|||
|---|---|---|---|---|---|---|---|
|**Model**|**NEG**|**NEU**|**POS**|**F1-S**|**core**|**Test **|**Acc**|
|IndoBERT-Base-P2-IndoNLU|0,91|0,85|0,96|0,9|07|0,9|31|
|IndoBERT-Lite-Base-P2-IndoNLU|0,90|0,84|0,96|0,9|01|0,9|28|
|IndoBERT-IndoLEM|0,88|0,81|0,95|0,8|79|0,9|14|
|IndoBERTweet-IndoLEM|0,91|0,86|0,96|0,9|08|0,9|32|
|DistilBERT-Base-Indonesian|0,88|0,92|0,94|0,8|79|0,9|09|
|**IndoRoBERTa-Base-Sentiment**|0,95|0,90|0,97|**0,9**|**36**|**0,9**|**53**|
|**Emotion**<br>|**Classi**<br>|**ificati**<br>|**ion Tes**<br>|**t Resu**<br>|**lt**<br>|||
|**Model**|**ANG**|**FEA**|**HAP**|**LOV**|**SAD**|**F1-Score**|**Test Acc**|
|IndoBERT-Base-P2-IndoNLU|0,75|0,85|0,75|0,84|0,58|0,752|0,756|
|IndoBERT-Lite-Base-P2-IndoNLU|0,73|0,61|0,73|0,77|0,51|0,671|0,673|
|IndoBERT-IndoLEM|0,70|0,74|0,62|0,77|0,35|0,633|0,650|
|IndoBERTweet-IndoLEM|0,80|0,77|0,74|0,81|0,55|0,734|0,730|
|DistilBERT-Base-Indonesian|0,69|0,64|0,65|0,77|0,40|0,628|0,621|
|**IndoRoBERTa-Base-Emotion**|0,77|0,84|0,73|0,83|0,64|**0,763**|**0,763**|

From Table I, the IndoRoBERTa models perform better than many other BERT models in sentiment and emotion classification, as shown by Table I’s results. The IndoRoBERTa-BaseSentiment-Classifier succeeded in classifying sentiment with an accuracy and F1-score of 95.3% and 93.6%, respectively. While the IndoRoBERTa-Base-Emotion-Classifier performed well in classifying emotions with an accuracy 76.3% and an average F1-score of 76.3%. 

_b)_ _<u>The Second Result:</u>_ aimed specifically at the optimization process of IndoRoBERTa’s proposed models, which in the first phase outperformed other BERT models, 

OPTIMIZATION OF INDOROBERTA FOR EMOTION CLASSIFICATION 

|**EP**|**BS**|**LR**|**ANG**|**FEA**|**HAP**|**LOV**|**SAD**|**F1-Score**|**Test Acc**|
|---|---|---|---|---|---|---|---|---|---|
|||1e-5|0.83|0.83|0.83|0.85|0.73|0,813|0,808|
||16|2e-5|0.77|0.84|0.73|0.83|0.64|0.763|0,763|
|3||3e-5|0.83|0.83|0.83|0.85|0.70|0.809|0,802|
|||1e-5|0.87|0.84|0.81|0.84|0.72|0.816|0,816|
||32|2e-5|0.84|0.85|0.82|0.88|0.72|0.821|0,813|
|||3e-5|0.80|0.78|0.81|0.80|0.73|0.785|0,783|
|||1e-5|0.83|0.79|0.81|0.84|0.71|0,797|0,793|
||16|2e-5|0.75|0.79|0.75|0.85|0.65|0.759|0,749|
|5||3e-5|0.80|0.81|0.73|0.80|0.65|0.760|0,754|
|||1e-5|0.81|0.81|0.82|0.81|0.70|0.789|0,784|
||32|2e-5|0.80|0.80|0.79|0.82|0.69|0.780|0,775|
|||3e-5|0.79|0.82|0.79|0.86|0.71|0.793|0,784|
|||1e-5|0.84|0.83|0.82|0.86|0.68|0,807|0,802|
||16|2e-5|0.77|0.81|0.80|0.85|0.67|0.778|0,771|
|**10**||3e-5|0.82|0.85|0.76|0.81|0.71|0.789|0,784|
|||**1e-5**|0.86|0.85|0.80|0.87|0.78|**0,830**|**0,827**|
||**32**|2e-5|0.84|0.81|0.78|0.82|0.71|0.794|0,790|
|||3e-5|0.83|0.83|0.81|0.87|0.70|0.806|0,796|

Referring to the experimental results displayed in Table II, when EP = 10, BS = 32, and LR = 1e-5 are used, the IndoRoBERTa-Base-Sentiment-Classifier model yields the highest average accuracy value, with an accuracy and F1 score of 98% and 97.4%, respectively. The IndoRoBERTa-BaseSentiment-Classifier model obtained the highest average F1score when predicting POS, which is 98%, and the lowest when predicting NEU, which is 94%. 

Referring to the experimental results displayed in Table III, for the IndoRoBERTa-Base-Emotion-Classifier model, the 

best results were obtained when using EP = 10, BS = 32, and LR = 1e-5, with 82.7% accuracy and 83% F1-score. The proposed IndoRoBERTa-Base-Emotion-Classifier model obtained the highest average F1-score when predicting LOV, which is 84%, while the lowest when predicting SAD, with an F1-score of 71%. In terms of results, both classification reports show that optimizing the epochs and batch size along with modifying the learning rate can result in increased effectiveness of the suggested model. 

_c)_ _<u>The Third Result:</u>_ the performance of each sentiment and emotion classification model was assessed using the confusion matrix for the training results of the most optimal fine-tuning, displayed in Fig. 4(a) for sentiment and Fig. 4(b) for emotion. 

[Gambar: paper/images/Optimizing_IndoRoBERTa_Model_for_Multi-Class_Classification_of_Sentiment_and_Emotion_on_Indonesian_Twitter/Optimizing_IndoRoBERTa_Model_for_Multi-Class_Classification_of_Sentiment_and_Emotion_on_Indonesian_Twitter.pdf-0005-02.png]

[Gambar: paper/images/Optimizing_IndoRoBERTa_Model_for_Multi-Class_Classification_of_Sentiment_and_Emotion_on_Indonesian_Twitter/Optimizing_IndoRoBERTa_Model_for_Multi-Class_Classification_of_Sentiment_and_Emotion_on_Indonesian_Twitter.pdf-0005-03.png]

[Gambar: paper/images/Optimizing_IndoRoBERTa_Model_for_Multi-Class_Classification_of_Sentiment_and_Emotion_on_Indonesian_Twitter/Optimizing_IndoRoBERTa_Model_for_Multi-Class_Classification_of_Sentiment_and_Emotion_on_Indonesian_Twitter.pdf-0005-04.png]

[Gambar: paper/images/Optimizing_IndoRoBERTa_Model_for_Multi-Class_Classification_of_Sentiment_and_Emotion_on_Indonesian_Twitter/Optimizing_IndoRoBERTa_Model_for_Multi-Class_Classification_of_Sentiment_and_Emotion_on_Indonesian_Twitter.pdf-0005-05.png]

[Gambar: paper/images/Optimizing_IndoRoBERTa_Model_for_Multi-Class_Classification_of_Sentiment_and_Emotion_on_Indonesian_Twitter/Optimizing_IndoRoBERTa_Model_for_Multi-Class_Classification_of_Sentiment_and_Emotion_on_Indonesian_Twitter.pdf-0005-06.png]

[Gambar: paper/images/Optimizing_IndoRoBERTa_Model_for_Multi-Class_Classification_of_Sentiment_and_Emotion_on_Indonesian_Twitter/Optimizing_IndoRoBERTa_Model_for_Multi-Class_Classification_of_Sentiment_and_Emotion_on_Indonesian_Twitter.pdf-0005-07.png]

[Gambar: paper/images/Optimizing_IndoRoBERTa_Model_for_Multi-Class_Classification_of_Sentiment_and_Emotion_on_Indonesian_Twitter/Optimizing_IndoRoBERTa_Model_for_Multi-Class_Classification_of_Sentiment_and_Emotion_on_Indonesian_Twitter.pdf-0005-08.png]

<!-- Start of picture text -->
(a) Sentiment Classification (b) Emotion Classification<br><!-- End of picture text -->

Fig. 4. Evaluation of confusion matrix. 

Based on Fig 4(a), evaluation based on the three classes - class 0 for NEG, class 1 for NEU, and class 2 for POS - of the confusion matrix of sentiment classification. For NEG, an accuracy of 98% is obtained with very small prediction errors to NEU (0.58%) and POS (1.5%). For NEU, 95% accuracy was obtained, with major prediction errors to NEG (2.2%) and POS (3.1%). For POS, an accuracy of 99% was obtained, with very small prediction errors to NEG (1.3%) and NEU (0.078%). It can be seen that NEU experienced some more significant prediction errors than the other classes. 

Based on Fig 4(b), evaluation based on the five classes - class 0 for ANG, class 1 for FEA, class 2 for HAP, class 3 for LOV, and class 4 for SAD - of the confusion matrix of emotion classification. For ANG, retrieved an accuracy of 90%, with a prediction error to SAD (5.2%). For FEA, with 82% accuracy, prediction error to ANG (7.9%) and SAD (8.7%). For HAP, with an accuracy of 76%, prediction errors quite scattered to other classes. For LOV, with an accuracy of 88%, with the main prediction error to HAP (6.3%). For SAD, with an accuracy of 78%, with the main prediction error to ANG (12%). It can be seen that this model has a more dispersed prediction error among some classes, HAP and SAD for example, which often wrongly predicts other classes. 

_d)_ _<u>The Fourth Result:</u>_ test results for the fine-tuned models are retrieved and are displayed in Table IV. The data tested was taken from five samples of raw tweets from a specific topic, namely the recruitment process of prospective state civil servants in Indonesia. 

TABLE IV 

CLASSIFICATION TEST OF INDONESIAN TWEETS 

|**SamleTweets**|**Senti**|**ment**|**Em**|**otion**|
|---|---|---|---|---|
|**p **|**Class**|**Score**|**Class**|**Score**|
|min tolong pencerahannya. saya tidak bisa<br>unggah<br>dokumen<br>selalu<br>ada<br>keterangan<br>pastikan<br>ukuran<br>berkas<br>sesuai<br>ketentuan<br>minimal ukuran berkas adalah 70kb<br>**english translation:** admin, please enlighten.<br>I can’t upload documents there is always a<br>statement to make sure the file size according<br>to the provisions of the minimum file size is<br>70kb|NEG|0.995|FEA|0.918|
|halo nama akun cpns saya salah kenapa tidak<br>bisa di perbaiki ya apa ini artinya sudah tidak<br>bisa lolos<br>**english translation:** hello my civil servant<br>candidate account name is wrong why can’t<br>it be corrected, does this mean it can’t pass?|NEG|0.996|FEA|0.825|
|cinta itu agung. tuhan itu luar biasa. kalo jodoh<br>gak kemana.<br>**english translation:**love is great. god is amaz-<br>ing. if soul mate does not go anywhere|POS|0.998|LOV|0.846|
|kenapa tidak ada penerimaan jurusan teknik<br>mesin kami di anak tirikan<br>**english translation:** why there is no accep-<br>tance of mechanical engineering majors, we<br>are neglected.|NEG|0.997|FEA|0.717|
|Alhamdulillah, trimakasih banyak atas bantuan<br>dan informasiny, ini sangat membantu<br>**english translation:**Alhamdulillah, thank you<br>very much for your help and information, this<br>is very helpful.|POS|0.998|HAP|0.877|

The Table IV displays the sentiment and emotion classification results of Indonesian tweets with a very high degree of certainty. Each tweet has a probability score that indicates the confidence level of the model in its classification. For example, the first tweet was classified as NEG with a score of 0.995 and FEA emotion with a score of 0.918, indicating that the user was frustrated or scared because they could not upload documents. Similarly, other tweets stating technical issues were also categorized as NEG and FEA, indicating that the emotion of fear often arises in the context of complaints or technical issues. Other sample tweets were classified as POS with LOV emotions, and tweets expressing gratitude were categorized as POS with HAP emotions. High probability scores for each classification show that the model is confident in determining the sentiment and emotion of each tweet. These results show the great potential of using sentiment and emotion analysis for public opinion monitoring, social media analysis, and deeper understanding of users’ emotional responses. 

## V. CONCLUSION 

The fine-tuning process of IndoRoBERTa and various Indonesian BERT variants were made during the first identification. Through fine-tuning, it has been shown that refinement using the IndoRoBERTa model performs better in sentiment and emotion classification retrieved from other Indonesian BERT models. 

Furthermore, optimization was retrieved on the IndoRoBERTa model for sentiment and emotion classification models on Indonesian Twitter. The accuracy and F1-score for sentiment classification using IndoRoBERTa-Base-SentimentClassifier were 98% and 97.4%, respectively. Meanwhile, the 

accuracy and F1-score for the IndoRoBERTa-Base-EmotionClassifier emotion classification were 82.7% and 83%, respectively. 

Based on confusion matrix, the IndoRoBERTa model for sentiment classification has shown excellent performance. Meanwhile, the IndoRoBERTA model for emotion classification needs further evaluation to understand why it is often incorrectly predicted and how to improve the accuracy of the classes. 

During the classification test, several raw tweet samples were used, the high probability values for each classification show that the model is confident in determining the sentiment and emotion of each tweet. These results show the great potential of going deeper into users’ emotional responses. 

## ACKNOWLEDGMENT 

The authors express their gratitude to all internal and external sources that consistently provide support for our study, especially to Wilson Wongso, Steven Limcorn, and Cahya Wirawan for their openly usable models on HuggingFace. Many thanks also to the Republic of Indonesia’s Ministry of Communications and Informatics (Kementerian Komunikasi & Informatika) for supporting the funding of this publication.
