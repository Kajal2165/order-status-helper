# Order Status Helper

A customer wants to know whether their order has shipped. This small Python practice project answers that question using four fictional orders in a CSV file. It runs in a terminal with Python 3 and uses only the standard library.

## Try it

Open a terminal in this folder and run the command below. On Windows, you can also use `py order_status.py`.

```sh
python order_status.py
```

```text
Order Status Helper | Demo customer C001
Enter an order number (for example, ORD-101): ord-101
ORD-101: Shipped.
```

## How the lookup works

The demo uses a fixed customer, `C001`, to stand in for someone who has already signed in. In `order_status.py`, Python's `csv.DictReader` reads each row using the column names in `orders.csv`. The `lookup_status` function trims spaces, converts the input to uppercase, then looks for a row where both the order number and customer ID match.

If that row has a status, the program displays it. If the status cell is empty, it refers the customer to support. Another customer's order gets the same response as an unknown number so the reply doesn't reveal who else has placed an order.

## Check the behavior

Run the program once for each input.

| Enter | What you should see | What it checks |
| --- | --- | --- |
| `ORD-101` | `ORD-101: Shipped.` | Order belongs to the demo customer |
| `  ord-102  ` (include the spaces) | `ORD-102: Processing.` | Extra spaces and lowercase letters |
| `ORD-103` | No matching order on this account | Another customer's order |
| `ORD-999` | Same reply as for `ORD-103` | Unknown number |
| `ORD-104` | Your order is on file. Please contact support for a status update. | Known order with a missing status |
| Press Enter with no text | Please enter an order number. | Empty input |

## Make one change

Open `orders.csv` and change the status of `ORD-102` from `Processing` to `Shipped`. Predict the reply, run the lookup again, and compare. This shows how changing the data changes the answer while the lookup rule stays the same.
