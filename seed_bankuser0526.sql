-- 为已存在用户 bankuser0526 (user_id=101) 补充测试数据
PRAGMA foreign_keys = ON;

UPDATE accounts SET
    total_balance = 22000.00,
    total_income = 38000.00,
    total_expense = 16000.00,
    total_saving = 6000.00,
    weekly_debit = 280.00,
    weekly_credit = 950.00,
    version = 0,
    last_updated = datetime('now'),
    updated_at = datetime('now')
WHERE user_id = 101;

INSERT INTO bank_cards (id, user_id, card_number, card_holder, expiry_date, cvv, bank_name, card_type, balance, credit_limit, status, created_at, updated_at) VALUES
(201, 101, 'enc_5333333333333333', 'Bank User', '2029-08-31', 'enc_301', 'BOC', 'DEBIT', 6800.00, NULL, 'ACTIVE', datetime('now'), datetime('now')),
(202, 101, 'enc_5444444444444444', 'Bank User', '2028-03-31', 'enc_302', 'BOC', 'CREDIT', 1500.00, 12000.00, 'ACTIVE', datetime('now'), datetime('now'));

INSERT INTO investments (id, user_id, investment_name, category, investment_value, return_rate, investment_date, status, created_at, updated_at) VALUES
(201, 101, 'AI Index Fund', 'Technology', 9000.00, 11.20, '2024-09-01', 'HOLDING', datetime('now'), datetime('now')),
(202, 101, 'Green Energy ETF', 'Energy', 4500.00, 6.80, '2025-02-15', 'HOLDING', datetime('now'), datetime('now'));

INSERT INTO investment_stats (id, user_id, stat_type, period, amount, created_at, updated_at) VALUES
(201, 101, 'YEARLY', '2025', 13500.00, datetime('now'), datetime('now')),
(202, 101, 'MONTHLY', '2025-05', 1200.00, datetime('now'), datetime('now'));

INSERT INTO loans (id, user_id, loan_type, loan_amount, remaining_amount, loan_term_months, interest_rate, monthly_payment, start_date, end_date, status, created_at, updated_at) VALUES
(201, 101, 'PERSONAL', 12000.00, 9000.00, 36, 6.00, 365.00, '2025-02-01', '2028-02-01', 'ACTIVE', datetime('now'), datetime('now'));

INSERT INTO invoices (id, user_id, counterparty, amount, issued_at, status, invoice_url, created_at, updated_at) VALUES
(201, 101, 'Office Supplies Co', 880.00, '2026-05-08 11:00:00', 'PAID', NULL, datetime('now'), datetime('now')),
(202, 101, 'Cloud Services Ltd', 199.00, '2026-05-22 09:30:00', 'SENT', NULL, datetime('now'), datetime('now'));

INSERT INTO user_services (id, user_id, service_id, subscribed_at, expires_at, status, created_at, updated_at) VALUES
(201, 101, 1, '2025-03-01 10:00:00', NULL, 'ACTIVE', datetime('now'), datetime('now')),
(202, 101, 2, '2025-05-26 10:00:00', '2027-05-26 10:00:00', 'ACTIVE', datetime('now'), datetime('now'));

INSERT INTO consumption_stats (id, user_id, stat_type, period, category, amount, percentage, created_at, updated_at) VALUES
(201, 101, 'MONTHLY', '2025-05', NULL, 3100.00, NULL, datetime('now'), datetime('now')),
(202, 101, 'CATEGORY', '2025-05', 'Bills', 980.00, 31.61, datetime('now'), datetime('now')),
(203, 101, 'CATEGORY', '2025-05', 'Shopping', 720.00, 23.23, datetime('now'), datetime('now'));

INSERT INTO transactions (id, transaction_no, user_id, bank_card_id, description, type, amount, currency, status, transaction_time, receipt_url, created_at, updated_at) VALUES
(201, 'TXNBU0526001', 101, 201, 'Restaurant', 'SHOPPING', -168.00, 'CNY', 'COMPLETED', '2026-05-18 19:30:00', NULL, datetime('now'), datetime('now')),
(202, 'TXNBU0526002', 101, 201, 'Monthly Salary', 'DEPOSIT', 9500.00, 'CNY', 'COMPLETED', '2026-05-05 10:00:00', NULL, datetime('now'), datetime('now')),
(203, 'TXNBU0526003', 101, 202, 'Music Subscription', 'SERVICE', -25.00, 'CNY', 'COMPLETED', '2026-05-20 21:00:00', NULL, datetime('now'), datetime('now'));
