# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

*

### Changed

*

### Fixed

*

## [0.21.0] - 2026-12-28

### Added

* Support for the job titles, from their listing to their creation and update - [#33](https://github.com/hivesolutions/omni-api/issues/33)
* Typed job title and manager of the employees - [#33](https://github.com/hivesolutions/omni-api/issues/33)

### Changed

* Typed the removal of the optional relations, such as the brand of a product or the sale of a repair - [#33](https://github.com/hivesolutions/omni-api/issues/33)
* Python 3.15 in the continuous integration pipeline
* Releases built on Python 3.15
* Line endings of the files normalized to LF

## [0.20.0] - 2026-12-19

### Added

* Typed seller, masked payment and returns of the sales, and the returns with their customer, store, processor and sale - [hivesolutions/omni#513](https://github.com/hivesolutions/omni/pull/513)

### Changed

* Typed the observations of every operation, such as the sales, purchases, returns, transfers and repairs, and not only the ones of the supplier bills - [hivesolutions/omni#526](https://github.com/hivesolutions/omni/pull/526)

## [0.19.0] - 2026-12-05

### Added

* Support for authenticating with an OAuth token set in the configuration, such as the never-expiring one of a service account - [#29](https://github.com/hivesolutions/omni-api/issues/29)

## [0.18.0] - 2026-12-05

### Added

* Support for the configuration of the instance, its feature flags and settings, with the secret values hidden - [#26](https://github.com/hivesolutions/omni-api/issues/26) [hivesolutions/omni#502](https://github.com/hivesolutions/omni/issues/502)

## [0.17.0] - 2026-12-04

### Added

* Support for the OAuth tokens, from their listing to their generation, regeneration and delete - [#501](https://github.com/hivesolutions/omni/issues/501)

## [0.16.0] - 2026-12-01

### Added

* Support for the warehouses, the places that hold stock without being stores, from their listing to their creation, update and delete - [#486](https://github.com/hivesolutions/omni/issues/486)

### Changed

* Titles in the steps of the CI workflows
* Users no longer described with their password hash, as Omni stops returning it - [hivesolutions/omni#453](https://github.com/hivesolutions/omni/issues/453)

## [0.15.0] - 2026-11-11

### Added

* Typed runtime information of the instance and latency, host and last migration of its database in the status - [#344](https://github.com/hivesolutions/omni/issues/344)
* Typed version of the database server in the status - [#346](https://github.com/hivesolutions/omni/issues/346)
* Typed secondary EAN of the merchandise - [#352](https://github.com/hivesolutions/omni/issues/352)
* Delete (disable) and undelete (enable) of the users
* Support for the families, classes and sub classes of the merchandise, from their listing to their creation, update and delete - [#441](https://github.com/hivesolutions/omni/issues/441) [#21](https://github.com/hivesolutions/omni-api/issues/21)

## [0.14.0] - 2026-11-02

### Added

* Python 3.13 and 3.14 in the continuous integration pipeline
* Support for the roles, from their listing to their creation and update, and for the ACL entries of the roles - [#325](https://github.com/hivesolutions/omni/issues/325)
* Support for the ACL entries and the roles of the users, from their listing to their addition and removal - [#325](https://github.com/hivesolutions/omni/issues/325)

### Changed

* Deployment of the package runs on Python 3.14
* Python release candidate removed from the continuous integration pipeline

### Fixed

* Live transfer test failing when the first physical store of the demo has no stock

## [0.13.0] - 2026-10-06

### Added

* Automated review of pull requests in the continuous integration pipeline, at the maximum effort by default
* Support for supplier bills, manual purchase payments, historical adjustments, credits, refunds, attachments and payable reports
* Accounts payable usage guide and documentation index
* Support for the update and delete store operations
* Typed supplier company listing and retrieval with the supplier hierarchy
* Support for the export of the business data through its schema, change stream, digests, snapshots and totals - [#204](https://github.com/hivesolutions/omni/issues/204)
* Typed CSV export helpers, from the field conversions to the paged writing of a file
* Support for the brands, from their listing to their creation and update, and for the brand of the merchandise - [#282](https://github.com/hivesolutions/omni/issues/282)
* Support for the merchandise rules, from their listing to their creation, update and import - [#275](https://github.com/hivesolutions/omni/issues/275)
* Support for the bulk update of the groups, categories and brand of the merchandise and for the re-application of the merchandise rules - [#276](https://github.com/hivesolutions/omni/issues/276)
* Support for the rebuild of the reference counts of the groups and categories of the merchandise - [#277](https://github.com/hivesolutions/omni/issues/277)

### Changed

* Documentation prose no longer uses manual line wrapping
* CSV export helpers moved to a module of their own, the export module now holding the export API of the pipeline - [#204](https://github.com/hivesolutions/omni/issues/204)

### Fixed

* Supplier bill attachment uploads and response types
* Store code typed as always present and functional unit relations no longer claim store level fields
* Relation optionality audited against the eager loading of every list and show retrieval
* Update of the merchandise sends its payload as JSON, as the nested values of a multipart form were rejected by the server

## [0.12.0] - 2026-08-02

### Added

* Support for listing, creating, retrieving, updating, deleting and executing scripts

## [0.11.0] - 2026-07-17

### Added

* Runtime marker classes for every stub type across all modules

## [0.10.1] - 2026-07-17

### Fixed

* Widened the `stats_sales` and `stats_employee` `store_id` stub type and the API `scope` stub type so plain string values are accepted

## [0.10.0] - 2026-07-17

### Added

* Completed type stubs for the remaining sale operations
* Type stubs for documents, signed documents, invoices, receipts, money sale slips, payments, companies and sale statistics
* Typed creation and update payloads validated against a live demo instance
* Agent skill describing how to author type stubs for API operations
* Enumerated fields typed as literal value sets with semantic enumeration classes
* Type stubs for the status, web subscription, transfer and store operations
* Completed the enumeration coverage across tasks, users, merchandise, customers and stores
* Typed package marker so type checkers consume the stubs from installed packages
* Support for the repairs API covering the full workflow, messages and slip issuing
* Type stubs for the generic entity and media operations
* Typed consignment creation with the document class discriminator
* API usage example and typed test suite with live checks and type checker enforcement
* Support for the create user operation with typed protected parameters
* OAuth scope typed as the literal set of the available permission names

### Fixed

* Update and create payload types now reflect the wrapped wire format expected by the server
* Open URL now follows a programmatically provided base URL

## [0.9.0] - 2026-06-26

### Added

* Support for the list and get purchase operations in `PurchaseAPI`
* Support for the list and get consignment operations in `ConsignmentAPI`

## [0.8.0] - 2026-06-25

### Added

* Support for the update employee operation in `EmployeeAPI`

## [0.7.0] - 2026-06-25

### Changed

* Bumped `actions/checkout` from `v4` to `v7` in CI workflows
* Switched CI test execution to `pytest` and packaging to `python -m build`
* Updated deploy workflow to build under Python 3.12

## [0.6.0] - 2026-06-25

### Added

* Type stub for `stats_employee` method in `EmployeeAPI`
* Support for the create employee operation in `EmployeeAPI`

## [0.5.5] - 2024-09-15

### Added

* New support for Merchandise operations

## [0.5.4] - 2024-09-13

### Added

* Support for `InventoryCheck` entity and model
* More types for known operations

## [0.5.3] - 2024-04-20

### Added

* Definition of the `Task` class

### Fixed

* Dictionary structure of the payload structures

## [0.5.2] - 2024-04-10

### Changed

* Improved payload values for SAFT-PT API

## [0.5.1] - 2024-04-10

### Added

* Support for `SaftPtAPI` API methods

### Changed

* Made code `black` compliant
* Removed extra elements of Python files header

## [0.5.0] - 2023-01-19

### Added

* Support for the `digest_identifier_document()` method
* Support for the `ReceiptAPI`
* Support for issue and ensure receipt operations for `SaleAPI`

## [0.4.3] - 2023-01-06

### Added

* Support for the `get_status` method

## [0.4.2] - 2023-01-04

### Added

* Support for the update self on `SystemCompany`

### Changed

* Renamed repository

## [0.4.1] - 2022-02-05

### Added

* Long description added to `setup.py`

### Fixed

* More secure handling of errors

## [0.4.0] - 2021-12-30

### Added

* Support for QR Code route in `signed_document` entity
