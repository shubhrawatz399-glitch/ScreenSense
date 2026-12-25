import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pylab as plt
df = pd.read_csv("26_social_media_screentime_mental_health.csv")
st.set_page_config(page_title = "ScreenSense: Digital Well-being Dashboard",
                   page_icon = "📟",
                   layout = "wide")
st.title("ScreenSense: Social Media & Mental Well-Being")
st.write("Explore How screen time")

# Sidebar Filters
st.sidebar.header("Filter Options")
gender_options =["All"] + list(df['gender'].unique())
selected_gender = st.sidebar.selectbox("Select Gender", gender_options)
min_age = int(df['age'].min())
max_age = int(df['age'].max())
selected_age_range = st.sidebar.slider("Select Age Range", min_age,max_age, (min_age, max_age))
platform_options = list(df['most_used_platform'].unique())
selected_platforms = st.sidebar.multiselect("Select Platforms", platform_options, default = platform_options)
filtered_df = df[(df["age"] >= selected_age_range[0]) &
                  (df["age"] <= selected_age_range[1]) &
                  (df["most_used_platform"].isin(selected_platforms))]


if selected_gender != 'All':
    filtered_df = filtered_df[filtered_df['gender'] == selected_gender]

print(filtered_df.shape)

st.subheader("Key Performance Indicators (KPIs)")

col1, col2, col3 = st.columns(3)
with col1:
    avg_screen_time = round(filtered_df['daily_screen_hours'].mean(), 1)
    st.metric(label="Avg Screen Time", value=f"{avg_screen_time} hrs")
with col2:
    avg_sleep = round(filtered_df['avg_sleep_hours'].mean(), 1)
    st.metric(label="Avg Sleep Duration", value=f"{avg_sleep} hrs")
with col3:
    avg_anxiety = round(filtered_df['anxiety_score_0to27'].mean(), 1)
    st.metric(label="Avg Anxiety Score", value=f"{avg_anxiety} / 27")

st.write("---")
st.subheader("Insights & Visualisation")

chart_col1, chart_col2 = st.columns(2)
with chart_col1:
    st.write("### Primary Purpose of use")
    purpose_counts = filtered_df['primary_purpose'].value_counts()

    if not purpose_counts.empty:
        fig, ax = plt.subplots()
        ax.pie(purpose_counts, labels=purpose_counts.index, autopct='%1.1f%%', startangle=90, colors=['#ff9999', '#6bbffa', '#b2e2b2', '#f3c13a'])
        ax.axis('equal')
        st.pyplot(fig)
    else:
        st.warning("no data available for the selected filters.")
with chart_col2:
    st.write("### Top most used platforms")
    platform_counts = filtered_df['most_used_platform'].value_counts()
    if not platform_counts.empty:
        fig, ax = plt.subplots()
        ax.bar(platform_counts.index, platform_counts.values, color = 'skyblue', edgecolor = 'black')
        ax.set_ylabel("Count")
        ax.set_xlabel("Platform")
        plt.xticks(rotation = 45)
        st.pyplot(fig)
    else:
        st.warning("No data available for the selected filters.")
st.write("---")

st.write("### Daily Screen Hours vs. Life Satisfaction")
trend_df = filtered_df.groupby('daily_screen_hours')['life_satisfaction_1to10'].mean().reset_index()
if not trend_df.empty:
    fig, ax = plt.subplots(figsize = (10,4))
    ax.plot(trend_df['daily_screen_hours'], trend_df['life_satisfaction_1to10'], marker = 'o', color = 'purple', linestyle = '-')
    ax.set_xlabel("Daily Screen Hour")
    ax.set_ylabel("Avg Life Satisfaction (1-10)")
    ax.grid(True, linestyle = '--', alpha = 0.6)
    st.pyplot(fig)
else:
    st.warning("No data available to plot trends.")
st.write("---")
st.subheader("🌍 Regional Screen Time Analysis")
region_screen_time = (filtered_df.groupby('region') ['daily_screen_hours'].mean().sort_values(ascending=True))
if not region_screen_time.empty:
    text_col, chart_col = st.columns([1, 2])
    with text_col:
        st.write("### ⏱️ Usage at a Glance")
        st.markdown("This breakdown reveals regional gaps in daily device engagement")
        highest_region = region_screen_time.index[-1]
        highest_value = round(region_screen_time.values[-1], 1)
        lowest_region = region_screen_time.index[0]
        lowest_value = round(region_screen_time.values[0], 1)

        st.info(f"**Highest Usage: ** {highest_region} {highest_value} hrs/day")
        st.success(f"**Lowest Usage: ** {lowest_region} {lowest_value} hrs/day")
        with chart_col:
            fig, ax = plt.subplots(figsize=(7,4))
            bars = ax.barh(region_screen_time.index,
                          region_screen_time.values, 
                          color = '#4dabf7',
                          edgecolor = '#1c7ed6',
                          height=0.6)
            for bar in bars:
                width = bar.get_width()
                ax.text(width - 0.2,
                        bar.get_y() + bar.get_height()/2,
                        f'{width:.1f}hr',
                        va = 'center',
                        ha = 'left',
                        fontsize = 6)
                
            ax.set_xlabel("Average daily screen hours", fontsize=11)
            ax.set_title("Average screen time per day by region", fontsize = 13, pad=15)

            ax.spines['top'].set_visible(False)
            ax.spines['right'].set_visible(False)
            st.pyplot(fig)

else:
    st.warning("No regional data available for the current filter settings.")
  
st.write("---") 
st.subheader("🛡️ Proactive Coping vs. Professional Support")

col_detox, col_support = st.columns(2) 
with col_detox: 
    st.write("### 🧘 Attempted a Digital Detox?") 
     
    detox_counts = filtered_df['attempted_digital_detox'].value_counts()
    if not detox_counts.empty: 
            fig, ax = plt.subplots(figsize=(5, 3.5)) 
            
            # Create a clean vertical bar chart 
            bars = ax.bar(detox_counts.index, detox_counts.values, color='#4dadf7', edgecolor='#1c7ed6', width=0.4) 
            
            # Add value labels on top of each bar 
            for bar in bars: 
                height = bar.get_height() 
                ax.text( 
                    bar.get_x() + bar.get_width()/2, 
                    height + (max(detox_counts.values) * 0.02), # Small padding above the bar 
                    f'{int(height)}', 
                    ha='center', va='bottom', fontsize=10 
                ) 
                
            ax.set_ylabel("Count") 
            ax.spines['top'].set_visible(False) 
            ax.spines['right'].set_visible(False) 
            # Give a little extra headroom on the y-axis for the text labels 
            ax.set_ylim(0, max(detox_counts.values) * 1.15)  
            
            st.pyplot(fig) 
    else: 
        st.warning("No detox data available.") 
with col_support: 
    st.write("### 🩺 Seeks Mental Health Support?") 
     
    # Count how many said 'Yes' vs 'No' 
    support_counts = filtered_df['seeks_mental_health_support'].value_counts() 
     
    if not support_counts.empty: 
        fig, ax = plt.subplots(figsize=(5, 3.5)) 
         
        # Create a matching clean vertical bar chart using a contrasting color 
        bars = ax.bar(support_counts.index, support_counts.values, color='#cc5de8', edgecolor='#862e9c', width=0.4) 
         
        # Add value labels on top of each bar 
        for bar in bars: 
            height = bar.get_height() 
            ax.text( 
                bar.get_x() + bar.get_width()/2, 
                height + (max(support_counts.values) * 0.02), 
                f'{int(height)}', 
                ha='center', va='bottom', fontsize=10 
            ) 
        ax.set_ylabel("Count") 
        ax.spines['top'].set_visible(False) 
        ax.spines['right'].set_visible(False) 
        ax.set_ylim(0, max(support_counts.values) * 1.15) 
        st.pyplot(fig) 
    else: 
        st.warning("No support data available.")        
st.info(""" 💡  **What to note:** Look at the balance of 'Yes' responses in both charts.  
If the total number of people trying a digital detox is significantly higher than those seeking formal support, it suggests that 
users frequently turn to self-managed boundaries before exploring professional mental health resources. 
""") 
st.write("---") 
st.subheader("💼 Digital Behaviors by Occupation") 
 
# Create two clean columns for side-by-side occupational insights 
occ_col1, occ_col2 = st.columns(2) 
 
# --- CHART 1: Morning Urgency (Minutes to First Check) --- 
with occ_col1: 
    st.write("### 🌅 Morning Phone Urgency") 
    st.caption("Average minutes it takes to check phones after waking up (Lower = More Urgent)") 
     
    # Calculate average time to first check per occupation 
    morning_check = filtered_df.groupby('occupation')['minutes_to_first_check_after_waking'].mean().sort_values() 
     
    if not morning_check.empty: 
        fig, ax = plt.subplots(figsize=(6, 4)) 
         
        # Using a warm color for morning habit indicators 
        bars = ax.bar(morning_check.index, morning_check.values, color='#ffa94d', edgecolor='#f76707', width=0.4) 
         
        # Value labels on top of bars 
        for bar in bars: 
            height = bar.get_width() if hasattr(bar, 'get_width') else bar.get_height() 
            ax.text( 
                bar.get_x() + bar.get_width()/2, 
                height + 1, 
                f'{height:.0f}m', 
                ha='center', va='bottom', fontsize=9 
            )  
                
        ax.set_ylabel("Minutes") 
        ax.spines['top'].set_visible(False) 
        ax.spines['right'].set_visible(False) 
        plt.xticks(rotation=30, ha='right') 
         
        st.pyplot(fig) 
    else: 
        st.warning("No occupation data available.") 
with occ_col2: 
    st.write("### 🧠 FOMO & Social Comparison") 
    st.caption("How psychological pressures scale across different career paths") 
     
    # Calculate averages for psychological pressure fields 
    psycho_scores = filtered_df.groupby('occupation')[['fomo_1to10', 'social_comparison_1to10']].mean() 
     
    if not psycho_scores.empty: 
        fig, ax = plt.subplots(figsize=(6, 4)) 
         
        x_indices = np.arange(len(psycho_scores.index)) 
        bar_width = 0.35 
         
        # Plot side-by-side bars 
        ax.bar(x_indices - bar_width/2, psycho_scores['fomo_1to10'], bar_width, label='FOMO', color='#ff8787') 
        ax.bar(x_indices + bar_width/2, psycho_scores['social_comparison_1to10'], bar_width, label='Social Comparison', 
color='#da77f2') 
         
        ax.set_ylabel("Scale (1-10)") 
        ax.set_xticks(x_indices) 
        ax.set_xticklabels(psycho_scores.index, rotation=30, ha='right') 
        ax.legend() 
        ax.spines['top'].set_visible(False) 
        ax.spines['right'].set_visible(False) 
         
        st.pyplot(fig) 
    else: 
        st.warning("No occupation data available.") 
 
# --- Occupational Summary Banner --- 
st.info("""📌 **What to look out for:** Notice if occupations with high morning urgency (fast phone checking) also register higher 
FOMO scores on the right. For instance, students or digital professions often exhibit faster checking patterns compared to hands-on 
fields.""")        