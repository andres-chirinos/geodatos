---
type: "Dataset"
title: "Plan Director Cuenca Río Cotagaita – Geología"
description: "PDCRCo (Plan Director de la Cuenca Río Cotagaita). Muestra la información relevante de la geología en el marco del Plan Director de la Cuenca del Río Cotagaita."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cotagaita_geologia"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_cotagaita_geologia)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cotagaita_geologia/metadata.json"
    title: "Metadatos de geonode:cotagaita_geologia en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cotagaita_geologia/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Cotagaita – Geología"
    alt_label:
      - "geonode:cotagaita_geologia"
      - "geodatosbolivia_mmaya_siarh_2_geonode_cotagaita_geologia"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cotagaita_geologia/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 124661
      sha256: "a03575cb41568d51badf419b31eccea04d0c2ab2a18a2f4a26011303da7a08ff"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cotagaita_geologia/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 352628
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cotagaita_geologia/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 124305
      sha256: "5db83d2ba0da69c60d0158446839c267b5900a9ba7e47acb5bddce83bdeb4ce7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cotagaita_geologia/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cotagaita_geologia/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cotagaita_geologia/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.370912, -21.375665, -65.415736, -20.295408]
---

# Plan Director Cuenca Río Cotagaita – Geología

PDCRCo (Plan Director de la Cuenca Río Cotagaita). Muestra la información relevante de la geología en el marco del Plan Director de la Cuenca del Río Cotagaita.

## Ficha técnica

- **Capa original:** `geonode:cotagaita_geologia`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_cotagaita_geologia`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cotagaita_geologia)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 40
- **Extensión WGS84:** `[-66.370912, -21.375665, -65.415736, -20.295408]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cotagaita_geologia/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_cotagaita_geologia) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cotagaita_geologia`).
[^metadata]: Metadatos de geonode:cotagaita_geologia en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cotagaita_geologia/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cotagaita_geologia/datapackage.json`).
