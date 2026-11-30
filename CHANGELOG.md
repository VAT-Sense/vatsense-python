# Changelog

## [0.9.0](https://github.com/VAT-Sense/vatsense-python/compare/v0.8.1...v0.9.0) (2026-11-30)


### Features

* confirmations lookup and confirmation_number on validate ([#17](https://github.com/VAT-Sense/vatsense-python/issues/17)) ([0c84512](https://github.com/VAT-Sense/vatsense-python/commit/0c84512c0135bc238567158c00458e297e052714))

## [0.8.1](https://github.com/VAT-Sense/vatsense-python/compare/v0.8.0...v0.8.1) (2026-11-30)


### Bug Fixes

* **batches:** read list rows from batches and result rows from results ([#15](https://github.com/VAT-Sense/vatsense-python/issues/15)) ([baf2538](https://github.com/VAT-Sense/vatsense-python/commit/baf2538b1c5d5909906fccdea8f43561b9697905))

## [0.8.0](https://github.com/VAT-Sense/vatsense-python/compare/v0.7.0...v0.8.0) (2026-11-22)


### Features

* **api:** batches, consultation_optional, confirmation_number and webhook signatures ([#13](https://github.com/VAT-Sense/vatsense-python/issues/13)) ([d2b483a](https://github.com/VAT-Sense/vatsense-python/commit/d2b483a5c11902ceade3be0f25581fa86157bad6))

## [0.7.0](https://github.com/VAT-Sense/vatsense-python/compare/v0.6.1...v0.7.0) (2026-11-05)


### Features

* **api:** company matching, provinces filter, Idempotency-Key and credit notes ([#11](https://github.com/VAT-Sense/vatsense-python/issues/11)) ([ce49b42](https://github.com/VAT-Sense/vatsense-python/commit/ce49b428497d8baeb4a8fa376a9636d70b584278))

## 0.6.1 (2026-09-04)

Full Changelog: [v0.6.0...v0.6.1](https://github.com/VAT-Sense/vatsense-python/compare/v0.6.0...v0.6.1)

## 0.6.0 (2026-07-18)

Full Changelog: [v0.5.1...v0.6.0](https://github.com/VAT-Sense/vatsense-python/compare/v0.5.1...v0.6.0)

### Features

* **stlc:** configurable CI runner and private-production-repo support in workflow templates ([a629f7b](https://github.com/VAT-Sense/vatsense-python/commit/a629f7bc1b4d6c31e0ef0fecd188c9928736b399))


### Bug Fixes

* **internal:** resolve build failures ([d3a4e30](https://github.com/VAT-Sense/vatsense-python/commit/d3a4e30b85956784428484638aeb4fdd2b175a69))

## 0.5.1 (2026-06-18)

Full Changelog: [v0.5.0...v0.5.1](https://github.com/VAT-Sense/vatsense-python/compare/v0.5.0...v0.5.1)

### Bug Fixes

* **auth:** prioritize first auth header ([a48a96e](https://github.com/VAT-Sense/vatsense-python/commit/a48a96e30e7c471fd68534983913a9fe2f75df64))

## 0.5.0 (2026-05-13)

Full Changelog: [v0.4.0...v0.5.0](https://github.com/VAT-Sense/vatsense-python/compare/v0.4.0...v0.5.0)

### Features

* **internal/types:** support eagerly validating pydantic iterators ([9533f72](https://github.com/VAT-Sense/vatsense-python/commit/9533f72bfae393938555bf4ce8ef58d52f92b367))


### Bug Fixes

* **client:** add missing f-string prefix in file type error message ([7f5ec0a](https://github.com/VAT-Sense/vatsense-python/commit/7f5ec0a5e40652ec862acc9dd3540f4c8149f78f))

## 0.4.0 (2026-05-01)

Full Changelog: [v0.3.0...v0.4.0](https://github.com/VAT-Sense/vatsense-python/compare/v0.3.0...v0.4.0)

### Features

* support setting headers via env ([56fb16a](https://github.com/VAT-Sense/vatsense-python/commit/56fb16a84bff6103e748a7028596a07cf8d97ec6))


### Bug Fixes

* **client:** preserve hardcoded query params when merging with user params ([90b51b6](https://github.com/VAT-Sense/vatsense-python/commit/90b51b6213a75669ef10259a802285d62efccbb2))
* ensure file data are only sent as 1 parameter ([41db391](https://github.com/VAT-Sense/vatsense-python/commit/41db3915d4d036141f73a5119c07822438eb6416))
* use correct field name format for multipart file arrays ([8741166](https://github.com/VAT-Sense/vatsense-python/commit/8741166d18d87a6c3be60369b7c967adc702d7ad))


### Performance Improvements

* **client:** optimize file structure copying in multipart requests ([980688b](https://github.com/VAT-Sense/vatsense-python/commit/980688b685ec0aeac708d9874593a13bbe71eb24))


### Chores

* **internal:** more robust bootstrap script ([7bc1e82](https://github.com/VAT-Sense/vatsense-python/commit/7bc1e821333e38a21745e20ce713f5e84fe4d204))
* **internal:** reformat pyproject.toml ([9c70c10](https://github.com/VAT-Sense/vatsense-python/commit/9c70c10badcf091be0e39f036d0ffa9c77ed7339))

## 0.3.0 (2026-03-27)

Full Changelog: [v0.2.2...v0.3.0](https://github.com/VAT-Sense/vatsense-python/compare/v0.2.2...v0.3.0)

### Features

* **internal:** implement indices array format for query and form serialization ([f95a996](https://github.com/VAT-Sense/vatsense-python/commit/f95a996c18196d0de1fd9eea2a705918d479617d))


### Bug Fixes

* sanitize endpoint path params ([240c360](https://github.com/VAT-Sense/vatsense-python/commit/240c3603ff0990149757ba2a0b0f13f6f01ee242))


### Chores

* **ci:** skip lint on metadata-only changes ([a43372b](https://github.com/VAT-Sense/vatsense-python/commit/a43372b63309452fd5d028fa6ec22f268b6252c3))
* **internal:** update gitignore ([ecb215d](https://github.com/VAT-Sense/vatsense-python/commit/ecb215df4b173aa767b25f04968a6afd6092e5b0))


### Documentation

* **readme:** tailor README to VAT Sense use cases ([efd58d1](https://github.com/VAT-Sense/vatsense-python/commit/efd58d1bed64eebdddaa2559728e434cb676cf15))

## 0.2.2 (2026-03-18)

Full Changelog: [v0.2.1...v0.2.2](https://github.com/VAT-Sense/vatsense-python/compare/v0.2.1...v0.2.2)

### Chores

* update SDK settings ([8ee6952](https://github.com/VAT-Sense/vatsense-python/commit/8ee6952ae40fc24165317e057ccc19f9a92db82c))
* update SDK settings ([141680d](https://github.com/VAT-Sense/vatsense-python/commit/141680d92d4f5f1cc6c016c257f80f46b1a4f822))
* update SDK settings ([d35b17e](https://github.com/VAT-Sense/vatsense-python/commit/d35b17ecaac464c24b877e72f65eaef6fd9343bb))

## 0.2.1 (2026-03-18)

Full Changelog: [v0.2.0...v0.2.1](https://github.com/VAT-Sense/vatsense-python/compare/v0.2.0...v0.2.1)

### Chores

* update SDK settings ([ce5ef4b](https://github.com/VAT-Sense/vatsense-python/commit/ce5ef4b64982a5ffaf1c4019a862025e0750bc06))
* update SDK settings ([c761829](https://github.com/VAT-Sense/vatsense-python/commit/c761829514d13b91993d33fa36714b4119fd62ad))
* update SDK settings ([1f51f88](https://github.com/VAT-Sense/vatsense-python/commit/1f51f88cfceb700e3f193b4dc4d2f8e98423c80c))

## 0.2.0 (2026-03-18)

Full Changelog: [v0.1.0...v0.2.0](https://github.com/VAT-Sense/vatsense-python/compare/v0.1.0...v0.2.0)

### Features

* **api:** api update ([6f2c500](https://github.com/VAT-Sense/vatsense-python/commit/6f2c500e84ac2842c06f22927c4a247f75c2aed0))

## 0.1.0 (2026-03-18)

Full Changelog: [v0.0.1...v0.1.0](https://github.com/VAT-Sense/vatsense-python/compare/v0.0.1...v0.1.0)

### Features

* **api:** api update ([25b4c32](https://github.com/VAT-Sense/vatsense-python/commit/25b4c32c42aee862ace266abe50365349aceb431))


### Chores

* update SDK settings ([5f02a50](https://github.com/VAT-Sense/vatsense-python/commit/5f02a5091af62c43c861061aa66a706588a24425))
* update SDK settings ([cca1b6b](https://github.com/VAT-Sense/vatsense-python/commit/cca1b6be03b5466f0b6170fdf0884577d3c574cd))
* update SDK settings ([a72583d](https://github.com/VAT-Sense/vatsense-python/commit/a72583dbaca3469d6f8c3281dbca3a4c9256ea28))
