
# Data Analysis


import pandas as pd
import streamlit as st 
from  colorama  import Fore ,Style
import time
import sys
import subprocess
import matplotlib.pyplot as plt


class data:
        def __init__(self,s=None,dff=None,):
             self.s=s
             self.dff=dff
        def datafarma(self,a,fd):
            df={"month":fd,"sales":a}
            print(df)
            dff=pd.DataFrame(df)
            dff.to_excel("texst.xlsx",index=False)
            dff.to_csv("texst.csv",index=False)
        def excel_flie(self):
          try:
             c=input(Fore.BLUE+"check flie (e): show dashboard (s)::\n: ").lower()
             if c=="s":
                subprocess.Popen([
                sys.executable,
                "-m",
                "streamlit",
                "run",
                __file__
                  ])
               
             elif c=="e":
                  try:
                    check=input("excel/csv:")
                    if check=="excel":
                         gf=pd.read_excel("texst.xlsx")
                         print(gf)
                         start_code()
                    elif check=="csv":
                         gff=pd.read_csv("texst.csv")
                         print(gff)
                         start_code()
                    else:
                         s=data()
                         s.excel_flie()
                  except Exception as e:
                       print(Fore.RED + F"write proper  you !!! ::\n: {e}")
                  finally:
                       print("flie login successfully :::")
             else :
                  d=data()
                  d.excel_flie()
          except Exception as e:
                print(Fore.RED + F"write proper  you !!! ::\n: {e}")
               
        def users(self):
           try :
               print(Fore.GREEN +" successfully user login !!!🙎‍♂️")
               print(Fore.CYAN+"enter the data from month sale 📊")
               d={"month":['January','February','March','April','May','June','July','August','September',
                            'October','November','December']}
               s=[]
               sa=[]
               for name in d["month"] :
                    a=int(input( Fore.BLUE +f" Enter the {name} Sales ::\n: "))
                    s.append(name)
                    sa.append(a)
               else:  
                          self.datafarma(sa,s)
                          print("done")
                          print( Fore.GREEN +"Thank you 🥰")
                          print(Fore.WHITE+"logout")
                          start_code()
           except Exception as e :
            print(Fore.RED + F"write proper  you !!! ::\n: {e}")
data()
class excel(data):
     
       def dashboard(self):
               df=pd.read_csv("texst.csv")
               
               
               
               st.set_page_config(page_title="SALES DEASHBOARD",layout="wide")
               st.title("📊  SALES DEASHBOARD")
               
               for i in range (len(df)):
                     st.text(f"{df.iloc[i]['month']} : ₹ {df.iloc[i]['sales']} ")
               highest=df['sales'].max()
               lowest=df['sales'].min()
               average = df["sales"].mean()
               total=df["sales"].sum()
               values=[total,average,highest,lowest]
               columns=st.columns(4)
               colors = ["#1565C0", "#7B1FA2", "#2E7D32", "#C62828"]
               labels = [
                  "Total Sales",
                    "Average Sales",
                     "Highest Sales",
                      "Lowest Sales" ]
               
               for col, color, label, value in zip(
                    columns, colors, labels, values
                         ):
                with col:
                  st.markdown(
                    f"""
                    <div style="
                        background:{color};
                        padding:20px;
                        border-radius:12px;
                        color:white;
                        min-height:110px;
                    ">
                        <h4>{label}</h4>
                        <h2>₹ {value:,.2f}</h2>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

               
            # Monthly Sales Graph
               st.subheader("📈 Monthly Sales Trend")
               fig, ax = plt.subplots(figsize=(10, 5))

               ax.plot(
                  df["month"],
                    df["sales"],
                         marker="o",
                        color="#2196F3",
                              linewidth=3
                                       )

               ax.set_xlabel("Months")
               ax.set_ylabel("Sales (₹)")
               ax.set_title("Monthly Sales Analysis")

               plt.xticks(rotation=45)
               plt.tight_layout()

               st.pyplot(fig)
               plt.close(fig)
          
 
        # Sales Trend
               first = df["sales"].iloc[0]
               last = df["sales"].iloc[-1]
 
               if last > first:
                        st.success("📈 Overall Sales Trend Up")
               elif last < first:
                 st.error("📉 Overall Sales Trend Down")
               else:
                  st.info("Sales Trend Stable")
 
        # Monthly Sales Table
               

                        
          
def mein():
        print(Fore.GREEN +" successsfully login ")
        d=data()
        d.excel_flie()
def start_code():
    try:
        print(Fore.GREEN +" 🙎‍♂️ user |🧑‍💼 manger ")
        while True :
          check=input("Entter the user/manger login :: \n :").lower()
          password="manger123"
          if check=="manger":
               for i in range(1,4):
                    checks=input("Enter the password ::/n:")
                    if checks==password:#login in user function !!!
                       print(Fore.GREEN + "successfully login 🧑‍💼")
                       mein()
                    else:
                        print(Fore.RED + "wrong password !!!")
               else : # time 30 lock to wrong password !!!!
                     
                     for v in range(1,31):
                          
                          print(Fore.RED + f"(time remaining:{time.sleep(1),v})",end="\r")
                     else :
                      start_code()
          elif check =="user":# user login function !!!!
                d=data()
                d.users()
                
    except Exception as e :
          print(Fore.RED + F"write proper  you !!! ::\n: {e}")
if  __name__=="__main__":
     
         if st.runtime.exists():
                e = excel()
                e.dashboard()
         else:
          start_code()
