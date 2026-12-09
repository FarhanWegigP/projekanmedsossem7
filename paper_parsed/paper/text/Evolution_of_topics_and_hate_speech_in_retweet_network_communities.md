---
sumber: paper\Evolution of topics and hate speech in retweet network communities.pdf
doi: 10.1007/s41109-021-00439-7
---

## **RESEARCH** 

# Evolution of topics and hate speech in retweet network communities 

**Open Access** 

[Gambar: paper/images/Evolution_of_topics_and_hate_speech_in_retweet_networ_8650af/hal-0001-05.png]

Bojan Evkoski<sup>1,2</sup> , Nikola Ljubešić<sup>1,3</sup> , Andraž Pelicon<sup>1,2</sup> , Igor Mozetič<sup>1*</sup> and Petra Kralj Novak<sup>1,4</sup> 

*Correspondence: igor.mozetic@ijs.si 1 Department of Knowledge Technologies, Jozef Stefan Institute, Ljubljana, Slovenia Full list of author information is available at the end of the article 

#### **Abstract** 

Twitter data exhibits several dimensions worth exploring: a network dimension in the form of links between the users, textual content of the tweets posted, and a temporal dimension as the time-stamped sequence of tweets and their retweets. In the paper, we combine analyses along all three dimensions: temporal evolution of retweet networks and communities, contents in terms of hate speech, and discussion topics. We apply the methods to a comprehensive set of all Slovenian tweets collected in the years 2018–2020. We find that politics and ideology are the prevailing topics despite the emergence of the Covid-19 pandemic. These two topics also attract the highest proportion of unacceptable tweets. Through time, the membership of retweet communities changes, but their topic distribution remains remarkably stable. Some retweet communities are strongly linked by external retweet influence and form super-communities. The super-community membership closely corresponds to the topic distribution: communities from the same super-community are very similar by the topic distribution, and communities from different super-communities are quite different in terms of discussion topics. However, we also find that even communities from the same super-community differ considerably in the proportion of unacceptable tweets they post. 

**Keywords:** Twitter, Retweet networks, Network communities, Community evolution, Hate speech classification, Topic detection 

#### **Introduction** 

Social media, and Twitter in particular, are widely used to study various social phenomena, see for example (Wu et al. 2011; Bollen et al. 2011; Gil de Zúñiga et al. 2020; Cinelli et al. 2020). Network analyses play an important role in these studies since social media exhibit typical network properties. Collective behaviour is captured by the network communities, defined as groups of densely connected users. Changes in the behaviour of groups are referred to as community evolution (Dakiche et al. 2019). Temporal analyses provide insights into the patterns and developments of the social media landscape, and are increasingly relevant in modern analyses of complex networks (Rossetti and Cazabet 2018). 

> © The Author(s) 2021. **Open Access** This article is licensed under a Creative Commons Attribution 4.0 International License, which permits use, sharing, adaptation, distribution and reproduction in any medium or format, as long as you give appropriate credit to the original author(s) and the source, provide a link to the Creative Commons licence, and indicate if changes were made. The images or other third party material in this article are included in the article’s Creative Commons licence, unless indicated otherwise in a credit line to the material. If material is not included in the article’s Creative Commons licence and your intended use is not permitted by statutory regulation or exceeds the permitted use, you will need to obtain permission directly from the copyright holder. To view a copy of this licence, visit http:// creat iveco mmons. org/ licen ses/ by/4. 0/. 

##### **Temporal network analysis** 

There are several approaches to temporal network analyses, one of them is taking temporally ordered series of network snapshots. This approach allows for efficient tracking of changes in the network structure, thus increasing the expressiveness of the models, but at a cost of higher analytical complexity (Rossetti and Cazabet 2018). The snapshot approach depends on the representation of time in the networks, e.g., the limited memory scenario allows for nodes/edges to disappear over time. This is suitable in social network analysis, where the edge disappearance indicates possible decay of social ties. In our approach, we create overlapping snapshots of the network through time, detect communities in each snapshot, and then track evolution of relevant communities over time. 

An issue in dynamic community evolution is how community detection is applied to the network snapshots (Aynaud et al. 2013; Hartmann et al. 2016; Masuda and Lambiotte 2016; Dakiche et al. 2019; Rossetti and Cazabet 2018). The problem is the instability of community detection algorithms (Aynaud and Guillaume 2010). To address this issue, we developed the Ensemble Louvain algorithm which considerably improves the stability of the well-known Louvain algorithm for community detection (Evkoski et al. 2021a). 

##### **Hate speech detection** 

Hate speech in online media is among the “online harms” that are pressing concerns of policymakers, regulators and big tech companies. There is an increasing research interest in the automated hate speech detection, with organized competitions and workshops (MacAvaney et al. 2019). Hate speech detection is usually addressed as a supervised classification problem, where models are trained to distinguish between examples of hate and normal speech. A systematic literature review of academic articles on hate speech on social media, between 2014 and 2018 (Matamoros-Fernández and Farkas 2021), found that research was limited to text-based analyses of racist hate speech, to the Twitter platform, and to the content mostly from the U.S. 

There is not much research addressing hate speech in terms of temporal aspects and community structure on Twitter. The most similar work was done on the social media platform Gab (https:// Gab. com) (Mathew et al. 2019, 2020). The authors find that the content posted by the hateful users spreads faster and further, and that they are more densely connected between themselves. The amount of hate speech on Gab is steadily increasing and hateful users are occupying more prominent positions in the Gab network. Our research addresses very similar questions on the Twitter platform and most of our results are aligned with the findings on Gab. However, there are some important differences. Twitter is a mainstream social medium, used by public figures and organizations, while Gab is an alt-tech social network, with a far-right user base, described as a haven for extremists. 

In Uyheng and Carley (2021) the authors propose a dynamic network framework to characterize hate communities, focusing on Twitter conversations related to Covid-19. Higher levels of community hate are consistently associated with smaller, more isolated, and highly hierarchical network communities. The identity analysis reveals that hate speech in the U.S. initially targets political figures and then becomes predominantly 

racially charged, while in the Philippines, the targets of hate speech over time remain political. Another study of political affiliations and profanity use (Sood et al. 2012) finds that a political comment is more likely profane and contains an insult than a non-political comment. These results are similar to our findings that politics and ideology attract the highest proportions of unacceptable tweets. 

##### **Topic detection** 

In a typical simplistic analysis of the content on Twitter, hashtags posted in tweets are used as semantic indicators. A more advanced approach represents tweets as bag-ofwords and then applies k-means clustering to group together tweets about similar topics. We take a more sophisticated approach to topic modeling by applying a variant of Latent Dirichlet Allocation (Blei et al. 2003), named probabilistic topic models (Steyvers and Griffiths 2007). The approach is based on the assumptions that semantic information can be derived from word–tweet co-occurrences, that dimensionality reduction is essential, and that the semantic properties of words and tweets are expressed in terms of probabilistic topics. 

##### **Structure of the paper** 

In the paper we address the following research questions: 

- Which topics are prevailing and which draw the most hate speech in Twitter discussions? 

- How do retweet communities differ in topics they discuss? 

- How do topics evolve through time with respect to the communities and hate speech? 

This work is an extension of our previous research on the evolution of retweet communities (Evkoski et al. 2021a), and identification of the main sources of hate speech (Evkoski et al. 2021c). We illustrate our approach to the evolution of topics, hate speech and communities on an exhaustive set of Slovenian tweets, collected during the 3 year period 2018–2020. In the Methods section we provide a brief overview of the methods used in the previous research, and the topic detection approach used here. The Results and discussion section gives answers to the research questions addressed. In Conclusions we summarize each components of the analysis, and wrap up the analyses of the Slovenian tweets. 

#### **Methods** 

In the paper we apply methods from three research areas that deal with different aspects of data analysis. They are applied to 3 years of Slovenian Twitter data to study the evolution of communities, hate speech and discussion topics through time. We first give an overview of the Twitter data collected, and the roles that different parts of the data have in the analyses (subsection Overview). We then outline individual research methods applied. Network analysis is used to construct retweet networks, detect communities, and study their evolution through time (subsection Evolving retweet communities). Machine learning is applied to train and evaluate a hate speech classification model 

(subsection Hate speech classification). Methods of content analysis are used to detect topics discussed in the tweets (subsection Topic detection). In the next section, Results and discussion, we combine the results of individual methods to reveal some interesting insights gained from the collected Twitter data. 

##### **Overview** 

For this study, we collected a set of almost 13 million Slovenian tweets in the 3 year period, from January 1, 2018 until December 28, 2020. The set represents an exhaustive collection of Twitter activities in Slovenia. The tweets were collected via the public Twitter API, using the TweetCaT tool (Ljubešić et al. 2014). TweetCaT is designed to acquire exhaustive Twitter datasets for less frequent languages, in this case Slovenian. 

Figure 1 shows the timeline of Twitter volumes, the types of hate speech posted, and topics discussed during that period. Table 1 gives a breakdown of the 13-million dataset collected in terms of how different subsets are used in this study. 

All Twitter posts are either original tweets or retweets. In this study we use the retweets to create retweet networks and detect retweet communities. A retweet network comprises a time window of 24 weeks, and adjacent retweet networks are shifted for 1 week. A selection of five retweet networks, with the largest differences in the detected communities, is indicated by vertical bars in Fig. 1 (top chart). See the subsection on Evolving retweet communities for details. 

A large subset of the original tweets is used to manually annotate, train and evaluate hate speech classification models. A machine learning model classifies tweets into four classes: acceptable, inappropriate, offensive, and violent. Inappropriate and violent tweets are relatively rare and cannot be reliably classified. Therefore, for this study, all 

[Gambar: paper/images/Evolution_of_topics_and_hate_speech_in_retweet_networ_8650af/hal-0004-08.png]

**Fig. 1** Three aspects of the Twitter data analysis: Creation of retweet networks at selected timepoints (top), hate speech classification (middle), and topics detected (bottom). (Top) Weekly volume of the Slovenian Twitter data comprises original tweets and retweets collected over the period of 3 years. Vertical bars show five endpoints of automatically selected time windows for retweet networks construction, with weeks labeled as t = 0, 22, 68, 91, 132 . (Middle) Distribution of hate speech classes: fraction of acceptable tweets (green), inappropriate tweets (yellow, barely visible), and offensive tweets (red); violent tweets are not visible due to low volume. (Bottom) Distribution of the six detected topics 

**Table 1** The roles of different subsets of the 2018–2020 Slovenian Twitter dataset 

|**Dataset**|**Period**|**No. of tweets**|**Role**|
|---|---|---|---|
|All tweets|Jan. 2018–Dec. 2020|12,961,136|Collection, hate speech classification and topic<br>detection|
|Original tweets|Jan. 2018–Dec. 2020|8,363,271|Hate speech modeling|
|Retweets|Jan. 2018–Dec. 2020|4,597,865|Network construction and community detection|
|Training set|Dec. 2017–Jan. 2020|50,000|Hate speech model training and cross validation|
|Evaluation set|Feb. 2020–Aug. 2020|10,000|Hate speech model evaluation|

Out of almost 13 million tweets collected, a sample of the original tweets is used for hate speech annotation, training of classification models, and their evaluation. The retweets are used to create retweet networks, and detect communities. All the tweets are automatically classified by the hate speech classification model, and are used to detect topics 

the tweets that are classified as not **acceptable** are jointly classified as **unacceptable** . See the subsection on Hate speech classification for details on the machine learning modelling and extensive evaluations. 

All the original tweets and their retweets are used to detect discussion topics. In general, the number of different topics is not fixed, and a typical tweet discusses several topics. For this study we settled for six most distinguishing topics and assigned one prevailing topic to each tweet. Details are in the Topic detection subsection. 

##### **Evolving retweet communities** 

This subsection briefly summarizes our approach to community evolution in retweet networks, extensively described in Evkoski et al. (2021a). Twitter provides different forms of interactions between the users: follows, mentions, replies, and retweets. A very useful indicator of social ties between the Twitter users are retweets (Cherepnalkoski and Mozetič 2016; Durazzi et al. 2021) since a user typically retweets content that he/she finds interesting or agreeable. When a user retweets a tweet, it is distributed to all of its followers, and the link between the original tweet and the final retweet is retained even when several retweeters are in between. 

##### **_Retweet networks_** 

A retweet network is a directed graph. The nodes are Twitter users and the edges are retweet links between the users. An edge is directed from the user _A_ who posts a tweet to the user _B_ who retweets it. The edge weight is the number of tweets posted by _A_ and retweeted by _B_ . For the whole 3-year period of Slovenian tweets, there are in total 18,821 users (nodes) and 4,597,865 retweets (sum of all the weighted edges). 

We form a sequence of network snapshots, with a sliding window of 1 week, to study the evolution of a retweet network. The snapshots are overlapping, where each snapshot comprises an observation window of 24 weeks (about 6 months). We employ an exponential edge weight decay, with half-time of 4 weeks, to eliminate the effects of the trailing end of a moving network snapshot. This provides a relatively high temporal resolution between subsequent networks, but we later select just the most relevant intermediate timepoints. 

The set of network snapshots thus consists of 133 overlapping observation windows, with temporal delay of 1 week. The snapshots start with a network at t = 0 (January 1, 

2018–June 18, 2018) and end with a network at t = 132 (July 13, 2020–December 28, 2020) (see Fig. 1). 

##### **_Retweet communities_** 

Informally, a network community is a subset of nodes more densely linked between themselves than with the nodes outside the community. A standard community detection method is the Louvain algorithm (Blondel et al. 2008). Louvain finds a partitioning of the network into communities, such that the modularity of the partition is maximized. However, there are several problems with statistical fluctuations and stability of the Louvain results (Fortunato and Hric 2016). The instability is manifested by different results of community detection in the same network, run with different initial seeds. This is due to theoretical issues with modularity maximization, and to heuristic nature of an efficient implementation of the algorithm. 

We address the instability of Louvain by applying the Ensemble Louvain algorithm (Evkoski et al. 2021a). The steps of Ensemble Louvain are the following: 

1. Run several trials of Louvain on the same network (100 trials by default), 

2. Build a new network where a pair of the original nodes is linked if their total Comembership across all the Louvain trials is above a given threshold (90% by default), 

3. Identify the disjoints sets which then represent the detected communities. 

As a result of using Ensemble Louvain, nodes without a clear community membership (i.e., nodes that do not have consistent co-membership across repeated Louvain trials) are isolated and excluded from further analyses. The resulting communities are of approximately the same size as produced by individual Louvain trials, but with drastically improved stability and reproducibility (Evkoski et al. 2021b). 

We run the Ensemble Louvain on all the 133 undirected network snapshots, resulting in 133 network partitions, where the detected communities change through time. 

##### **_Community evolution_** 

The differences between the network partitions are relatively small at weekly resolution. The retweet network communities do not change much at this relatively high time resolution. Selecting a lower time resolution means choosing timepoints which are further apart, and where the network communities exhibit larger differences. 

We formulate the timepoint selection task as follows. Let us assume that the initial and final timepoints are fixed (at t = 0 and t = n ), with the corresponding partitions P0 and Pn , respectively. For a given _k_ , select _k_ intermediate timepoints such that the differences between the corresponding partitions are maximized. We implement a simple heuristic algorithm which finds the _k_ timepoints. The algorithm works top-down and starts with the full, high resolution timeline with n + 1 timepoints, t = 0, 1, . . . , n and corresponding partitions Pt . At each step, it finds a triplet of adjacent partitions Pt−1, Pt , Pt+1 with minimal differences, and then eliminates Pt from the timeline, until only _k_ intermediate partitions are left. 

For our retweet networks, we fix k = 3 , which provides much lower, but still meaningful time resolution. This choice results in a selection of five distinguishing network partitions at timepoints _t_ : 

- t = 0 : January 1, 2018–June 18, 2018, 

- t = 22 : June 4, 2018–November 11, 2018, 

- t = 68 : April 22, 2019–October 7, 2019, 

- t = 91 : September 30, 2019–March 16, 2020, 

- t = 132 : July 13, 2020–December 28, 2020. 

##### **_Community transitions_** 

Communities evolve by new nodes joining, some nodes dropping out, and/or by merging and splitting of communities. In Fig. 2 we visualize the evolution of the retweet communities by a Sankey diagram. At each selected timepoint, we show the top four communities and the membership transitions between them. Note that a relatively large number of Twitter users joined or left the retweet communities between the timepoints during the 2018–2020 period. 

The top four communities are named Left, Right, SDS, and Sports. The names are derived from their most influential users and the contents of tweets they post. The largest three communities are politically oriented, the left leaning Left, the right leaning Right, and the main right-wing government party SDS (Slovenian Democratic Party). The only non-political community is Sports. All the remaining, smaller communities, are represented as Rest. 

##### **Hate speech classification** 

Hate speech classification is approached as a supervised machine learning problem. Supervised machine learning requires a large set of examples labeled for hate speech, and typically involves a considerable initial effort to produce such labeled examples. The labeled examples are then used to train classification models to distinguish between the 

[Gambar: paper/images/Evolution_of_topics_and_hate_speech_in_retweet_networ_8650af/hal-0007-13.png]

<!-- Start of picture text -->
lost<br>Left<br>Right<br>SDS<br>Sports<br>Rest<br>new<br>week<br>0 22 68 91 132<br><!-- End of picture text -->

**Fig. 2** A Sankey diagram showing community membership transitions at the five selected timepoints t = 0, 22, 68, 91, 132 . We focus on four major communities: Left (red), Right (violet), SDS (blue), and Sports (green). The remaining, typically smaller, communities are denoted as Rest. At each timepoint, there are new nodes joining the retweet networks, and lost nodes leaving the networks 

examples of hate and normal speech (Zampieri et al. 2020). It is important to properly evaluate the trained models to asses their applicability and predictive performance on yet unseen examples of (normal or hate) speech. We pay special attention to the evaluation of the trained models, not only by cross validation (on the training set), but also on a separate, out-of-sample evaluation set. More details are provided in Evkoski et al. (2021c). 

##### **_Data annotation_** 

The hate speech annotation schema is adapted from OLID (Zampieri et al. 2019) and FRENK (Ljubešić et al. 2019). The schema distinguishes between four classes of speech on Twitter: 

- Acceptable—normal tweets, not hateful, 

- Inappropriate—tweets contain terms that are obscene or vulgar, but the tweets are not directed at any specific target (a person or a group), 

- Offensive—tweets include offensive generalization, contempt, dehumanization, or indirect offensive remarks, 

- Violent—the author threatens, indulges, desires or calls for physical violence against a target; this also includes tweets calling for, denying or glorifying war crimes and crimes against humanity. 

During the annotation process, and for training the models, all four classes were considered. However, in this paper we take a more abstract view and distinguish just between the normal, **acceptable** speech, and the **unacceptable** speech, i.e., inappropriate, offensive or violent. 

We engaged ten well qualified annotators to label a random sample of the Slovenian tweets. The annotators first underwent a training, and were then asked to label each tweet assigned to them by selecting one of the four classes of speech. Two datasets were labeled: a training and an evaluation set. 

_Training dataset_ The training set was sampled from Twitter data collected before February 2020. 50,000 tweets were selected for manual annotation and training different models. 

_Out-of-sample evaluation dataset_ The independent evaluation set was sampled from data collected between February and August 2020. The evaluation set strictly follows the training set in order to prevent data leakage between the two sets and allow for proper model evaluation. 10,000 tweets were randomly selected for the evaluation dataset. 

Each tweet was labeled twice: in 90% of the cases by two different annotators and in 10% of the cases by the same annotator. The role of multiple annotations is twofold: to control for the quality and to establish the level of difficulty of the task. Hate speech classification is a non-trivial, subjective task, and even highly qualified annotators sometimes disagree. We accept the disagreements and do not try to force a unique, consistent ground truth. Instead, we quantify the level of agreement between the annotators (the self- and the inter-annotator agreements), between the annotators and the models, and then compare if a model comes close to the inter-annotator agreement. 

##### **_Training classification models_** 

Several machine learning algorithms were used to train hate speech classification models. First, three traditional algorithms were applied: Naïve Bayes, Logistic regression, and Support Vector Machine with a linear kernel. Second, deep neural networks, based on the Transformer language models, were applied. We used two multi-lingual language models, based on the BERT architecture (Devlin et al. 2018), the general multi-lingual BERT (mBERT), and the specialized Croatian/Slovenian/ English BERT (cseBERT Ulčar and Robnik-Šikonja 2020). The two language models differ in the number and selection of training languages and corpora on which they were pre-trained. 

An extensive comparison of different classification models was done following the Bayesian approach to significance testing (Benavoli et al. 2017). Two classifiers are considered practically equivalent if the absolute difference of their scores is less than 1%. We consider two classifiers to be significantly different if the fraction of the posterior distribution in the region of practical equivalence is less than 5%. The comparison results show that deep neural networks significantly outperform the three traditional machine learning models. Additionally, language-specific cseBERT significantly outperforms the general multi-lingual mBERT model. Consequently, the cseBERT classification model was used to label all the Slovenian tweets collected in the 3-year period. 

##### **_Evaluation measures and procedures_** 

The training, tuning, and selection of classification models was done by cross validation on the training set. We used blocked 10-fold cross validation for two reasons. First, this method provides realistic estimates of performance on the training set with time-ordered data (Mozetič et al. 2018). Second, by ensuring that both annotations for the same tweet fall into the same fold, we prevent data leakage between the training and test splits in cross validation. An even more realistic estimate of performance on yet unseen data is obtained on the out-of-sample evaluation set. 

There are different evaluation measures, and to get robust estimates, we apply three well-known measures from the fields of inter-rater agreement and machine learning: Krippendorff’s Alpha-reliability, accuracy, and F-score. 

Krippendorff’s Alpha-reliability ( Alpha ) (Krippendorff 2018) was developed to measure the agreement between human annotators, but can also be used to measure the agreement between classification models and a (potentially inconsistent) ground truth. It generalizes several specialized agreement measures, takes ordering of classes into account, and has the agreement by chance as the baseline. 

Accuracy ( Acc ) is the simplest, common measure of performance of models which measures the agreement between the model and the ground truth. Accuracy does not account for the (dis)agreement by chance, nor for the ordering of the values of hate speech classes. Furthermore, it can be deceiving in cases of unbalanced class distribution. 

F-score ( F1 ) is an instance of the well-known effectiveness measure in information retrieval (Van Rijsbergen 1979) and is used in binary classification. In the case 

of multi-class problems, it can be used to measure the performance of the model to identify individual classes. In terms of the annotator agreement, F1(c) is the fraction of equally labeled tweets out of all the tweets with class label _c_ . 

##### **_Evaluation results_** 

Table 2 presents the annotator self-agreement and the inter-annotator agreement on both the training and the evaluation sets. Note that the self-agreement is consistently higher than the inter-annotator agreement, as expected, but is far from perfect. The results for the best performing classification model (cseBERT) are also in Table 2. The F1 scores indicate that acceptable tweets can be classified more reliably than unacceptable tweets. The overall Alpha scores show a drop in performance estimate between the training and evaluation set, as expected. However, note that the level of agreement between the best model and the annotators is very close to the inter-annotator agreement. If one accepts inherent ambiguity of the hate speech classification task, there is very little room for model improvement, without taking additional information into account. 

##### **Topic detection** 

Topic models provide a simple way to analyze large volumes of unlabeled documents, in our case tweets. A “topic” consists of a cluster of words that frequently occur together and represents a content abstraction of a collection of tweets. The goal of topic modelling in this paper is to identify prevailing topics discussed, to see which topics provoke more hate speech, which topics are of interest to different communities, and how specific topics and unacceptable speech evolve through time. 

Topic models (Steyvers and Griffiths 2007) assume that tweets contain a mixture of topics, where a topic is a probability distribution over words. A topic model is a generative model: it specifies a probabilistic procedure by which tweets can be generated. To construct a new tweet, one chooses a distribution over topics. Then, for each word in that tweet, one chooses a topic at random according to that distribution, and picks a word from that topic. Standard statistical techniques are then used to invert this process, inferring the set of topics that were responsible for generating a collection of tweets. 

**Table 2** The annotator agreement and the model performance 

||**No. of tweets**|**Overall**||**Acceptable**|**Unacceptable**|
|---|---|---|---|---|---|
|||**Alpha**|**Acc**|**F1**(**A**)|**F1(U)**|
|Self-agreement|5981|0.79|0.88|0.92|0.87|
|Inter-annotator agreement|53,831|0.60|0.79|0.85|0.75|
|Classification model||||||
|Training set|50,000|0.61|0.80|0.85|0.77|
|Evaluation set|10,000|0.57|0.80|0.86|0.71|

Three measures are used: ordinal Krippendorff’s Alpha , accuracy ( Acc ), and F1 for the classes of acceptable (A) and unacceptable (U) tweets. The first line is the self-agreement of individual annotators, and the second line is the interannotator agreement between different annotators. The last two lines are the evaluation results of the model, on the training set (by cross validation) and on the out-of-sample evaluation set, respectively. Note that the model performance is comparable to the inter-annotator agreement 

Previous research (Martin and Johnson 2015), as well as our own experience, show that topics are more coherent if topic modelling is run over sequences of lemmas of nouns. We adopt this approach and represent each tweet as a sequence of lemmas of nouns occurring in that tweet. To obtain lemmas and part-of-speech tags, we process the Slovenian Twitter corpus with the CLASSLA pipeline (Ljubešić and Dobrovoljc 2019). The pipeline consists of a Bi-LSTM (Bidirectional Long Short-Term Memory) tagger and a LSTM sequence-to-sequence lemmatizer. We use models that were trained on a combination of standard and non-standard texts, and were additionally augmented for missing diacritics. These models are well suited to deal with language variability and non-standard language used in social media, and are therefore appropriate for our Twitter corpus. The topic detection was implemented by applying the MALLET toolkit (McCallum 2002). MALLET was ran for the default 1000 iterations with the suggested hyperparameter optimization every 10 iterations. 

#### **Results and discussion** 

In this section we combine the results of individual methods applied to the Slovenian Twitter dataset 2018–2020. In subsection Topics and unacceptable tweets we show the major topics detected and the shares of unacceptable tweets in each of them. We then quantify the differences between the top retweet communities in terms of the topics they discuss, and how stable they are through time (subsection Communities and topics). In subsection Evolution of offensive topics we focus on the three prevailing topics, and show the evolution of acceptable and unacceptable tweets posted by the top communities. 

##### **Topics and unacceptable tweets** 

The topic detection method we apply requires to set the number of topics in advance. We experimented with different preset values to find an appropriate level of detail where no obvious topics are neither merged nor split across multiple topics. This experiment resulted in six topics, each defined by a probability distribution over constituent words. In general, a tweet discusses several topics with different probabilities. For easier interpretation of the results, we selected just the most probable topic assigned to each tweet. 

A topic is defined by the probability distribution over words, and we provide the top most probable words for each topic. Each topic is assigned a shorthand label to adequately characterize it and to facilitate further analyses. We assigned the topic labels manually, on the basis of the most probable words, and by inspecting several tweets for each topic. The six detected topics are listed below: 

- **local** Ljubljana, year, price, municipality, road, city, Slovenia, car, water, vehicle, center, Maribor, Euro, apartment, shop, house, registration, firefighter, mayor; 

- **sports** match, year, Slovenia, show, win, season, movie, team, book, city, Ljubljana, league, Maribor, award, interview, concert, weekend, game; 

- **health** measure, human, mask, virus, government, epidemic, Slovenia, infection, country, coronavirus, doctor, week, health, number, case, work, life, help, school; 

- **family** child, year, human, school, life, woman, head, hand, parent, world, thank you, man, word, language, end, thing, mother, book, family; 

**Table 3** Distribution of hate speech classes and subclasses, and detected topics across the complete 2018–2020 Slovenian Twitter dataset 

|**Hate speech**||||||**Topics**||
|---|---|---|---|---|---|---|---|
|Acceptable||75%||||Local|12.5%|
|||||||Sports|12.3%|
|Unacceptable:||25%||||Health|14.0%|
|Inappropriate||||0.84%||Family|17.1%|
|Offensive||||24.14%||Politics|22.9%|
|Violent||||0.12%||Ideology|21.2%|
|80%<br>100%|||**To**|**pics**||||
|40%<br>60%<br>Share of tweets||||||Acceptable<br>Unacceptable<br>Tweets:||
|0%<br>20%|**local**|**sports**|**health**|**family**|**politics**|**ideology**||

[Gambar: paper/images/Evolution_of_topics_and_hate_speech_in_retweet_networ_8650af/hal-0012-04.png]

<!-- Start of picture text -->
Fig. 3  Shares of unacceptable tweets for different topics<br><!-- End of picture text -->

- **politics** government, party, state, year, money, Slovenia, minister, media, president, election, work, salary, law, parliament member, human, Janša, Šarec, court, politics; 

- **ideology** Slovenia, country, human, year, Slovenian, nation, border, migrant, war, communist, government, Europe, Janša, power, army, world, media, justice, leftist. 

In Table 3 we summarize the distribution of hate speech and detected topics across the complete set of almost 13 million Slovenian tweets. The distribution of hate speech classes shows that inappropriate and violent tweets are rare. This justifies our decision to merge all the tweets labeled by the model as not acceptable into a single class of unacceptable tweets. The unacceptable tweets, predominantly offensive, account for a quarter of all the original and retweeted tweets. The topics detected are much more evenly distributed, but we can observe that politics and ideology are prevailing, accounting for almost 45% of all the tweets. 

Figure 3 shows the shares of unacceptable tweets for different topics. The two dominant topics, politics and ideology, also exhibit the highest share of unacceptable tweets, between 30 and 40%. Interestingly, the topic of sports, which often triggers passionate cheering and heated debates between the fans, shows a very low level of unacceptable tweets, about 10% only. 

[Gambar: paper/images/Evolution_of_topics_and_hate_speech_in_retweet_networ_8650af/hal-0013-02.png]

<!-- Start of picture text -->
Communities<br>60%<br>Topic:<br>50%<br>40%<br>30%<br>20%<br>10%<br>Left Right SDS Sports<br>Share of tweets<br><!-- End of picture text -->

**Fig. 4** Cumulative topic distribution for the four major communities: Left, Right, SDS, and Sports. Darker areas represent fractions of unacceptable tweets in individual topics 

##### **Communities and topics** 

In this subsection we turn attention to the topic distribution per community. We focus just on the top four communities, already identified in Fig. 2: Left, Right, SDS, and Sports. Figure 4 shows the cumulative topic distribution for the four major communities. The Right and SDS communities are similar as they both favor topics of politics and ideology. These two topics represent more that 50% of their original tweets or retweets. On the other hand, the Left community is more balanced in terms of its topic distribution, with slight preference for the family topic. The Sports community represents another extreme, with almost 60% of its tweets and retweets about sports, and a low level of interest in the other topics. 

Figure 4 also shows fractions of unacceptable tweets per community and topic. The Sports community posts almost exclusively acceptable tweets. On the other hand, the political Right community posts about one half of its tweets, on the topics of politics and ideology, as unacceptable. The governmental SDS posts about one third of its tweets, on the topics of politics and ideology, as unacceptable. The political Left, in opposition to the right-wing government, is more modest, but it also posts the largest fraction of unacceptable tweets on the topics of politics and ideology. A detailed analysis of the distribution of hate speech between the communities and different types of Twitter users, regardless of topics, is discussed in Evkoski et al. (2021c). 

If one wants to compare communities in terms of their topic distributions, between themselves and through time, one needs to quantify the similarities between distributions. A suitable measure of the similarity between two probability distributions, _P_ and _Q_ , is defined by the Jensen–Shannon divergence ( JSD ) (Lin 1991): 

[Gambar: paper/images/Evolution_of_topics_and_hate_speech_in_retweet_networ_8650af/hal-0013-08.png]

where _M_ is the average of the two distributions: 

[Gambar: paper/images/Evolution_of_topics_and_hate_speech_in_retweet_networ_8650af/hal-0014-02.png]

<!-- Start of picture text -->
M = 1<br>2 (P + Q).<br><!-- End of picture text -->

JSD is defined in terms of the Kullback–Leibler divergence ( KLD ) (Kullback and Leibler 1951): 

[Gambar: paper/images/Evolution_of_topics_and_hate_speech_in_retweet_networ_8650af/hal-0014-04.png]

The square root of JSD , which makes the measure a metric, is known as Jensen–Shannon distance ( JS ) (Endres and Schindelin 2003): 

[Gambar: paper/images/Evolution_of_topics_and_hate_speech_in_retweet_networ_8650af/hal-0014-06.png]

JS(P ∥ Q) of 0 indicates that _P_ and _Q_ are identical distributions, while values close to 1 indicate very different distributions. 

Let Ct denote a probability distribution of topics in tweets posted by the community _C_ , at timepoint _t_ . We denote by C∪ a cumulative distribution of topics in all the tweets by _C_ across the five timepoints t = 0, 22, 68, 91, 132 . We can compare how the topic distribution in a community _C_ changes over time by computing the distances between subsequent timepoints JS(Ct � Ct+1) , or the distances of individual timepoints to the cumulative distribution JS(Ct � C∪) . We can also compare the differences between pairs of communities _Ci_ and _Cj_ by computing the distance between their cumulative distributions JS(Ci∪ � Cj∪). 

Results with the differences in topic distributions are in Table 4. The left-hand side of the table shows that for individual communities, topic distribution does not change much over time. The table gives the distances to the cumulative distribution, but the distances between subsequent timepoints are similarly low. We only observe some change in topic distribution for SDS (bold numbers on the left-hand side of Table 4), from the initial timepoints, when the party was in opposition, to the final timepoints, when SDS became the main government party. 

The right-hand side of Table 4 gives pairwise distances between different communities. The results show that the Right and SDS communities are the most similar to each other, which corroborates the visual impression from Fig. 4. Both, Right and SDS, are some distance from the Left community (bold numbers on the right-hand side of Table 4). As 

**Table 4** Differences in topic distributions in terms of Jensen–Shannon distance ( JS) 

||**Timepoi**<br>|**nt**_t_<br>||||**Comm**<br>|**unity**<br>|||
|---|---|---|---|---|---|---|---|---|---|
|**Community**|**0**|**22**|**68**|**91**|**132**|**Left**|**Right**|**SDS**|**Sports**|
|Left|0.052|0.051|0.060|0.008|0.057|0.0|**0.146**|**0.172**|_0.406_|
|Right|0.051|0.047|0.049|0.019|0.034|–|0.0|0.092|_0.481_|
|SDS|**0.101**|**0.114**|0.091|0.028|0.044|–|–|0.0|_0.482_|
|Sports|0.074|0.020|0.036|0.087|0.082|–|–|–|0.0|

The left-hand side of the table shows the JS distances for each community _C_ , between its cumulative distribution C∪ and individual timepoints Ct , JS(Ct � C∪) . The right-hand side is a symmetrical matrix, with the JS distances between the cumulative distributions for all pairs _i_ , _j_ of communities, JS(Ci∪ � Cj∪) . In bold are the JS distances 0.1 < JS ≤ 0.4 , and in italics 0.4 < JS 

expected, the Sports community is considerably different from the other three in terms of the topic distribution (numbers in italics on the right-hand side of Table 4). 

Similarities between the communities in terms of topic distributions are consistent with the formation of super-communities. A super-community is a set of communities that are densely linked together by the external influence links, i.e., retweets (Evkoski et al. 2021a). In our case, Right and SDS (with other smaller communities) form the right-wing super-community, Left (with other smaller communities) is part of the leftwing super community, and Sports is isolated in its own super-community. This formation of super-communities closely matches the similarities in terms of JS distances. We find it interesting that two different methods, super-community formation and topic detection, yield very similar results. In fact, it is surprising that some detected communities (such as Right and SDS) exhibit higher similarities in terms of their topic distribution than in terms of their membership. 

##### **Evolution of offensive topics** 

In this subsection we focus just on the top three largest, political communities: Left, Right, and SDS. The goal is to show the evolution of the most interesting topics through time. We pinpoint the differences between the acceptable and unacceptable (predominantly offensive) tweets posted by the three communities. 

The three communities are very different in size and in their Twitter activities. Figure 5 (left panel) shows how the membership (the number of Twitter users) changed through the 3-year period, 2018–2020. We see that the Left is considerably larger than the right-wing communities, Right and SDS, and that its membership is gradually increasing. On the other hand, the sizes of the Right and SDS communities considerably increased after the right-wing government was formed (in March 2020, timepoints t = 91, 132 ). Even more drastic is the increase in the number of tweets posted and retweeted (Fig. 5, right panel), corresponding to the change of government and the emergence of the Covid-19 pandemic. In the last period ( t = 132 ) the Right even surpassed the Left community, despite the fact that it is considerably smaller. The governmental SDS, which was barely active when in opposition (timepoints t = 0, 22, 68 ) shows a five-fold increase in the Twitter activities during the last period. This is consistent with the observed smaller size and higher activities of the 

[Gambar: paper/images/Evolution_of_topics_and_hate_speech_in_retweet_networ_8650af/hal-0015-07.png]

<!-- Start of picture text -->
Size Tweets<br>5.000 1.400.000<br>1.200.000<br>4.000 Community:<br>1.000.000 Left<br>3.000<br>800.000 Right<br>2.000 600.000 SDS<br>400.000<br>1.000<br>200.000<br>0 0<br>0 22 68 91 132 0 22 68 91 132 week<br><!-- End of picture text -->

**Fig. 5** Evolution of the community size and the number of tweets posted and retweeted for the three major communities: Left (red), Right (violet), and SDS (blue). The x-axis are the five timepoints at weeks t = 0, 22, 68, 91, 132 

[Gambar: paper/images/Evolution_of_topics_and_hate_speech_in_retweet_networ_8650af/hal-0016-02.png]

<!-- Start of picture text -->
Politics & Ideology<br>50%<br>40%<br>Community tweets:<br>30% Left acceptable<br>Left unacceptable<br>Right acceptable<br>20% Right unacceptable<br>SDS acceptable<br>SDS unacceptable<br>10%<br>0%<br>0 22 68 91 132 week<br><!-- End of picture text -->

**Fig. 6** Evolution of the two topics merged, politics and ideology, for the three major communities: Left (red), Right (violet), and SDS (blue). Solid lines represent acceptable tweets, and dashed lines correspond to unacceptable tweets. The y-axis represents percentages of tweets with a topic of politics or ideology out of all the tweets posted or retweeted by a community. The x-axis are the five timepoints at weeks t = 0, 22, 68, 91, 132 

[Gambar: paper/images/Evolution_of_topics_and_hate_speech_in_retweet_networ_8650af/hal-0016-04.png]

<!-- Start of picture text -->
Health<br>25%<br>20%<br>15% Community tweets:<br>Left acceptable<br>Left unacceptable<br>10% Right acceptable<br>Right unacceptable<br>SDS acceptable<br>5% SDS unacceptable<br>0%<br>0 22 68 91 132 week<br><!-- End of picture text -->

**Fig. 7** Evolution of the health topic, including the Covid-19 pandemic, for the three major communities: Left (red), Right (violet), and SDS (blue). Solid lines represent acceptable tweets, and dashed lines correspond to unacceptable tweets. The y-axis represents percentages of tweets with a topic of health out of all the tweets posted or retweeted by a community. Note that the range of the y-axis here is half the range of the y-axis in Fig. 6. The x-axis are the five timepoints at weeks t = 0, 22, 68, 91, 132 

right-wing parties in the European Parliament (Cherepnalkoski et al. 2016), and the Leave proponents during the Brexit referendum (Grčar et al. 2017). 

Out of the six topics detected, we first consider the two prevailing topics, politics and ideology, taken together. Figure 6 shows the evolution of the two topics through the 3-year period. For the selected communities, Left, Right and SDS, the percentages of acceptable (solid lines) and unacceptable (dashed lines) tweets are given. For all three communities, the fractions of acceptable tweets are decreasing, while the unacceptable tweets are increasing. We speculate that this is due to the change of the government from the left-wing to the right-wing, and increased political polarization in the last period (after March 2020, timepoints t = 91, 132 ). Taken all tweets together, 

throughout the 3-year period, Right and SDS post more than 50% of their tweets on politics and ideology, and Left is approaching 40%. 

The change of the government in Slovenia in 2020 coincides with the emergence of the Covid-19 pandemic. In Fig. 7 we show the evolution of the health topic which also covers the pandemic-related issues (keywords: mask, virus, epidemic, infection, coronavirus, ...). The figure shows a considerable increase in the Twitter activities at the last two timepoints (after March 2020, t = 91, 132 ). The most pronounced is the increase for the SDS community which corresponds to the main party in the right-wing government, and which undertook major activities during the pandemic. However, the overall volume is still much lower in comparison to the topics of politics and ideology (less than 20%). Note that the range of the y-axis in Fig. 7 is only half the range of the y-axis in Fig. 6. 

In contrast to the politics and ideology, the health topic draws relatively low number of unacceptable tweets. However, as the pandemic progressed, and increasingly more unpopular public measures were taken, so has the volume of unacceptable tweets increased. 

#### **Conclusions** 

This paper concludes a trilogy on the analysis of a comprehensive Slovenian Twitter data corpus, from the 2018–2020 period. In the first part (Evkoski et al. 2021a) we propose methods to study the evolution of retweet communities through time. We developed an extension of the Louvain community detection algorithm, Ensemble Louvain, to improve the stability of the detected communities, which is important in time-changing networks (Evkoski et al. 2021b). We found that in our data retweet communities change relatively slowly, and we speculate that the time window snapshots can be taken further apart, in the order of months, not weeks. We also proposed several measures of influence, and demonstrated that external retweet influence links similar communities into super-communities. The detected super-communities show clear signs of increasing political polarization in Slovenia in the years 2018–2020. 

The second part of the trilogy (Evkoski et al. 2021c) introduces an analysis of hate speech in Twitter posts. We developed a state-of-the-art hate speech classification model with the performance close to the human annotators. We found that communities which form the same super-community can be very different in the amount of hate tweets they post. We identified a single right-wing retweet community which posts a disproportional amount of unacceptable tweets with respect to its size. We also found that the main source of unacceptable tweets are personal Twitter accounts, which were either anonymous or suspended during the 3-year period. 

In the current paper we add another aspect to the analysis, namely topic detection. We confirm what was already indicated before, that politics and ideology are the prevailing topics during the years 2018–2020. These two topics also draw the highest proportion of unacceptable tweets. Interestingly, distribution of topics discussed by individual communities shows high similarity between the communities which form the same supercommunity. On one hand, we find high similarity between the communities by means of external retweet influence links and topics they discuss. On the other hand, they are very different in the amount of hate speech produced. This also indicates that community 

membership can be a useful additional feature if one wants to improve the hate speech classification models. 

In our case, the performance of the binary classification model, acceptable vs. unacceptable tweets, is already close to the inter-annotator agreement. Our results are comparable to the performance of models on similarly subjective and difficult tasks, on different social media platforms (Twitter, Facebook, YouTube comments) and in other languages (Zollo et al. 2015; Mozetič et al. 2016; Cinelli et al. 2021). However, the performance can be improved if user-related context is taken into account (Gao and Huang 2017; Fehn Unsvåg and Gambäck 2018). Previous works (Mishra et al. 2019; Mosca et al. 2021), as well as our results, indicate that combining community information with textual information can considerably improve the hate speech classification models. 

###### **Abbreviations** 

_Acc_ : Accuracy; _Alpha_ : Krippendorff’s Alpha-reliability; _F_ 1: F-score; _JSD_ : Jensen–Shannon divergence; _JS_ : Jensen–Shannon distance; _KLD_ : Kullback–Leibler divergence; LSTM: Long short-term memory neural network; SDS: A community denoting Slovenian democratic party. 

###### **Acknowledgements** 

Not applicable. 

###### **Authors’ contributions** 

BE constructed the retweet networks, implemented the Ensemble Louvain algorithm, and performed most of the experiments. NL collected the Twitter data and implemented the topic detection method. AP implemented and evaluated the hate speech classification models. IM wrote the initial draft of the paper. PKN supervised the work. All the authors analyzed the results, contributed to, read, and approved the final manuscript. 

###### **Funding** 

The authors acknowledge financial support from the Slovenian Research Agency (research core Funding No. P2-103 and P6-0411), the Slovenian Research Agency and the Flemish Research Foundation bilateral research project LiLaH (Grant Nos. ARRS-N6-0099 and FWO-G070619N), and the European Union’s Rights, Equality and Citizenship Programme (2014–2020) project IMSyPP (Grant No. 875263). The European Commission’s support for the production of this publication does not constitute an endorsement of the contents, which reflect the views only of the authors, and the Commission cannot be held responsible for any use which may be made of the information contained therein. 

###### **Data availability** 

The Slovenian Twitter dataset 2018–2020, with retweet links and assigned hate speech class, is available at a public language resource repository clarin.si at https:// hdl. handle. net/ 11356/ 1423. 

###### **Code availability** 

The code used to implement the Ensemble Louvain algorithm is available at the Github repository at https:// github. com/ boevk oski/ ensem ble- louva in. git. 

###### **Model availability** 

The model for hate speech classification of Slovenian tweets is available at a public language models repository Huggingface at https:// huggi ngface. co/ IMSyPP/ hate_ speech_ slo. 

##### **Declarations** 

###### **Competing interests** 

The authors declare that they have no competing interests. 

###### **Author details** 

1 Department of Knowledge Technologies, Jozef Stefan Institute, Ljubljana, Slovenia. 2 Jozef Stefan International Postgraduate School, Ljubljana, Slovenia.<sup>3</sup> Faculty of Information and Communication Sciences, University of Ljubljana, Ljubljana, Slovenia.<sup>4</sup> Central European University, Vienna, Austria. 

Received: 9 October 2021   Accepted: 10 December 2021 

[Gambar: paper/images/Evolution_of_topics_and_hate_speech_in_retweet_networ_8650af/hal-0018-24.png]
