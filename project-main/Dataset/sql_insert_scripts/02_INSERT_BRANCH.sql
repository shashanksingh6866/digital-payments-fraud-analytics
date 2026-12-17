-- Complete Oracle INSERT ALL load for BRANCH
SET DEFINE OFF;

INSERT ALL
  INTO branch (branch_id, branch_name, city, state, region) VALUES ('B001', 'Branch_001', 'Mumbai', 'Maharashtra', 'WEST')
  INTO branch (branch_id, branch_name, city, state, region) VALUES ('B002', 'Branch_002', 'Pune', 'Maharashtra', 'WEST')
  INTO branch (branch_id, branch_name, city, state, region) VALUES ('B003', 'Branch_003', 'Delhi', 'Delhi', 'NORTH')
  INTO branch (branch_id, branch_name, city, state, region) VALUES ('B004', 'Branch_004', 'Bangalore', 'Karnataka', 'SOUTH')
  INTO branch (branch_id, branch_name, city, state, region) VALUES ('B005', 'Branch_005', 'Chennai', 'Tamil Nadu', 'SOUTH')
  INTO branch (branch_id, branch_name, city, state, region) VALUES ('B006', 'Branch_006', 'Mumbai', 'Maharashtra', 'WEST')
  INTO branch (branch_id, branch_name, city, state, region) VALUES ('B007', 'Branch_007', 'Pune', 'Maharashtra', 'WEST')
  INTO branch (branch_id, branch_name, city, state, region) VALUES ('B008', 'Branch_008', 'Delhi', 'Delhi', 'NORTH')
  INTO branch (branch_id, branch_name, city, state, region) VALUES ('B009', 'Branch_009', 'Bangalore', 'Karnataka', 'SOUTH')
  INTO branch (branch_id, branch_name, city, state, region) VALUES ('B010', 'Branch_010', 'Chennai', 'Tamil Nadu', 'SOUTH')
  INTO branch (branch_id, branch_name, city, state, region) VALUES ('B011', 'Branch_011', 'Mumbai', 'Maharashtra', 'WEST')
  INTO branch (branch_id, branch_name, city, state, region) VALUES ('B012', 'Branch_012', 'Pune', 'Maharashtra', 'WEST')
  INTO branch (branch_id, branch_name, city, state, region) VALUES ('B013', 'Branch_013', 'Delhi', 'Delhi', 'NORTH')
  INTO branch (branch_id, branch_name, city, state, region) VALUES ('B014', 'Branch_014', 'Bangalore', 'Karnataka', 'SOUTH')
  INTO branch (branch_id, branch_name, city, state, region) VALUES ('B015', 'Branch_015', 'Chennai', 'Tamil Nadu', 'SOUTH')
  INTO branch (branch_id, branch_name, city, state, region) VALUES ('B016', 'Branch_016', 'Mumbai', 'Maharashtra', 'WEST')
  INTO branch (branch_id, branch_name, city, state, region) VALUES ('B017', 'Branch_017', 'Pune', 'Maharashtra', 'WEST')
  INTO branch (branch_id, branch_name, city, state, region) VALUES ('B018', 'Branch_018', 'Delhi', 'Delhi', 'NORTH')
  INTO branch (branch_id, branch_name, city, state, region) VALUES ('B019', 'Branch_019', 'Bangalore', 'Karnataka', 'SOUTH')
  INTO branch (branch_id, branch_name, city, state, region) VALUES ('B020', 'Branch_020', 'Chennai', 'Tamil Nadu', 'SOUTH')
SELECT 1 FROM DUAL;
COMMIT;
