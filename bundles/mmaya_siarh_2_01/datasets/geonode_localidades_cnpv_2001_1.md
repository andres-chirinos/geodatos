---
type: "Dataset"
title: "Plan Director Cuenca Río Cotagaita – Localidades CNPV 2001"
description: "PDCRCo (Plan Director de la Cuenca Río Cotagaita). Muestra la ubicación y la información relevante de la s localidades segun censo nacional de ploblacion y vivienda 2001, en el marco del Plan Director de la Cuenca del Río Cotagaita."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_localidades_cnpv_2001_1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_localidades_cnpv_2001_1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_localidades_cnpv_2001_1/metadata.json"
    title: "Metadatos de geonode:localidades_cnpv_2001_1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_localidades_cnpv_2001_1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Cotagaita – Localidades CNPV 2001"
    alt_label:
      - "geonode:localidades_cnpv_2001_1"
      - "geodatosbolivia_mmaya_siarh_2_geonode_localidades_cnpv_2001_1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_localidades_cnpv_2001_1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 42251
      sha256: "07a525838ec4fa0c53caa45f0d8648f97a9c947930f555e474b66eb12a2bacb2"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_localidades_cnpv_2001_1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 378046
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_localidades_cnpv_2001_1/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 58663
      sha256: "5f77b0b46789f7f76dbfd4f68073ed17c041b21a2adcfb57399815c6276090ac"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_localidades_cnpv_2001_1/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_localidades_cnpv_2001_1/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_localidades_cnpv_2001_1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.329629, -21.338645, -65.440153, -20.430518]
---

# Plan Director Cuenca Río Cotagaita – Localidades CNPV 2001

PDCRCo (Plan Director de la Cuenca Río Cotagaita). Muestra la ubicación y la información relevante de la s localidades segun censo nacional de ploblacion y vivienda 2001, en el marco del Plan Director de la Cuenca del Río Cotagaita.

## Ficha técnica

- **Capa original:** `geonode:localidades_cnpv_2001_1`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_localidades_cnpv_2001_1`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_localidades_cnpv_2001_1)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 527
- **Extensión WGS84:** `[-66.329629, -21.338645, -65.440153, -20.430518]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_localidades_cnpv_2001_1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_localidades_cnpv_2001_1) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_localidades_cnpv_2001_1`).
[^metadata]: Metadatos de geonode:localidades_cnpv_2001_1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_localidades_cnpv_2001_1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_localidades_cnpv_2001_1/datapackage.json`).
