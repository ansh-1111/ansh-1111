# Measure reference

The model uses the latest selected year. Month and category filters stay active when the prior year is calculated. The first year has no comparison.

## Focus Year

```dax
Focus Year =
MAX('Sales'[Year])
```

## Sales Value

```dax
Sales Value =
VAR Y = [Focus Year]
RETURN CALCULATE(SUM('Sales'[Amount]), 'Sales'[Year] = Y)
```

## Order Count

```dax
Order Count =
VAR Y = [Focus Year]
RETURN CALCULATE(SUM('Sales'[Orders]), 'Sales'[Year] = Y)
```

## Units Sold

```dax
Units Sold =
VAR Y = [Focus Year]
RETURN CALCULATE(SUM('Sales'[Units]), 'Sales'[Year] = Y)
```

## Sales Cost

```dax
Sales Cost =
VAR Y = [Focus Year]
RETURN CALCULATE(SUM('Sales'[Cost]), 'Sales'[Year] = Y)
```

## Prior Sales

```dax
Prior Sales =
VAR Y = [Focus Year] - 1
RETURN CALCULATE(SUM('Sales'[Amount]), 'Sales'[Year] = Y)
```

## Sales Change

```dax
Sales Change =
IF(NOT ISBLANK([Prior Sales]), [Sales Value] - [Prior Sales])
```

## YoY Growth

```dax
YoY Growth =
DIVIDE([Sales Change], [Prior Sales])
```

## Gross Profit

```dax
Gross Profit =
[Sales Value] - [Sales Cost]
```

## Gross Margin

```dax
Gross Margin =
DIVIDE([Gross Profit], [Sales Value])
```

## Average Order Value

```dax
Average Order Value =
DIVIDE([Sales Value], [Order Count])
```

## Category Share

```dax
Category Share =
DIVIDE([Sales Value], CALCULATE([Sales Value], REMOVEFILTERS('Sales'[Category])))
```

## Category Rank

```dax
Category Rank =
RANKX(ALLSELECTED('Sales'[Category]), [Sales Value], , DESC, DENSE)
```

## Sales YTD

```dax
Sales YTD =
VAR LastMonth = MAX('Sales'[MonthNo])
RETURN CALCULATE([Sales Value], FILTER(ALL('Sales'[MonthNo]), 'Sales'[MonthNo] <= LastMonth))
```
