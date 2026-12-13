---
type: "Dataset"
title: "Plan Director Cuenca Río Pampa Huari – Evapotranspiración Potencial"
description: "PDCRPH (Plan Director de la Cuenca Rio Pampa Huari) Describe las variaciones meteorológicas de la evapotranspiración potencial en la cuenca del rio pampa Huari, elaborado en base a datos disponibles de SENAMHI 2017. ETP en m.m.: 460 mm, 450 mm, 440 mm, 430 mm, 420 mm, 410 mm, 400 mm, 390 mm, 387 mm."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mmaya_siarh_2"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_etp_anu"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_etp_anu)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_etp_anu/metadata.json"
    title: "Metadatos de geonode:etp_anu en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_etp_anu/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Pampa Huari – Evapotranspiración Potencial"
    alt_label:
      - "geonode:etp_anu"
      - "geodatosbolivia_mmaya_siarh_2_geonode_etp_anu"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_etp_anu/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 43125
      sha256: "297c5e2ae08d76525fd99759be31ef49a663b232afa0948437df8a242a2651a8"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_etp_anu/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 149254
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_etp_anu/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 55311
      sha256: "398635a8ab98081a87591df15489f7b34bbe2535afa101a548151990d6261a70"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mmaya_siarh_2.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_etp_anu/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_etp_anu/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_etp_anu/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.187762, -19.734886, -65.63904, -19.294266]
---

# Plan Director Cuenca Río Pampa Huari – Evapotranspiración Potencial

PDCRPH (Plan Director de la Cuenca Rio Pampa Huari) Describe las variaciones meteorológicas de la evapotranspiración potencial en la cuenca del rio pampa Huari, elaborado en base a datos disponibles de SENAMHI 2017.

ETP en m.m.: 460 mm, 450 mm, 440 mm, 430 mm, 420 mm, 410 mm, 400 mm, 390 mm, 387 mm.

## Ficha técnica

- **Capa original:** `geonode:etp_anu`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_etp_anu`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_etp_anu)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 17
- **Extensión WGS84:** `[-66.187762, -19.734886, -65.63904, -19.294266]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_etp_anu/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_etp_anu) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_etp_anu`).
[^metadata]: Metadatos de geonode:etp_anu en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_etp_anu/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_etp_anu/datapackage.json`).
