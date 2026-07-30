Create database e_commerce_db;
use e_commerce_db;
select count(*) from fact_sales;
select count(*) from dim_customers;
select count(*) from dim_products;
select * from fact_sales limit 5;
drop view if exists View_Pure_Sales;
drop view if exists View_Business_Loss;
create view View_Pure_Sales as select
InvoiceNo,StockCode,CustomerID,Sales_Date,Quantity,UnitPrice,TotalAmount from fact_sales
where Quantity>0 and UnitPrice>0;
select * from View_Pure_Sales limit 10;
create view View_Business_Loss as select 
InvoiceNo,StockCode,CustomerID,Sales_Date,Quantity,UnitPrice,(Quantity*UnitPrice) as Loss_Amount from fact_sales
where Quantity<0;
select * from View_Business_Loss;
select count(*) from View_Business_Loss;
select min(Quantity) from fact_sales;

select count(*) from View_Pure_Sales;



select CustomerID, sum(Loss_Amount) as Total_Loss_Caused from View_Business_Loss group by CustomerID order by Total_Loss_Caused asc  limit 5;