# Sale Merge Salesperson

## Overview

**Sale Merge Salesperson** is a custom Odoo 17 Community Edition module that enhances the Sales workflow by allowing users to **bulk update the Salesperson on multiple quotations** at once.

The feature is accessible from the **Actions dropdown** in the Sales → Quotations list view and follows standard Odoo action–wizard architecture.

---

## Features

- Adds a **Merge Salesperson** option in the Quotations list view
- Allows bulk assignment of a salesperson to multiple quotations
- Uses a confirmation wizard
- Respects existing Sales access rights
- Lightweight, modular, and upgrade-safe

---

## Prerequisites

Before installing this module, ensure the following Odoo 17 Community Edition modules are installed:

- **Sales (`sale`)**
- **eCommerce (`website_sale`)**

> ⚠️ This module depends on Sales models (`sale.order`).  
> The eCommerce module is required if quotations are created or managed via the website flow.

---

## Installation

1. Copy the module folder into your Odoo addons path: # Sale Merge Salesperson  : Module folder into your Odoo addons path: path-to-your-addons/sales_merge_salesperson/



2. Restart the Odoo server.

3. Go to **Apps → Update Apps List**.

4. Search for **Sale Merge Salesperson**.

5. Click **Install**.

---

## Access Rights

- Only users with **write permission on quotations** can use this feature.
- Access control is enforced at the ORM level.
- Existing Sales User and Sales Manager roles are respected.
- No additional user groups are required.

---

## How to Use

1. Navigate to **Sales → Quotations**
2. Switch to **List View**
3. Select multiple quotation records
4. Click **Actions → Merge Salesperson**
5. Select a salesperson in the wizard
6. Click **Confirm**

The selected salesperson will be applied to all chosen quotations.

---

## Testing the Module

### Functional Test

1. Install **Sales** and **eCommerce** modules
2. Create at least two quotations
3. Ensure quotations are editable
4. Select multiple quotations from the list view
5. Use **Actions → Merge Salesperson**
6. Confirm the wizard
7. Verify the salesperson field is updated on all selected quotations

---

### Security Test

1. Login with a user without write access to quotations
2. Attempt to use the Merge Salesperson action

**Expected Result:**
- The action is hidden, or
- The operation is blocked by access rights

---

## Compatibility

- **Odoo Version:** 17.0 Community Edition
- **Database:** PostgreSQL 15 (recommended)
- **License:** LGPL-3

---

## Technical Notes

- Uses a `TransientModel` wizard
- Uses a server action for multi-record processing
- No persistent business models are added
- Fully compliant with Odoo 17 framework standards

---

## Author
Ashim Nepal
Custom Odoo module for bulk quotation salesperson management.
