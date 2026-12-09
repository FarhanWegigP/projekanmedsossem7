---
sumber: paper\A Closer Look at Classification Evaluation Metrics and a Critical Reflection of Common Evaluation Practice.pdf
doi: 10.1162/tacl_a_00675
---

# A Closer Look at Classification Evaluation Metrics and a Critical Reflection of Common Evaluation Practice 

Juri Opitz 

University of Zurich, Switzerland 

opitz.sci@gmail.com 

## Abstract 

Classification systems are evaluated in a countless number of papers. However, we find that evaluation practice is often nebulous. Frequently, metrics are selected without arguments, and blurry terminology invites misconceptions. For instance, many works use so-called ‘macro’ metrics to rank systems (e.g., ‘macro F1’) but do not clearly specify what they would expect from such a ‘macro’ metric. This is problematic, since picking a metric can affect research findings and thus any clarity in the process should be maximized. Starting from the intuitive concepts of _bias_ and _prevalence_ , we perform an analysis of common evaluation metrics. The analysis helps us understand the metrics’ underlying properties, and how they align with expectations as found expressed in papers. Then we reflect on the practical situation in the field, and survey evaluation practice in recent shared tasks. We find that metric selection is often not supported with convincing arguments, an issue that can make a system ranking seem arbitrary. Our work aims at providing overview and guidance for more informed and transparent metric selection, fostering meaningful evaluation. 

## 1 Introduction 

Classification evaluation is ubiquitous: We have a system that predicts some classes of interest (aka classifier) and want to assess its prediction skill. We study a widespread and seemingly clear-cut setup of multi-class evaluation, where we compare a classifier’s predictions against reference labels in two steps. First, we construct a _confusion matrix_ that has a designated dimension for each possible prediction/label combination. Second, an aggregate statistic, which we denote as _metric_ , summarizes the confusion matrix as a single number. 

Already from this it would follow that ‘the perfect’ metric can’t exist, since important infor- 

mation is bound to get lost when reducing the confusion matrix to a single dimension. Still, we require a metric to rank and select classifiers, and thus it should characterize a classifier’s ‘skill’ or ‘performance’ as well as possible. But exactly what is ‘performance’ and how should we measure it? Such questions do not seem to arise (as much) in other ‘performance’ measurements that are known to humans. For example, a marathon’s result derives from a clear and broadly accepted criterion (time over distance) that can be measured with validated instruments (a clock). However, in machine learning, criterion and instrument are often less clear and lie entangled in the term ‘metric’. 

Since metric selection can influence which system we consider better or worse in a task, one would think that metrics are selected with great care. But when searching through papers for reasons that would support a particular metric choice, we mostly (at best) find only weak or indirect arguments. For example, it is observed (Table 1<sup>1</sup> ) that ‘labels are imbalanced’ or it is wished for that ‘all class labels have equal weight’. These perceived problems or needs are then often supposedly addressed with a ‘macro’ metric (Table 1). 

However, what is meant with phrases like ‘imbalanced data’ or ‘macro’ is rarely made explicit, and how the metrics that are then selected in this context are actually addressing a perceived ‘imbalance’ is unclear. According to a word etymology, evaluation with a ‘macro’ metric may involve the expectation that we are told a _bigger picture_ of classifier capability (Greek: makr´os, ‘long/large’), whereas a smaller picture (Greek: mikr´os, ‘small’) would perhaps bind the assessment to a more local context. Regardless of such 

> 1Example excerpts are taken from Van Hee et al. (2018); Barbieri et al. (2018); Zampieri et al. (2019); Dimitrov et al. (2021); Ding et al. (2020); Yi et al. (2019); Xing et al. (2020); Ke et al. (2021); Wu et al. (2023). 

|metric|cited motivation/argument|
|---|---|
|macro F1<br>macro P/R/F1|‘‘macro-averaging (...) implies that all class<br>labels have equal weight in the final score’’<br>‘‘because (...) skewed distribution<br>of the label set’’|
|macro F1|‘‘Given the strong imbalance between the<br>number of instances in the different classes’’|
|Accuracy, macro F1|‘‘the labels are imbalanced’’|
|MCC|‘‘balanced measurement when the classes<br>are of very different sizes’’|
|MCC, F1|‘‘(...) imbalanced data (...)’’|
|macro F1|‘‘(...) imbalanced classes (...) introduce<br>biases on accuracy’’|
|macro F1|‘‘due to the imbalanced dataset’’|

Table 1: Typical comments that intend to motivate metric selection. MCC: _Matthews Correlation Coefficient_ . 

musings, it is clear that blurry terminology in the context of classifier evaluation can lead to results that may be misconceived by readers and authors alike. 

This paper aims to serve as a handy reference for anyone who wishes to better understand classification evaluation, how evaluation metrics align with expectations expressed in papers, and how we might construct an individual case for (or against) selecting a particular evaluation metric. 

Paper Outline. After introducing _Preliminaries_ ( _§_ 2) and five _Metric Properties_ ( _§_ 3), we conduct a thorough _Metric Analysis_ ( _§_ 4) of common classification measures: ‘Accuracy’ ( _§_ 4.1), ‘Macro Recall and Precision’ ( _§_ 4.2, _§_ 4.3), two different ‘Macro F1’ ( _§_ 4.4, _§_ 4.5), ‘Weighted F1’ ( _§_ 4.6), as well as ‘Kappa’ and ‘Matthews Correlation Coefficient (MCC)’ in _§_ 4.7. We then show how to create simple but meaningful _Metric Variants_ ( _§_ 5). We wrap up the theoretical part with a _Discussion_ ( _§_ 6) that includes a short _Summary_ ( _§_ 6.1) of our main analysis results in Table 5. Next we study _Metric Selection in Shared Tasks_ ( _§_ 7) and give _Recommendations_ ( _§_ 8). Finally, we contextualize our work against some _Background and Related Work_ ( _§_ 9), and finish with _Conclusions_ ( _§_ 10). 

_i ∧ s_ 2 = _j}|_ .<sup>2</sup> We omit superscripts whenever possible. So generally, _mi,j_ contains the mass of events where the classifier predicts _i_ , and the true label is _j_ . That is, on the diagonal of the matrix lies the mass of correct predictions, and all other fields indicate the mass of specific errors. A _metric_ : R<sup>_n_</sup> _≥_<sup>_×_</sup> 0<sup>_n_</sup> _→_ ( _−∞,_ 1] then allows us to order confusion matrices, respectively, rank classifiers (bounds are chosen for convenience). We say that (for a data set _S_ ) a classifier _f_ is better than (or preferable to) a classifier _g_ iff _metric_ ( _m_<sup>_f,S_</sup> ) _> metric_ ( _m_<sup>_g,S_</sup> ), i.e., a higher score indicates a better classifier. 

Let us now define five basic quantities: 

Class _Bias_ , _Prevalence_ and _Correct_ are given as 

[Gambar: paper/images/A_Closer_Look_at_Classification_Evaluation_Metrics_an_23b983/hal-0002-08.png]

<!-- Start of picture text -->
bias ( i ) = � mi,x prevalence ( i ) = � mx,i<br>x x<br>correct ( i ) =  mi,i.<br><!-- End of picture text -->

Class Precision. _Pi_ is the precision for class _i_ : 

[Gambar: paper/images/A_Closer_Look_at_Classification_Evaluation_Metrics_an_23b983/hal-0002-10.png]

<!-- Start of picture text -->
Pi = correct ( i ) ≈P ( c  =  i|f → i ) . (1)<br>bias ( i )<br><!-- End of picture text -->

It approximates the probability of observing a correct class given a specific prediction. 

Class Recall. _Ri_ denotes the recall for class _i_ , 

[Gambar: paper/images/A_Closer_Look_at_Classification_Evaluation_Metrics_an_23b983/hal-0002-13.png]

<!-- Start of picture text -->
correct ( i )<br>Ri = prevalence ( i ) ≈P ( f → i|c  =  i ) , (2)<br><!-- End of picture text -->

that approximates the probability of observing a correct prediction given an input of a certain class. 

## 3 Defining Metric Properties 

To understand and distinguish metrics in more precise ways, we define five metric properties: _Monotonicity_ , _class sensitivity_ , _class decomposability_ , _prevalence invariance,_ and _chance correction_ . 

## 2 Preliminaries 

### 3.1 Monotonicity (PI) 

We introduce a set of intuitive concepts as a basis. 

_Classifier_ , _Confusion Matrix_ , and _Metric_ . For any classifier _f_ : _D → C_ = _{_ 1 _, . . . , n}_ and finite set _S ⊆ D × C_ , let _m_<sup>_f,S_</sup> _∈_ R<sup>_n_</sup> _≥_<sup>_×_</sup> 0<sup>_n_</sup> be a confusion matrix where _m_<sup>_f,S_</sup> _ij_ = _|{s ∈ S | f_ ( _s_ 1) = 

Take a classifier that receives an input. If the prediction is correct, we would naturally expect that the evaluation score does not decrease, and 

2We use R (instead of N) to allow for cases where matrix fields contain, e.g., ratios, or accumulated ‘soft’ scores. 

if it is wrong, the evaluation score should not increase. We cast this clear expectation into 

Property I (Monotonicity). _A metric has PI iff:_ 

[Gambar: paper/images/A_Closer_Look_at_Classification_Evaluation_Metrics_an_23b983/hal-0003-02.png]

<!-- Start of picture text -->
∀m  : ∂metric ( m ) ≥ 0  ⇐ =  i  =  j (3)<br>∂mi,j � ≤ 0  ⇐ =  i̸  =  j,<br><!-- End of picture text -->

i.e., diagonal fields of the confusion matrix (correct mass) should yield a non-negative ‘gradient’ in the metric, while for all other fields (containing error mass) it should be non-positive. PI assumes differentiability of a metric, but it can be simply extended to the discrete case.<sup>3</sup> 

### 3.2 Macro Metrics Are Class-sensitive (PII) 

A ‘macro’ metric needs to be sensitive to classes, or else it could not yield a ‘balanced measurement’ for ‘classes having different sizes’ (c.f. Table 1). By contrast, a ‘micro’ metric should care only about whether predictions are wrong or right, which would bind its score more to a local context of a specific data set and its class distribution. This means for macro metrics that they should possess 

Property II (Class sensitivity). _PII is given iff ∃m ∈_ R<sup>_|_</sup> _≥_<sup>_C_</sup> 0<sup>_|×|C|_</sup> _with ∂metric∂mi,i_ <u>(</u> _m_ <u>)</u> = _∂metric∂mj,j_ <u>(</u> _m_ <u>)</u> _,_ ( _i, j_ ) _∈ C_<sup>2</sup> _or ∂metric_ <u>(</u> _m_ <u>)</u> = _∂metric_ <u>(</u> _m_ <u>)</u> _, ∂mi,j ∂mk,l_ ( _i, j, k, l_ ) _∈ C_<sup>4</sup> _, i̸_ = _j, k̸_ = _l._<sup>4</sup> 

A metric without PII is not a macro metric. 

### 3.3 Macro Average: Mean Over Classes (PIII) 

‘Macro’ metrics are sometimes named ‘macroaverage’ metrics. This suggests that they may be perceived as an average over classes. We introduce 

Property III (Class decomposability). _A ‘macroaverage’ metric can be stated as_ 

[Gambar: paper/images/A_Closer_Look_at_Classification_Evaluation_Metrics_an_23b983/hal-0003-11.png]

> 3Assume any data set _S_ and split _S′, S′′, S′′′_ s.t. _S′ ∪ S′′ ∪ S_<sup>_′′′_</sup> = _S_ and _|S_<sup>_′′_</sup> = _{_ ( _x, y_ ) _}|_ = 1. Then for any classifier _f_ we want to ensure _f_ ( _x_ ) = _y_ = _⇒ metric_ ( _m_<sup>_f,S′∪S′′_</sup> ) _≥ metric_ ( _m_<sup>_f,S′_</sup> ), else _metric_ ( _m_<sup>_f,S′∪S′′_</sup> ) _≤ metric_ ( _m_<sup>_f,S′_</sup> ). 

> 4Discrete case: Assume any data set _S_ and split _S_<sup>_′_</sup> _, S_<sup>_′′_</sup> _, S_<sup>_′′′_</sup> _, S_<sup>_′′′′_</sup> s.t. _S_<sup>_′_</sup> _∪ S_<sup>_′′_</sup> _∪ S_<sup>_′′′_</sup> _∪ S_<sup>_′′′′_</sup> = _S_ and _|S_<sup>_′′_</sup> = _{_ ( _x, y_ ) _}|_ = _|S_<sup>_′′′_</sup> = _{_ ( _w, z_ ) _}|_ = 1. Then _metric_ is not a ‘micro’ metric if there is any _f_ with [ _f_ ( _x_ ) = _y ∧ f_ ( _w_ ) = _z_ ] _∨_ [ _f_ ( _x_ ) _̸_ = _y ∧ f_ ( _w_ ) _̸_ = _z_ ] and _metric_ ( _m_<sup>_f,S′∪S′′_</sup> ) _̸_ = _metric_ ( _m_<sup>_f,S′∪S′′′_</sup> ). 

|||_c_=|
|---|---|---|
|||x<br>y|
|_→_|x|15<br>5|
|_f _|y|10<br>10|

Table 2: Class _y_ occurs 15 times. 

i.e., as an unweighted mean over class-specific scores from inputs examples related to a specific class ( _c_ = _i ∨ f → i_ ). For example, later we will see that ‘macro F1’ is a specific parameterization of Eq. 4. 

### 3.4 Strictly ‘‘Treat All Classes Equally’’ (PIV) 

A common argument for using metrics other than the ratio of correct predictions is that we want to ‘not neglect _rare_ classes’ and ‘show classifier performance _equally_ [w.r.t.] all classes’.<sup>5</sup> 

Nicely, with the assumption of class prevalence being the only important difference across data sets, we could then even say that classifier _f_ is _generally_ better than (or preferable to) _g_ iff _metric_ ( _m_<sup>_f_</sup> ) _> metric_ ( _m_<sup>_g_</sup> ), further disentangling a classifier comparison from a specific data set. At first glance, PIII seems to capture this wish already, by virtue of an _unweighted mean_ over classes. However, the score w.r.t. one class is still influenced by the prevalence of other classes, and thus the result of the mean can change in non-transparent ways if class frequency is varied. 

Therefore it makes sense to define such an expectation (‘treat all classes equally’) more strictly. We simulate different class prevalences with a 

Prevalence Scaling. We can use a diagonal prevalence scaling matrix _λ_ to set 

[Gambar: paper/images/A_Closer_Look_at_Classification_Evaluation_Metrics_an_23b983/hal-0003-21.png]

<!-- Start of picture text -->
m ′ =  mλ. (5)<br><!-- End of picture text -->

By scaling a column _i_ with _λii_ , we inflate (or deflate) the mass of data that belong to class _i_ (e.g., see Tables 2, 3, 4), but retain the relative proportions of intra-class error types. Now, we can define 

Property IV (Prevalence invariance). _If_ ( _λ, λ_<sup>_′_</sup> ) _∈_ R<sup>_n_</sup> _>_<sup>_×_</sup> 0<sup>_n×_R</sup><sup>_n_</sup> _>_<sup>_×_</sup> 0<sup>_n_</sup> _is a pair of diagonal matrices then metric_ ( _mλ_ ) = _metric_ ( _mλ_<sup>_′_</sup> ) _._ 

> 5See also Table 1, and, e.g., Benevenuto et al. (2010); Yuan et al. (2012); Kant et al. (2018). 

[Gambar: paper/images/A_Closer_Look_at_Classification_Evaluation_Metrics_an_23b983/hal-0004-00.png]

<!-- Start of picture text -->
c  =<br>x y<br>x 15  · 1 5  · 2<br>f→ y 10  · 1 10  · 2<br><!-- End of picture text -->

Table 3: Apply _λ_ = (1 _,_ 2). 

|||_c_=<br>x<br>y|
|---|---|---|
|_→_|x|15<br>10|
|_f _|y|10<br>20|

Table 4: Class _y_ occurs 30 times. 

Prevalence Calibration. There is a special case of _λ_ . We select _λ_<sup>_∼_</sup> s.t. all classes have the same prevalence. We call this prevalence calibration: 

[Gambar: paper/images/A_Closer_Look_at_Classification_Evaluation_Metrics_an_23b983/hal-0004-05.png]

<!-- Start of picture text -->
|S|<br>λ ∼ ii = n · prevalence ( i ) . (6)<br><!-- End of picture text -->

### 3.5 Chance Correction (PV) 

Two simple ‘baseline’ classifiers are: Predicting classes uniformly randomly, or based on observed prevalence. A macro metric can be expected to show robustness against _any_ such chance classifier and be _chance corrected_ , assigning a clear and comparable baseline score. Thus, it should have 

Property V (Chance Correction). _A metric has PV iff for any (large) dataset S with n classes and set A with arbitrary random classifiers:_ 

[Gambar: paper/images/A_Closer_Look_at_Classification_Evaluation_Metrics_an_23b983/hal-0004-09.png]

Here, _ω_ returns an upper-bound baseline score from the number of classes _n_<sup>_S_</sup> alone. If it also holds that max _{...}_ = min _{...}_ = _ω_ ( _n_<sup>_S_</sup> ), we say that _metric_ is _strictly chance corrected_ , and in the case where _∀S, r_ : _metric_ ( _m_<sup>_r,S_</sup> ) = Ω (constant) we speak of _complete chance correction_ . 

Less formally, chance correction means that the metric score attached to any chance baseline has a bound that is known to us (the bound generalizes over data sets but not over the number of classes). Strict chance correction means additionally that any chance classifier’s score will be the same, and just depends on the number of classes. Finally, complete chance correction means that every chance classifier always yields the same score, regardless of the number of classes. Note 

that strictness or completeness may not always be desired, since they can marginalize empirical overall correctness in a data set. Any chance correction, however, increases the evaluation interpretability by contextualizing the evaluation with an interpretable baseline score. 

## 4 Metric Property Analysis 

Equipped with the appropriate tools, we are now ready to start the analysis of classification metrics. We will study ‘Accuracy’, ‘Macro Recall’, ‘Macro Precision’, ‘Macro F1’, ‘Weighted F1’, ‘Kappa’, and ‘Matthews Correlation Coefficient’ (MCC). 

### 4.1 Accuracy (aka Micro F1) 

Accuracy is the ratio of correct predictions: 

[Gambar: paper/images/A_Closer_Look_at_Classification_Evaluation_Metrics_an_23b983/hal-0004-17.png]

Property Analysis. As a ‘micro’ metric, Accuracy has only PI (monotonicity). This is expected, since PII-V aim at _macro_ metrics. Interestingly, in multi-class evaluation, _accuracy_ equals ‘ _micro Precion, micro Recall and micro F1_ ’ that sometimes occur in papers. See Appendix A for proofs. 

Discussion. Accuracy is an important statistic, estimating the probability of observing a correct prediction in a data set. But this means that it is strictly tied to the class prevalences in a specific data set. And so, in the pursuit of some balance or a more generalizable score, researchers seem interested in other metrics. 

### 4.2 Macro Recall: Ticks Five Boxes 

Macro Recall is defined as the unweighted arithmetic mean over all class-wise recall scores: 

[Gambar: paper/images/A_Closer_Look_at_Classification_Evaluation_Metrics_an_23b983/hal-0004-22.png]

<!-- Start of picture text -->
macR  = 1 Ri = 1 correct ( i )<br>n � i n � i prevalence ( i ) .<br>(7)<br><!-- End of picture text -->

Property Analysis. Macro Recall has all five properties (Proofs in Appendix B). It is also _strictly_ chance corrected with _ω_ ( _n_ ) = 1 _/n_ . 

Discussion. Since macro Recall has all five properties, including prevalence invariance (PIV), it may be a good pick for evaluation, particularly through a ‘macro’ lens. It also offers 

three intuitive interpretations: _Drawing an item from a random class_ , _Bookmaker metric_ , and _prevalence-calibrated Accuracy_ . 

In the first interpretation, we draw a random item from a randomly selected class. What’s the probability that it is correctly predicted? _MacR_ estimates the answer<sup>�</sup> _i n_ <u>1</u><sup>_· P_(</sup><sup>_f→i|c_=</sup><sup>_i_).</sup> 

Alternatively, we wear the lens of _a (fair) Bookmaker_ .<sup>6</sup> For every prediction (bet), we pay 1 coin and gain coins per fair (European) odds. The odds for making a correct bet, when the class is _i_ , are _odds_ ( _i_ ) = _prevalence|S|_ ( _i_ )<sup>. So for each data example</sup> ( _x, y_ ), our bet is evaluated (I[ _f_ ( _x_ ) = _y_ ] _∈{_ 0 _,_ 1 _}_ ), and thus we incur a total net 

[Gambar: paper/images/A_Closer_Look_at_Classification_Evaluation_Metrics_an_23b983/hal-0005-03.png]

which is positive only if _macR >_ 1 _/n_ . Finally we can view _macro Recall as Accuracy after prevalence calibration_ . Set _λ_ as in Eq. 6: 

[Gambar: paper/images/A_Closer_Look_at_Classification_Evaluation_Metrics_an_23b983/hal-0005-05.png]

<!-- Start of picture text -->
macAcc  =  accuracy ( mλ ∼ )<br><!-- End of picture text -->

[Gambar: paper/images/A_Closer_Look_at_Classification_Evaluation_Metrics_an_23b983/hal-0005-06.png]

<!-- Start of picture text -->
� λ ∼ ii · correct ( i )<br>i<br>=<br>(8)<br>� i λ∼ ii · prevalence ( i )<br>= � Ri/ � 1 =  macR.<br>i i<br><!-- End of picture text -->

### 4.3 Macro Precision: Is the Bias an Issue? 

Macro Precision is the unweighted arithmetic mean over class-wise precision scores: 

[Gambar: paper/images/A_Closer_Look_at_Classification_Evaluation_Metrics_an_23b983/hal-0005-09.png]

<!-- Start of picture text -->
macP = 1 Pi = 1 correct ( i ) (9)<br>n � i n � i bias ( i ) .<br><!-- End of picture text -->

Property Analysis. While properties I, II, III, V are fulfilled, macro Precision does not have prevalence invariance (Proofs in Appendix C). With some _λ_ , the max. score difference ( _macP_ ( _m_ ) 

> 6On bookmaker inspired metrics cf. Powers (2003, 2011). 

vs. _macP_ ( _mλ_ )) approaches 1 _− n_<sup><u>1</u>.7Likemacro</sup> Recall, it is strictly chance corrected ( _ω_ ( _n_ ) = 1 _/n_ ). 

Discussion. Macro Precision wants to approximate the probability to see a correct prediction, given we randomly draw one out of _n_ different predictions. Hence, _macP_ seems to provide us with an interesting measure of ‘prediction trustworthiness’. An issue is that the score does not generalize across different class prevalences, since _bias_ ( _i_ ) _∝P_ ( _f → i_ ) =<sup>�</sup> _j_<sup>_P_(</sup><sup>_f→i, c_=</sup><sup>_j_)is</sup> subject to change if prevalences of other classes _j̸_ = _i_ vary ( _∝_ means approximately proportional to). Therefore, even though _macP_ is decomposed over classes (PIII), it is not invariant to prevalence changes (PIV), and if we have _f, f_<sup>_′_</sup> with different biases, score differences are difficult to interpret, particularly with an underlying ‘macro’ expectation that a metric be robust to class prevalence. 

To mitigate the issue, we can use prevalence calibration (Eq. 6), yielding 

[Gambar: paper/images/A_Closer_Look_at_Classification_Evaluation_Metrics_an_23b983/hal-0005-15.png]

<!-- Start of picture text -->
correct ∼ ( i ) =  λ ∼ i,i mi,i ∝P ( f → i|c  =  i ) ,<br>bias ∼ ( i ) = � λ ∼ j,j mi,j ∝ � P ( f → i|c  =  j ) ,<br>j j<br><!-- End of picture text -->

and a _macP_<sup>_∼_</sup> that employs a prior belief that all classes have the same prevalence. Like macro Recall, _macP_<sup>_∼_</sup> is now detached from the class distribution in a specific data set, treating all classes more literally ‘equally’. 

### 4.4 Macro F1: Metric of Choice in Many Tasks 

Macro F1 is often used for evaluation. It is commonly defined as an arithmetic mean over class-wise harmonic means of precision and recall: 

[Gambar: paper/images/A_Closer_Look_at_Classification_Evaluation_Metrics_an_23b983/hal-0005-19.png]

<!-- Start of picture text -->
macF 1 = 1 F 1 i = 1 2 PiRi (10)<br>n � n � Pi  +  Ri<br>i i<br>= 2 correct ( i )<br>n � i bias ( i ) +  prevalence ( i ) .<br><!-- End of picture text -->

Property Analysis. Again, all properties except PIV are fulfilled (Proofs in Appendix D). Interestingly, while macro F1 has PV (chance correction), 

> 7Consider a matrix with ones on the diagonal, and large numbers in the first column (yielding low class-wise precision scores). With _λ_ where _λ_ 1 _,_ 1 is very small (reducing the prevalence of class 1), we obtain high precision scores. 

the chance correction isn’t strict, differentiating it from other macro metrics: Indeed, its chance baseline upper bound _ω_ ( _n_ ) = 1 _/n_ is achieved only if _P_ ( _f → i_ ) = _P_ ( _c_ = _i_ ), meaning that macro F1 not only corrects for chance, but also factors in more data set accuracy (like a ‘micro’ score). Additionally, the second line of the formula shows that macro F1 is invariant to the false-positive and false-negative error spread for a specific class. 

Discussion. Macro F1 wants the distribution of prediction and class prevalence to be similar (a micro feature), but also high correctness for every class, by virtue of the unweighted mean over classes (a macro feature). Thus it seems useful to find classifiers that do well in a given data set, but probably also in others, a ‘balance’ that could explain its popularity. However, macro F1 inherits an interpretability issue of Precision. It doesn’t strictly ‘treat all classes equally’ as per PIV, at least not without prevalence calibration (Eq. 6). 

### 4.5 Macro F1: A Doppelganger 

Interestingly, there is another metric that has been coined ‘macro F1’. We find an early mention in Sokolova and Lapalme (2009) and evaluation usage (made explicit) in many papers, i.a., Stab and Gurevych (2017), Mohammadi et al. (2020), and Rodrigues and Branco (2022). This macro F1 is the harmonic mean of macro Precision and Recall: 

[Gambar: paper/images/A_Closer_Look_at_Classification_Evaluation_Metrics_an_23b983/hal-0006-04.png]

<!-- Start of picture text -->
macF 1 ′ = 2  · macR · macP (11)<br>macR  +  macP .<br><!-- End of picture text -->

Property Analysis. In contrast to its name twin, one less property is given (PIII), since it cannot be decomposed over classes (Proofs in Appendix E), and it is _strictly_ chance corrected with _ω_ ( _n_ ) = 1 _/n_ . Opitz and Burst (2019) prove that Eq. 11 and Eq. 10 can diverge to a large degree of up to 0.5. 

Discussion. Putting the harmonic mean on the outside, and the arithmetic means on the inside, _macF_ 1<sup>_′_</sup> seems to stick a tad more true to the emphasis in its name (F1, a.k.a. harmonic mean). However, _macF_ 1<sup>_′_</sup> does not seem as easy to interpret, since the numerator involves the cross-product of all class-wise recall and precision values. We might view it through the lens of an 

inter-annotator agreement (IAA) metric though, treating classifier and reference as two annotators: 

[Gambar: paper/images/A_Closer_Look_at_Classification_Evaluation_Metrics_an_23b983/hal-0006-08.png]

<!-- Start of picture text -->
macF 1 ′ = 2  · macR ( m )  · macR ( mT ) (12)<br>macR ( m ) +  macR ( m T ) ,<br><!-- End of picture text -->

falling back on _macR_ ’s clear interpretation(s). 

### 4.6 Weighted F1 

‘Weighted F1’ or ‘Weighted average F1’ is yet another F1 variant that has been used for evaluation: 

[Gambar: paper/images/A_Closer_Look_at_Classification_Evaluation_Metrics_an_23b983/hal-0006-12.png]

<!-- Start of picture text -->
weightF 1 = 1 � prevalence ( i )  · F 1 i.<br>|S| i<br><!-- End of picture text -->

Property Analysis. Weighted F1 is sensible to classes (PII). The other four properties are not featured, which means that it is also non-monotonic. See Appendix F for proofs. 

Discussion. While measuring performance ‘locally’ for each class, the results are weighted by class-prevalence. Imagining metrics on a spectrum from ‘micro’ to ‘macro’, _weightF_ 1 sits next to Accuracy, the prototypical micro metric. This is also made obvious by its featured properties, where only one would mark a ‘macro’ metric (PII). Due to its lowered interpretability and non-monotonicity, we may wonder why _weightF_ 1 would be preferred over Accuracy. Finally, with prevalence calibration, it reduces to macro F1, _weightF_ 1( _mλ_<sup>_∼_</sup> ) = _macF_ 1( _mλ_<sup>_∼_</sup> ), similar to how calibrated Accuracy reduces to macro Recall. 

### 4.7 Birds of a Feather: Kappa and MCC 

Assuming normalized confusion matrices,<sup>8</sup> we can state both metrics as concise as possible. Let **1** be a vector with ones of dimension _n_ . Then let 

[Gambar: paper/images/A_Closer_Look_at_Classification_Evaluation_Metrics_an_23b983/hal-0006-17.png]

<!-- Start of picture text -->
b  =  m 1 ; p  =  m T 1 ; chance  =  p T b . (13)<br><!-- End of picture text -->

That is, at index _i_ of vector **p** , we find _prevalence_ ( _i_ ), and at index _i_ of vector **b** we find _bias_ ( _i_ ). 

> 8 _mij_ = _|S_ <u>1</u> _|_<sup>_|{s∈S|f_(</sup><sup>_s_1)=</sup><sup>_i∧s_2=</sup><sup>_j}|∈_</sup> [0 _,_ 1] _, s.t._<sup>�</sup> ( _i,j_ )<sup>_m_=1.Thismodelsratiosinthematrix</sup> fields but does not change _MCC_ or _KAPPA_ . 

Generalized Matthews Correlation Coefficient (MCC). The multi-class generalization of MCC (Gorodkin, 2004) can now be written concisely as 

[Gambar: paper/images/A_Closer_Look_at_Classification_Evaluation_Metrics_an_23b983/hal-0007-01.png]

<!-- Start of picture text -->
accuracy − chance<br>MCC = . (14)<br>( √ 1  − b T b )( � 1  − p T p )<br><!-- End of picture text -->

Cohen’s Kappa (Cohen, 1960). This is then denoted as follows, illuminating its similarity to MCC: 

[Gambar: paper/images/A_Closer_Look_at_Classification_Evaluation_Metrics_an_23b983/hal-0007-03.png]

<!-- Start of picture text -->
KAPPA  = accuracy − chance . (15)<br>1  − chance<br><!-- End of picture text -->

Property Analysis. MCC and Kappa have PII and PV (complete chance correction: Ω = 0). However, they are _non-_ monotonic (PI), not class-decomposable (PIII), and not prevalence-invariant (PIV); Proofs in Appendix G. Further note that _sgn_ ( _MCC_ ) = _sgn_ ( _KAPPA_ ) and _|MCC| ≥ |KAPPA|_ , since **p**<sup>_T_</sup> **b** _≤{_ **b**<sup>_T_</sup> **b** _,_ **p**<sup>_T_</sup> **p** _}_ . 

Discussion. Kappa and MCC are similar measures. Since _chance ≈_<sup>�</sup> _i_<sup>_P_(</sup><sup>_c_=</sup><sup>_i_)</sup><sup>_· P_(</sup><sup>_f→i_)</sup> allows the interpretation of observing a prediction that is correct just by chance, Kappa and MCC can be viewed as a standardized Accuracy. 

However, overall they are standardized in slightly different ways. The denominator of Kappa simply shows the upper bound, i.e., the perfect classifier, which is intuitive. How do we interpret **b**<sup>_T_</sup> **b** and **p**<sup>_T_</sup> **p** in MCC? Given two random items drawn from two random classes, **b**<sup>_T_</sup> **b** seems to measure the chance that the classifier randomly predicts the same label, while **p**<sup>_T_</sup> **p** measures the chance that the true labels are the same. This adds complexity to the MCC formula that can make classifier comparison less clear. The stronger dependence on _classifier bias_ through **b**<sup>_T_</sup> **b** also favors classifiers with uneven biases, regardless of the actual class distribution in a data set. This reduced interpretability is still evident when the measures are prevalence-calibrated (Eq. 6): 

[Gambar: paper/images/A_Closer_Look_at_Classification_Evaluation_Metrics_an_23b983/hal-0007-07.png]

<!-- Start of picture text -->
= macR − 1 /n<br>KAPPA ( mλ ∼ ) (16)<br>1  − 1 /n<br>macR − 1 /n<br>MCC ( mλ ∼ ) = ,<br>( � 1  − b ∼T b ∼ )( � 1  − 1 /n )<br><!-- End of picture text -->

which reduces KAPPA (but not MCC) to _macR_ . 

## 5 Metric Variants 

### 5.1 Mean Parameterization in PIII 

It is interesting to consider _p̸_ = 1 in the generalized mean (Eq. 4). For example, in the example of macro Recall, setting _p →_ 0 yields the geometric mean 

[Gambar: paper/images/A_Closer_Look_at_Classification_Evaluation_Metrics_an_23b983/hal-0007-12.png]

<!-- Start of picture text -->
GmacR  =  GM ( R 1 , . . . , Rn ) = � n R 1  · . . . · Rn.<br><!-- End of picture text -->

Same as _macR_ , it has all five properties. Given _n_ random items, one from every class, _GmacR_ approximates a (class-count normalized) probability that all are correctly predicted. Hence, _GmacR_ can be useful when it’s important to perform well in _all_ classes. Thinking further along this line, we can employ _HmacR_ ( _p_ = _−_ 1) with the harmonic mean _HM_ ( _R_ 1 _, . . . , Rn_ ) = _n_ ( _R_<sup><u>1</u></sup> 1<sup>+</sup><sup>_. . ._+</sup> _R_ <u>1</u> _n_<sup>)</sup><sup>_−_1.</sup> 

### 5.2 Prevalence Calibration 

Property PIV (prevalence invariance) is rare, but we saw that it can be artificially enforced. Indeed, if we standardize the confusion matrix by making sure every class has the same prevalence (Eq. 5, Eq. 6), we ensure prevalence invariance (PIV) for a measure. As an effect of this, we found that Kappa and Accuracy reduce to macro Recall, and weighted F1 becomes the same as macro F1. For a more detailed interpretation of prevalence calibration, see our discussion for macro Precision ( _§_ 4.3). 

When does a prevalence calibration make sense? Since prevalence calibration offers a gain in ‘macro’-features, it can be used with the aim to push a metric more towards a ‘macro’ metric. 

## 6 Discussion 

### 6.1 Summary of Metric Analyses 

Table 5 shows an overview of the visited metrics. We make some observations: i) macro Recall has all five properties, including class prevalence invariance (PIV), i.e., ‘it treats all classes equally’ (in a strict sense). However, through prevalence calibration, all metrics obtain PIV. ii) Kappa, MCC, and weighted F1 do not have property PI. Under some circumstances, errors can increase the score, possibly lowering interpretability. iii) All metrics except Accuracy and weighted F1 show chance baseline correction. Strict chance baseline correction isn’t a feature of Macro F1, and complete (class-count independent) chance correction is only achieved with MCC and Kappa. 

|metric|PI(mono.)|PII(class sens.)|PIII(decomp.)|PIV(prev. invar.)|PV(chance correct.)|
|---|---|---|---|---|---|
|Accuracy (=Micro F1)|✓|✗(✓)|✗(✓)|✗(✓)|✗(✓)|
|macro Recall (_macR_)|✓|✓|✓|✓|✓:1_/n_, strict|
|as_GmacR_or_HmacR_|✓|✓|✓|✓|✓:1_/n_|
|macro Precision|✓|✓|✓|✗(✓)|✓:1_/n_, strict|
|macro F1 (_macF_1)|✓|✓|✓|✗(✓)|✓:1_/n_|
|macro F1’ (_macF_1<sup>_′_</sup>)|✓|✓|✗|✗(✓)|✓:1_/n_, strict|
|weighted F1|✗|✓|✗(✓)|✗(✓)|✗(✓)|
|Kappa|✗|✓|✗|✗(✓)|✓: 0, complete|
|MCC|✗|✓|✗|✗(✓)|✓: 0,complete|

Table 5: Summary of evaluation metric properties. ✗ ( ✓ ): a property is fulfilled after prevalence calibration. 

Macro Recall and Accuracy seem to complement each other. Both have a clear interpretation, and relate to each other with a simple prevalence calibration. Indeed, macro Recall can be understood as a prevalence-calibrated version of Accuracy. On the other hand, macro F1 is interesting since it does not strictly correct for chance (as in macro Recall) but also factors in more of the test set correctness (as in a ‘micro’ score). 

MCC and Kappa are similar measures, where Kappa tends to be slightly more interpretable and shows more robustness to classifier biases. Somewhat also similar are Accuracy and weighted F1, both are greatly affected by class-prevalence. As discussed in _§_ 4.6, we could not determine clear reasons for favoring weighted F1 over Accuracy. 

Finally, a ‘meta balance’ could be achieved when we are unsure which metric to use, by ensembling a score from a set of selected metrics. 

### 6.3 Value of Class-wise Recall 

Interestingly, from class-wise recall scores we can guess the precision scores in another data set (in the absence of a reference). First, we state an estimate of the class distribution _P_ ( _c_ ) _≈ P_<sup>�</sup> ( _c_ ) that can be expected. Then we estimate _P_ ( _f_ ) _≈_ � _P_ ( _f_ ), simply by running the classifier. Finally, the precision for a class _i_ will then equal 

[Gambar: paper/images/A_Closer_Look_at_Classification_Evaluation_Metrics_an_23b983/hal-0008-07.png]

<!-- Start of picture text -->
�<br>P ( f → iP|c ( = f  i→ )  · Pi ) ( c  =  i ) ≈ Ri · � P ( c  =  i ) .<br>P ( f → i )<br><!-- End of picture text -->

### 6.2 What are Other ‘Balances’? 

The concept of ‘balance’ seems positively flavored, and thus we may wish to reflect on more ‘balances’ other than prevalence invariance (PIV). 

Another type of ‘balance’ is introduced by _GmacR_ (or _HmacR_ ). By virtue of the geometric (harmonic) mean that puts more weight on low outliers, they favor a classifier that equally distributes its correctness over classes. This is also reflected by _macR_ being _strictly_ chance corrected with 1 _/n_ , while its siblings have 1 _/n_ as the upper bound _only_ achieved by the _uniform random baseline_ , and the metrics’ gradients that scale with low-recall outliers (Appendix B.5, B.6). 

Yet again another type of ‘balance’ we saw in macro F1 ( _macF_ 1) that selects a classifier with high recall over many classes (as featured by a ‘macro’ metric) and maximizes empirical data set correctness (as featured by a ‘micro’ metric), an attribute that is also visible in its chance baseline upper bound (1 _/n_ ) that is _only_ achieved by a prevalence-informed baseline. 

Estimated scores of macro metrics follow. It is not possible to project new recall values from old precision scores (since these do not transfer), underlining the value of recall statistics. Note that this is an idealized approximation, and complex phenomena such as domain shifts are (same as in other parts of this work) not at all accounted for. 

## 7 Reflecting on SemEval Shared Tasks 

So far, we had focused on theory. Now we want to take a look at applied evaluation practice. We study works from the _SemEval_ series, a large annual NLP event where teams compete in various tasks, many of which are classification tasks. 

### 7.1 Example Shared Task Study 

As an example, we first study the popular SemEval shared task (Rosenthal et al., 2017) on tweet sentiment classification (positive/negative/neutral) with team predictions thankfully made available. 

||||||||st|andard|||||||afte|r prevalenc|e calibrat|ion|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|sys<br>off. r|citations|Acc|macR|macP|macF1|macF1’|weightF1|Kappa|MCC|GmacR|HmacR|r1|r2|r3|macF1|macF1’|Kappa|MCC|
|A<br>1|555|65.1|68.1|65.5|65.4|66.8|64.5|46.5|48.0|66.8|65.4|82.9|51.2|70.2|67.7|68.2|52.1|52.6|
|B<br>1|271|65.8|68.1|67.4|66.0|67.8|65.1|47.3|49.2|66.5|65.0|87.8|51.4|65.2|67.7|68.7|52.2|53.1|
|C<br>3|20|66.1|67.6|66.2|66.0|66.9|65.7|47.2|48.1|66.8|66.0|81.7|56.0|65.2|67.5|68.0|51.4|51.8|
|D<br>4|12|65.2|67.4|64.9|65.1|66.1|64.8|46.3|47.3|66.5|65.6|80.3|54.2|67.6|67.1|67.5|51.0|51.3|
|E<br>5|23|66.4|66.9|65.4|66.0|66.1|66.4|47.0|47.0|66.8|66.8|69.8|64.0|66.8|67.3|67.5|50.3|50.5|
|F<br>6|11|64.8|65.9|63.9|64.5|64.9|64.7|45.0|45.4|65.6|65.4|73.5|58.7|65.6|66.1|66.3|48.9|49.0|
|G<br>7|2|63.3|64.9|63.6|63.4|64.2|63.1|43.0|43.8|64.2|63.5|77.4|53.9|63.5|64.9|65.4|47.4|47.7|
|H<br>8|30|64.3|64.5|63.1|63.7|63.8|64.4|43.6|43.6|64.5|64.5|65.3|63.6|64.5|64.9|65.2|46.7|47.0|

Table 6: Shared task ranking. ‘off. r’ is the official rank of a system. r _i_ : recall for class _i_ . 

[Gambar: paper/images/A_Closer_Look_at_Classification_Evaluation_Metrics_an_23b983/hal-0009-02.png]

Figure 1: Team ranking correlation matrix w.r.t. metrics. metric _∼_ means that the confusion matrix has been calibrated before _metric_ computation (Eq. (6)). 

Insight: Different Metric _→_ Different Ranking. In Table 6 we see the results of the eight best of 37 systems.<sup>9</sup> The two ‘winning’ systems (A, B, Table 6) were determined with _macR_ , which is legitimate. Yet, system E also does quite well: It obtains highest Accuracy, and it achieves a better balance over the three classes ( _R_ 1 = 69 _._ 8 _, R_ 2 = 64 _._ 0 _, R_ 3 = 66 _._ 8, max. Δ = 5 _._ 8) as opposed to, e.g., system B ( _R_ 1 = 87 _._ 8 _, R_ 2 = 51 _._ 4, _R_ 3 = 65 _._ 2 max. Δ = 36 _._ 4), indicated, on average, also by _GmacR_ and _HmacR_ metrics. So if we want to ensure performance under high uncertainty of class prevalence (as expected in Twitter data?), we may prefer system E, a system that would be also ranked higher when using an ensemble of metrics. Figure 1 shows a pair-wise Spearman _ρ_ correlation of team rankings of all 37 teams accord- 

> 9For descriptions of systems A...H, see: Baziotis et al. (2017); Cliche (2017); Rouvier (2017); Hamdan (2017); Yin et al. (2017); Kolovou et al. (2017); Miranda-Jim´enez et al. (2017); Jabreel and Moreno (2017). 

ing to different metrics. There are only 4 pairs of metrics that are in complete agreement ( _ρ_ = 100): Macro Recall agrees with calibrated Kappa and calibrated Accuracy. This makes sense: As we noted before (Eq. 8, Eq. 16), they are equivalent (the same applies to weighted F1 and macro F1, after calibration). Looking at single classes, it seems that the second class is the one that can tip the scale: _R_ 2 disagrees in its team ranking with _all_ other metrics ( _ρ ≤_ 14). 

Do Rankings Impact Paper Popularity? For the eight best systems in Table 6, we retrieve their citation count from Google scholar as a (very coarse) proxy for their popularity. The result invites the speculation that a superficial ordering could already be effectual: While both team 1 (A) and team 2 (B) were explicitly selected as the winner of the shared task, the first-listed system appears to have almost double the amount of citations (even though B performs better as per most metrics). The citations of other systems (C–H) do not exceed lower double digits, although we saw that a case can even be made for E (rank 6), which achieves stable performance over all classes. 

### 7.2 Examining Metric Argumentation 

Our selected example task used macro Recall for winner selection. While the measure had been selected with care (its value became also evident in our analysis), we saw that systems were very close and arguments could have been made for selecting a slightly different (set of) winner(s). To our surprise, in a large proportion of shared tasks, the situation seems worse. Annotating 42 classification shared task overview papers from the recent 5 years,<sup>10</sup> we find that 

- only 23.8% of papers provide a formula, and 

- only 10.9% provide a sensible argument for their metric. 14.3% use a weak argument 

> 10A csv-file with our annotations is accessible at https://github.com/flipz357/metric-csv. 

similar to the ones shown in Table 1. A large number (73.8%) do not state an argument or employ a ‘trope’ like ‘‘As is standard, ...’’. 

The most frequent metric in our sample is ‘macro F1’ ( _macF_ 1). In some cases, its doppelganger _macF_ 1<sup>_′_</sup> seems to have been used, or a ‘balanced Accuracy’.<sup>11</sup> Sometimes, in the absence of further description or formula, it can be hard to tell which ‘macro F1’ metric has been used, also due to deviating naming (macro-average F1, mean F1, macro F1, etc.). In at least one case, this has led to a disadvantage: Fang et al. (2023) report that ‘‘ _During model training and validation, we were not aware that the challenge organizers used a different method for calculating macro F1, namely by using the averages of precision and recall_ ’’, a measure that is much different (cf. _§_ 4.4). 

We also may wonder about the situation beyond SemEval. While a precise characterization of a broader picture would escape the scope of this paper, a cursory glance shows the observed unclarities in research papers from all kinds of domains. 

## 8 Recommendations 

Overall, we would like to refrain from making bold statements as to which metric is ‘better’, since different contexts may easily call for different metrics. Still, from our analyses, we can synthesize some general recommendations: 

- State the evaluation metric clearly, best use a formula. This also helps protect against ambiguity, e.g., as induced through homonyms such as _macF_ 1 and _macF_ 1<sup>_′_</sup> . 

- Try building a case for a metric: As a starting point we can think about how the class distribution in our data set would align with the distribution that we could expect in an application. With greater uncertainty, more macro metric features may be useful. For finer selection, consider viewing our analyses, checking any desirable metric features. Our summary ( _§_ 6.1) can provide guidance. 

- Consider presenting more than a single number. In particular, complementary metrics 

> 11We did not find a formula. As per scikitlearn (https://scikit-learn.org/stable /modules/generated/sklearn.metrics .balanced_accuracy_score.html, 2024/02/05) it may equal macro Recall. 

such as Accuracy and macro Recall can be indicative about i) a classifier’s empirical data set correctness (as in a micro metric) and ii) its robustness to class distribution shifts (as in a macro metric). If the amount of classes _n_ is low, consider presenting class-wise recall scores for their generalizability. If _n_ is larger and a metric is decomposable over classes (PIII), reporting the variance of a ‘macro’ metric over classes can also be of value. 

- Consider admitting multiple ‘winners’ or ‘best systems’: If we are not able to build a strong case for a single metric, then it may be sensible to present a _set of well-motivated metrics_ and select a _set of best systems_ . If _one_ ‘best’ system needs be selected, an average over such a set could be a useful heuristic. 

## 9 Background and Related Work 

Meta Studies of Classification Metrics. Surveys or dedicated book chapters can provide a useful introduction to classification evaluation (Sokolova and Lapalme, 2009; Manning, 2009; Tharwat, 2020; Grandini et al., 2020). Deeper analysis has been provided mostly in the two-class setting: In a series of articles by David M. W. Powers, we find the (previously mentioned) Bookmaker’s perspective on metrics (Powers, 2011), a critique of the F1 (Powers, 2015) and Kappa (Powers, 2012). Delgado and Tibau (2019) study binary MCC and Kappa (favoring MCC), while Sebastiani (2015) defines axioms for binary evaluation, including a monotonicity axiom akin to a stricter version of our PI, advocating a ‘K-metric’.<sup>12</sup> Luque et al. (2019) analyze binary confusion matrices, and Chicco and Jurman (2020) compare F1, Accuracy and MCC, concluding that ‘‘MCC should be preferred (. . .) by all scientific communities’’. The mathematical relationship between the two macro F1s is further analyzed by Opitz and Burst (2019). 

Overall, we want to advocate for a mostly _agnostic stance_ as to what metric might be picked in a case (if it is sensibly done so), remembering our premise from the introduction: _the perfect metric doesn’t exist_ . Thus, we aimed at balancing intuitive interpretation and analysis of metrics, while acknowledging desiderata as worded in papers. 

> 12Same as Powers’ (2011) _Informedness_ , the _K-metric_ can be understood as two-class macro Recall. 

Other Classification Evaluation Methods. These can be required when class labels reside on a nominal ‘Likert’ scale (O’Neill, 2017; Amigo et al., 2020), or in a hierarchy (Kosmopoulos et al., 2015), or they are ambiguous and need be matched (e.g., ‘none’/‘null’/‘other’) across annotation styles (Fu et al., 2020), or their number is unknown (Ge et al., 2017). Classifiers are also evaluated with _P-R curves_ (Flach and Kull, 2015) or a _receiver-operator characteristic_ (Fawcett, 2006; Honovich et al., 2022). The _CheckList_ (Ribeiro et al., 2020) proposes behavioral testing of classifiers, and the _NEATCLasS_ workshop series (Ross et al., 2023) is an effort to find novel ways of evaluation. 

## 10 Conclusion 

Starting from a definition of the two basic and intuitive concepts of _classifier bias_ and _class prevalence_ , we examined common classification evaluation metrics, resolving unclear expectations such as those that pursue a ‘balance’ through ‘macro’ metrics. Our metric analysis framework, including definitions and properties, can aid in the study of other or new metrics. A main goal of our work is to provide guidance for more informed decision making in metric selection. 

## Acknowledgments 

We are grateful to three anonymous reviewers and Action Editor Sebastian Gehrmann for their valuable comments. We are also thankful to Julius Steen for helpful discussion and feedback. 

## A Accuracy a.k.a. Micro Precision/Recall/F1 

Micro F1 is defined<sup>13</sup> as the harmonic mean ( _HM_ ) of ‘micro Precision’ and ‘micro Recall’, where micro Precision and micro Recall are 

[Gambar: paper/images/A_Closer_Look_at_Classification_Evaluation_Metrics_an_23b983/hal-0015-02.png]

Now it suffices to see that<sup>�</sup> _x_<sup>_prevalence_(</sup><sup>_x_)=</sup> � _x_<sup>_bias_(</sup><sup>_x_) and</sup><sup>_HM_(</sup><sup>_a, a_) =</sup><sup>_a_.</sup> 

### A.1 Monotonicity ✓ 

[Gambar: paper/images/A_Closer_Look_at_Classification_Evaluation_Metrics_an_23b983/hal-0015-05.png]

<!-- Start of picture text -->
� k correct ( k )<br>i̸ = j : ∂Acc ( m ) = − = − Acc<br>∂mi,j |S| 2 |S| ≤ 0;<br>else ∂Acc ( m ) = |S|− � k correct ( k ) = 1 −Acc ≥ 0.<br>∂mi,i |S| 2 |S|<br><!-- End of picture text -->

### A.2 Other Properties 

It is easy to see that properties other than Monotonicity are not featured by Accuracy. 

## B Macro Recall 

### B.1 Monotonicity ✓ 

[Gambar: paper/images/A_Closer_Look_at_Classification_Evaluation_Metrics_an_23b983/hal-0015-10.png]

<!-- Start of picture text -->
correct ( j )<br>If i̸ = j : ∂macR ( m ) = −<br>∂mi,j n·prevalence ( j ) 2 ≤ 0; else<br>∂macR ( m ) = prevalence ( i ) −correct ( i ) ≥ 0.<br>∂mi,i n·prevalence ( i ) 2<br><!-- End of picture text -->

### B.2 Class Sensitivity ✓ 

We see that all macro Recall variants are chance corrected. _macR_ is strictly chance corrected. 

### B.6 Gradients for _GmacR_ and _HmacR_ 

For comparison we also include _macR_ with arithmetic mean ( _AM_ ). Let _μx_ = ( _n · prevalence_ ( _x_ ))<sup>_−_1</sup> , then ( _i, j_ implies _i̸_ = _j_ ): 

[Gambar: paper/images/A_Closer_Look_at_Classification_Evaluation_Metrics_an_23b983/hal-0015-15.png]

<!-- Start of picture text -->
∂AM ∂AM<br>=  μi (1  − Ri ); =  −μjRj ;<br>∂mi,i ∂mi,j<br>∂GM<br>=  GMμi ( Ri − 1 − 1); ∂GM =  −GMμj ;<br>∂mi,i ∂mi,j<br>∂HM<br>=  HM 2 μi ( Ri − 2 − Ri − 1);<br>∂mi,i<br>∂HM<br>∂mi,j =  −HM 2 μjRj − 1 .<br><!-- End of picture text -->

## C Macro Precision 

### C.1 Monotonicity ✓ 

[Gambar: paper/images/A_Closer_Look_at_Classification_Evaluation_Metrics_an_23b983/hal-0015-18.png]

<!-- Start of picture text -->
If i̸ = j : ∂macP∂mi,j ( m ) = − correct n·bias ( i ( ) i 2) ≤ 0; else<br>∂macP ( m ) = bias ( i ) −correct ( i ) ≥ 0.<br>∂mi,i n·bias ( i ) 2<br><!-- End of picture text -->

### C.2 Class Sensitivity ✓ 

Follows from above. 

Follows from above. 

### C.3 Class Decomposability ✓ 

### B.3 Class Decomposability ✓ 

[Gambar: paper/images/A_Closer_Look_at_Classification_Evaluation_Metrics_an_23b983/hal-0015-24.png]

<!-- Start of picture text -->
In Eq. 4 set  g ( row, col, x ) = � rowi col x i and  p  = 1.<br><!-- End of picture text -->

In Eq. 4 set _g_ ( _row, col, x_ ) = ~~�~~ _<u>rowi</u>_<sup>_row_</sup> _<u>x</u>_<sup>_i_and</sup><sup>_p_= 1.</sup> 

### C.4 Prevalence Invariance 

### B.4 Prevalence Invariance ✓ 

[Gambar: paper/images/A_Closer_Look_at_Classification_Evaluation_Metrics_an_23b983/hal-0015-28.png]

<!-- Start of picture text -->
λi,imi,i λi,imi,i<br>Ri ′ = � j λi,imj,i = λi,i � j mj,i =  Ri .<br><!-- End of picture text -->

### B.5 Chance Correction ✓ 

Assume normalized class prevalences _p ∈_ [0 _,_ 1]<sup>_n_</sup> s.t.<sup>�</sup><sup>_n_</sup> _i_ =1<sup>_pi_=1andarbitraryrandom</sup> baseline _z ∈_ [0 _,_ 1]<sup>_n_</sup> s.t.<sup>�</sup><sup>_n_</sup> _i_ =1<sup>_zi_= 1:</sup> 

[Gambar: paper/images/A_Closer_Look_at_Classification_Evaluation_Metrics_an_23b983/hal-0015-31.png]

13For example, c.f., Sokolova and Lapalme (2009). 

_λi,imi,i_ A counter-example _Pi_<sup>_′_=</sup> ~~�~~ _j_<sup>_λj,jmi,j_</sup> _̸_<sup>=</sup><sup>_Pi_is</sup> easily found. E.g., in Table 2, 3, 4: _macP_ = 0 _._ 5<sup><u>3</u></sup> 4<sup>+ 0</sup><sup>_._5</sup><sup><u>1</u></sup> 2<sup>=</sup><sup><u>5</u></sup> 8 _̸_<sup>=</sup><sup>_macP ′_= 0</sup><sup>_._5</sup> 5<sup><u>3</u>+ 0</sup><sup>_._5</sup><sup><u>2</u></sup> 3<sup>=</sup><sup><u>19</u></sup> 30<sup>.</sup> 

### C.5 Chance Correction ✓ 

Given same assumptions as in B.5 we have 

[Gambar: paper/images/A_Closer_Look_at_Classification_Evaluation_Metrics_an_23b983/hal-0015-36.png]

## D Macro F1 

### D.1 Monotonicity ✓ 

Let _Zx_ = _bias_ ( _x_ ) + _prevalence_ ( _x_ ). If _i̸_ = _j_ : 

[Gambar: paper/images/A_Closer_Look_at_Classification_Evaluation_Metrics_an_23b983/hal-0015-40.png]

<!-- Start of picture text -->
∂macF 1( m ) =  − 2 correct ( i ) − 2 correct ( j ) ≤ 0<br>∂mi,j nZi 2 nZj 2<br><!-- End of picture text -->

else: 

[Gambar: paper/images/A_Closer_Look_at_Classification_Evaluation_Metrics_an_23b983/hal-0016-01.png]

<!-- Start of picture text -->
∂macF 1( m ) = 2 − 2  · correct ( i ) ≥ 0 .<br>∂mi,i nZi nZi 2<br><!-- End of picture text -->

D.2 Class Sensitivity ✓ 

Follows from above. 

### D.3 Class Decomposability ✓ 

[Gambar: paper/images/A_Closer_Look_at_Classification_Evaluation_Metrics_an_23b983/hal-0016-05.png]

<!-- Start of picture text -->
In Eq. 4 set  p  = 1,  g ( row, col, x ) = � i row 2 row i + x coli .<br><!-- End of picture text -->

### D.4 Prevalence Invariance 

## F Weighted F1 

### F.1 Monotonicity 

For brevity, let _prevalence_ ( _i_ ), _bias_ ( _i_ ), _correct_ ( _i_ ) = _xi_ , _yi_ , _zi_ . If _i̸_ = _j_ : 

[Gambar: paper/images/A_Closer_Look_at_Classification_Evaluation_Metrics_an_23b983/hal-0016-10.png]

<!-- Start of picture text -->
∂weightF 1( m )<br><!-- End of picture text -->

[Gambar: paper/images/A_Closer_Look_at_Classification_Evaluation_Metrics_an_23b983/hal-0016-11.png]

<!-- Start of picture text -->
=<br>∂mi,j<br>1 2 yjzj 2 xizi<br>≤ 0 .<br>|S| � ( xj +  yj ) 2 − ( xi  +  yi ) 2 − weightF 1 � �<br><!-- End of picture text -->

If we fix the positive term, and let the others approach zero, then is a situation, where _weightF_ 1 increases even though a classifier made an error. 

It is not prevalence-invariant, c.f. C.4. 

### F.2 Label Sensitivity ✓ 

### D.5 Chance Correction ✓ 

Given same assumptions as in B.5 we have 

[Gambar: paper/images/A_Closer_Look_at_Classification_Evaluation_Metrics_an_23b983/hal-0016-17.png]

<!-- Start of picture text -->
MacF 1 = 1 2  · pi · zi (17)<br>n � i � j zi · pj + � j zj · pi<br>2  · pi · zi<br>= 1 . (18)<br>n � pi  +  zi<br>i<br><!-- End of picture text -->

Follows from above. 

### F.3 Class Decomposability 

Not possible. 

### F.4 Prevalence Invariance 

Trivial. 

### F.5 Chance Correction 

We see that a maximum is attained when p = z, and that this maximum is<sup><u>1</u></sup> _n_<sup>.</sup> 

Trivial. 

## G Kappa and MCC 

## E Macro F1 (Name Twin) 

### E.1 Monotonicity ✓ 

Let ( _macR_ + _macP − macP · macR_ ) = _ϵ ≥_ 0. We have<sup>_∂macF_1</sup><sup>_′_</sup><sup><u>(</u></sup><sup>_m_</sup><sup><u>)</u></sup> = <u>2</u> _<u>xϵ</u> ∂mi,j macR_ + _macP_<sup>where</sup><sup>_x_=</sup> (<sup>_∂macR_</sup><sup><u>(</u></sup><sup>_m_</sup><sup><u>)</u></sup> +<sup>_∂macP_</sup><sup><u>(</u></sup><sup>_m_</sup><sup><u>)</u></sup> ). Since _macR_ and _macP ∂mi,j ∂mi,j_ are monotonic, _macF_ 1<sup>_′_</sup> also has monotonicity. 

### E.2 Label Sensitivity ✓ 

Follows from above. 

### E.3 Class Decomposability 

Not possible. 

### E.4 Prevalence Invariance 

It is not prevalence-invariant, c.f. C.4. 

### E.5 Chance Correction ✓ 

Since _macF_ 1<sup>_′_</sup> is the _HM_ of (strictly chance corrected) macro Precision and macro Recall, we also have strictly chance correction with _n_<sup><u>1</u>.</sup> 

### G.1 Monotonicity 

We resort back to Kappa and MCC formulas for non-normalized confusion matrices, multiplying numerator and denominator by _s_<sup>2</sup> , where _s_ = �( _i,j_ )<sup>_mi,j_isthenumberofdataexamples,and</sup> write _r_ for<sup>�</sup> _i_<sup>_correct_(</sup><sup>_i_).</sup> 

### Kappa. We have 

[Gambar: paper/images/A_Closer_Look_at_Classification_Evaluation_Metrics_an_23b983/hal-0016-41.png]

<!-- Start of picture text -->
KAPPA  = rs − pTb . (19)<br>s 2 − p T b = D NK K<br>Other variables were introduced before (Eq. 13).<br>Now, let  zij =  prevalence ( i ) +  bias ( j ).<br>Then, iff  i̸  =  j :<br><!-- End of picture text -->

[Gambar: paper/images/A_Closer_Look_at_Classification_Evaluation_Metrics_an_23b983/hal-0016-42.png]

<!-- Start of picture text -->
∂KAPPA∂mi,j = ( r − zij ) D K 2 D − K 2(2 s − zij ) NK .<br>(20)<br><!-- End of picture text -->

MCC. Let us state 

[Gambar: paper/images/A_Closer_Look_at_Classification_Evaluation_Metrics_an_23b983/hal-0016-44.png]

<!-- Start of picture text -->
MCC = rs − p T b = NM<br>� ( s 2 − p T p )( s 2 − b T b ) DM<br>(21)<br><!-- End of picture text -->

||||_c_=|||||_c_=||
|---|---|---|---|---|---|---|---|---|---|
|||x|y|z|||x|y|z|
||x|10|43|0||x|10|43|0|
|_→_|y|1|1|0|_→_|y|1|1|0|
|_f _|z|0|0|1|_f _|z|0|10|1|

Table 7: MCC = 0.0 Kappa = 0.0. 

Table 8: MCC = 0.07 Kappa = 0.02. 

_∂p_<sup>_T_</sup> _<u>p</u>_ Let now _vij_ = _∂mi,j_<sup>=2</sup><sup>_· prevalence_(</sup><sup>_j_)and</sup> _uij_ = _∂m_<sup>_<u>∂bT</u>_</sup> _i,j_<sup>_<u>b</u>_= 2</sup><sup>_· bias_(</sup><sup>_i_).</sup> 

Then, iff _i̸_ = _j_ : 

[Gambar: paper/images/A_Closer_Look_at_Classification_Evaluation_Metrics_an_23b983/hal-0017-05.png]

<!-- Start of picture text -->
∂MCC 1<br>= DM 2 ( r − zij )<br>∂mi,j 2 DM 3 �<br>− NM (2 s − vij ) � s 2 − b T b<br>− NM (2 s − uij ) � s 2 − p T p .<br>�<br><!-- End of picture text -->

It suffices now to see that there exist configurations of confusion matrices where _NK_ (Kappa) or _NM_ (MCC) _→_ 0, but not ( _r − zi,j_ ) _· DM_<sup>2</sup> _|K_<sup>_→_</sup> 0. 

An example, where MCC increases, when we add more errors, is described in Tables 7 and 8. 

### G.2 Class Sensitivity ✓ 

Trivial. 

### G.3 Class Decomposability 

Trivial. 

### G.4 Prevalence Invariance 

Trivial. 

### G.5 Chance Correction ✓ 

Given same assumptions as in B.5, in the numerators we have 

[Gambar: paper/images/A_Closer_Look_at_Classification_Evaluation_Metrics_an_23b983/hal-0017-16.png]
