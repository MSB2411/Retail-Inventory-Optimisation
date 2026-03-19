# Quick Reference Card - Live Demo Commands

Print this page and have it next to you during presentation!

---

## 🎯 Demo Command Sequence

### **Command 1: Test AWS**
```powershell
python test_aws_setup.py
```

**Look for these 3 checkmarks ✓:**
- ✓ Credentials valid
- ✓ Connected to S3 bucket
- ✓ ALL TESTS PASSED

**If you see this, AWS is working!**

---

### **Command 2: Generate Data**
```powershell
python setup_streaming_data.py
```

**What happens:**
- Generates 50 products
- Creates 365 days of sales data (18,250 transactions)
- Creates 365 days of inventory data
- Saves locally to `data/` folder
- Uploads to S3

**Look for:**
- ✓ Generated 50 products, 365 days...
- ✓ Saved to: data/products.csv...
- ✓ SUCCESS!

---

### **Command 3: Run Pipeline**
```powershell
python streaming_pipeline.py
```

**Watch the output - point out each section:**

1. **Data Loading**
   ```
   Checking for new data files...
   ✓ Found 3 file(s)
   ```

2. **Data Ingestion**
   ```
   ✓ Loaded CSV: data/products.csv (50 rows)
   ✓ Loaded CSV: data/sales.csv (18250 rows)
   ```

3. **Running Optimization**
   ```
   ✓ EOQ calculation complete
   ✓ Reorder Point calculation complete
   ✓ Inventory level optimization complete
   ```

4. **Saving Results**
   ```
   ✓ Saved optimization results
   ✓ Saved EOQ results
   ✓ Saved ROP results
   ✓ Saved recommendations
   ✓ Saved metadata
   ✓ Successfully saved 5 file(s) to S3
   ```

5. **Summary**
   ```
   Total Annual Cost: $XX,XXX.XX
   Products Analyzed: 50
   Results saved to: s3://retail-inventory-optimization-data/outputs/
   ```

---

## 📊 Results to Show

### **After Pipeline Runs**

Open file: `outputs/optimization_results_[TIMESTAMP].csv`

Show these columns:

| Column | What to Say |
|--------|-------------|
| `product_id` | "Each product gets unique analysis" |
| `optimal_order_qty` | "Best order size - balances costs" |
| `reorder_point` | "Inventory level to trigger ordering" |
| `avg_inventory_units` | "Average stock on hand" |
| `inventory_value` | "Dollar value of inventory" |
| `annual_order_cost` | "Cost of placing orders annually" |
| `annual_carrying_cost` | "Cost of holding inventory annually" |
| `total_annual_cost` | "Total cost to manage this product" |

---

## 🧮 Mathematical Formulas to Explain

### **1. EOQ Formula**
```
EOQ = √(2DS/H)

D = annual demand (units)
S = ordering cost per order ($)
H = holding cost per unit per year ($)
```

**What to say:**
"This formula finds the sweet spot. Order too frequently = high ordering costs. 
Order too much at once = high holding costs. EOQ minimizes BOTH."

---

### **2. ROP Formula**
```
ROP = (Average Daily Demand × Lead Time) + Safety Stock

Example for Product P0001:
= (41.7 units/day × 7 days) + 100 units
= 291.9 + 100
= 392 units (reorder point)
```

**What to say:**
"When inventory drops to 392 units, order the next batch. This prevents stockouts 
while accounting for supplier lead time and demand uncertainty."

---

### **3. Cost Formula**
```
Total Cost = Ordering Cost + Carrying Cost

Ordering Cost = (D ÷ EOQ) × S
Carrying Cost = (EOQ ÷ 2) × H

Example for Product P0001:
Ordering Cost = (15,234 ÷ 245) × $50 = $3,100
Carrying Cost = (245 ÷ 2) × $2.50 = $306
Total = $3,100 + $306 = $3,406
```

**What to say:**
"Our optimization balances these two competing costs. Reduce one, the other increases.
The optimal point is the minimum of their sum."

---

## 📈 Key Metrics to Highlight

After running pipeline, mention these numbers:

```
Total Products Analyzed: 50

Cost Summary:
├─ Total Annual Ordering Cost: $[AMOUNT]
├─ Total Annual Carrying Cost: $[AMOUNT]
└─ Total Annual Cost: $[AMOUNT] ← This is what we minimize!

Inventory:
├─ Average Inventory Value: $[AMOUNT]
└─ Average Units on Hand: [NUMBER]

Recommendations:
├─ Maintain Level: [X] products (60%)
├─ Reduce Stock: [X] products (25%)
└─ Fast-Moving: [X] products (15%)
```

---

## 🎤 Sample Talking Points

### **Opening**
> "Today I'm presenting a project on retail inventory optimization using big data 
> and mathematical models. We'll see how cloud computing and algorithms can reduce 
> inventory costs by optimizing order quantities and reorder points."

### **During AWS Test**
> "First, we verify our AWS connection. All systems show green, meaning we successfully 
> authenticated with Amazon S3 and can access our cloud bucket."

### **During Data Generation**
> "We're generating realistic retail data: 50 different products across various categories. 
> This simulates an entire year of sales - about 18,000 transactions."

### **During Pipeline Run**
> "Watch as the pipeline processes this data. It's calculating optimal order quantities 
> using the EOQ formula, determining reorder points, and analyzing costs. All in real-time."

### **Explaining Results**
> "For each product, we get:
> - The BEST order size to minimize costs
> - WHEN to reorder based on demand and lead time
> - HOW MUCH inventory to hold on average
> - The total COST to manage this product
> 
> Multiply this across 50 products, and we get complete optimization guidance."

### **Math Explanation**
> "These aren't random numbers. They come from operations research formulas proven
> to minimize inventory costs while maintaining service levels. The EOQ model has been
> used in industry for over 100 years."

### **Closing**
> "This demonstrates three important concepts: big data architecture using AWS cloud,
> mathematical optimization for business decisions, and most importantly - how technology
> can drive real savings for retailers."

---

## ⏱️ Timing Guide

| Step | Duration | What You're Doing |
|------|----------|------------------|
| Setup + Intro | 2 mins | Show project title, architecture |
| AWS Test | 2 mins | Run `test_aws_setup.py`, verify ✓ |
| Data Gen | 2 mins | Run `setup_streaming_data.py`, explain 50 products |
| Pipeline Run | 3 mins | Run `streaming_pipeline.py`, watch output |
| Show Results | 3 mins | Open CSV, point out key numbers |
| Math Explain | 4 mins | Explain EOQ, ROP, cost formulas |
| Insights | 2 mins | Discuss results, recommendations |
| Q&A | 2-3 mins | Answer lecturer questions |
| **TOTAL** | **20 mins** | Perfect length for academic presentation |

---

## 💡 Pro Tips

✅ **Run all commands once at home** - Know exactly what output to expect

✅ **Have outputs folder open** - So you don't have to browse to it during demo

✅ **Bring a printed version** - Have formulas and talking points on paper

✅ **Have backup screenshots** - If something doesn't work, show printed results

✅ **Practice explanation** - Time yourself saying the formulas and insights

✅ **Know your numbers** - Memorize total cost, product count, recommendation breakdown

✅ **Speak confidently** - You built this! You understand it better than anyone

✅ **Use pauses** - Let results sink in, don't rush through numbers

---

## 🆘 If Something Goes Wrong

**AWS Test Fails?**
- Say: "Let me show you what this output looks like..." and display screenshot
- Continue to Data Generation

**Data Generation Fails?**
- Say: "The code generates 50 products, each with annual demand..."
- Move on to explain the algorithm

**Pipeline Crashes?**
- Say: "The pipeline monitors S3 for new CSV files and processes them..."
- Show the results CSV that was pre-saved
- Explain the math instead

**Excel Crashes When Opening CSV?**
- Use Python to show: `pd.read_csv('file.csv').head(10)`
- Or use Notepad

**No Internet?**
- You still have data/outputs locally
- Show the files directly from disk
- Explain the S3 upload step conceptually

---

## 🎯 Day-Of Checklist

- [ ] Laptop charged and ready
- [ ] All files in project folder
- [ ] AWS credentials configured
- [ ] Ran all commands once at home
- [ ] Outputs folder has results
- [ ] This checklist printed
- [ ] Formula notes on paper
- [ ] Talking points prepared
- [ ] A backup PDF with screenshots
- [ ] Presentation outfit ready!

---

**You're ready to present! Break a leg! 🚀**
