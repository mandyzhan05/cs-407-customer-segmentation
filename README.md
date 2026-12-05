# **Customer Segmentation Based on E-Commerce Behaviors Using Unsupervised Learning**

## **:round_pushpin:  Purpose**
For my CS 407 final project, I developed a model using K-Means Clustering to conduct customer segmentation. As a Data Science major concentrating in Marketing Analytics, sifting through and interpreting data that is as large and messy as consumer data is one of the best ways to understand consumer psychology. I was interested in analyzing which characteristics differentiate customers, whether it is the product they are purchasing or their loyalty status. Through this project, I combined my marketing analysis skills from my marketing courses with my coding skills from my data science and computer science courses into something tangible, providing valuable experience and strengthening my confidence in my abilities.

## **:floppy_disk:  Data Overview**
The dataset I used for this project is titled [**"E-Commerce Shopper Behavior (Amazon/Shopify Based)"**](https://www.kaggle.com/datasets/dhrubangtalukdar/e-commerce-shopper-behavior-amazonshopify-based/code) from Kaggle, which contains information from shopping on Amazon and Shopify. There are 1,000,000 rows, each representing a user, and 57 columns, each representing a different feature, including behavioral, demographic, and shopping attributes. The dataset was generated synthetically.

## **:electric_plug:  Installation & Setup**

### Requirements
* Python 3.10 or newer (tested on 3.13.5)
* About 8 GB of RAM (the full dataset has 1,000,000 rows; large steps are subsampled)
* About 2 GB of free disk space for the data and processed files

1. Clone the repository.
```bash
git clone https://github.com/mandyzhan05/cs-407-customer-segmentation.git
cd cs-407-customer-segmentation
```

2. Create and activate a virtual environment
```bash
python -m venv .venv
source .venv/bin/activate  # macOS/Linux
.venv\Scripts\activate  # Windows
```

3. Install dependencies.
```bash
pip install -r requirements.txt
```

4. Register the environment as a Jupyter kernel.
```bash
python -m ipykernel install --user --name cs407 --display-name "Python (cs407)"
```
Select "Python (cs407)" as the kernel when you open each notebook.

### Data Preparation

5. Create the data folders.
```bash
mkdir -p data/raw data/processed models reports
```

6. Get the data by installing Kagglehub and authenticating with your Kaggle API token.
``` pip install kagglehub ```

```
mkdir -p ~/.kaggle
echo [YOUR_TOKEN] > ~/.kaggle/access_token
chmod 600 ~/.kaggle/access_token
```

7. Run the notebooks in order.
Start Jupyter from the `notebooks/` folder so that imports from `src/` work:
```bash
cd notebooks
jupyter lab
```

## **:clipboard:  Overview & Results**
I segmented customers with K-Means clustering on 24 standardized behavioral features, after combining two highly correlated impulse-buying features into a single impulsiveness score. The data was split 80/10/10 into train, validation, and test samples.

**Key findings**
* Only a two-segment solution was reproducible. Stability dropped sharply at three or more segments.
* The two segments separate customers by impulsiveness and cart abandonment rate. Every other feature differs by less than 0.02 standard deviations.
* Silhouette scores were low (0.058), so the segments split one continuous range instead of forming distinct shopper types.
* The segments did not differ on brand loyalty, loyalty program membership, or premium subscription.
* Results on the test sample matched validation (silhouette 0.058, similar segment sizes).

## **:exclamation: Limitations & Future Changes**
The dataset is synthetic with mostly independent features and other clustering algorithms were not tested.