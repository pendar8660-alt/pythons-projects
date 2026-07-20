import pandas as pd
import matplotlib.pyplot as plt 
from sklearn.cluster import KMeans

df = pd.read_csv("1632560262896716.csv")


x = df[['Annual Income (k$)','Spending Score (1-100)']]

wcss = []

for i in range(1,11):
     Kmeans = KMeans(
         n_clusters=i,
         init='k-means++',
         random_state=42,
         n_init=10
     )
     Kmeans.fit(x)
     wcss.append(Kmeans.inertia_)

plt.plot(range(1,11), wcss)
plt.title("Elbow Method")
plt.xlabel("Number of clusters")
plt.ylabel("wcss")
plt.show()

Kmeans = KMeans(
     n_clusters=5,     
    init='k-means++',
     random_state=42,
     n_init=10
 )

y_Kmeans = Kmeans.fit_predict(x)

plt.scatter(
     x.iloc[:, 0],
     x.iloc[:, 1],
     c=y_Kmeans
)

plt.scatter(
    Kmeans.cluster_centers_[:, 0],
    Kmeans.cluster_centers_[:, 1],
    s = 200,
    marker = 'x'
)

plt.xlabel("Annual Income")
plt.ylabel("Spending Score")
plt.title("Coustomer Segmentation")
plt.show()

